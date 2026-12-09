"""Unit tests that run without network or API keys."""
import datetime as dt
import shutil

import pytest

from pipeline import captions, config, episode, ledger, providers


def test_ledger_log_and_totals(tmp_path):
    p = tmp_path / "ledger.csv"
    d = dt.date(2027, 1, 5)
    ledger.log("fal", "video s01", 0.50, "s01e01", path=p, today=d)
    ledger.log("fal", "video s01 retry", 0.25, "s01e01", note="discarded", path=p, today=d)
    ledger.log("mock", "video", 9.0, "s01e01", kind="mock", path=p, today=d)
    assert ledger.month_total("2027-01", p) == pytest.approx(0.75)
    assert ledger.episode_total("s01e01", p) == pytest.approx(0.75)


def test_budget_alert_and_stop(tmp_path, monkeypatch):
    p = tmp_path / "ledger.csv"
    monkeypatch.setattr(config, "MONTHLY_BUDGET_USD", 100.0)
    month = dt.date.today().strftime("%Y-%m")
    ledger.log("x", "spend", 80.0, path=p)
    warnings = []
    ledger.check(path=p, month=month, warn=warnings.append)
    assert warnings and "80%" in warnings[0]
    with pytest.raises(ledger.BudgetStop):
        ledger.check(next_cost=25.0, path=p, month=month, warn=lambda m: None)
    # publishing is allowed past 100%
    ledger.check(next_cost=25.0, publishing=True, path=p, month=month, warn=lambda m: None)


def test_episode_cap(tmp_path, monkeypatch):
    p = tmp_path / "ledger.csv"
    monkeypatch.setattr(config, "MONTHLY_BUDGET_USD", 10_000.0)
    ledger.log("fal", "video", 200.0, "s01e02", path=p)
    with pytest.raises(ledger.BudgetStop, match="150%"):
        ledger.check("s01e02", "crime", next_cost=2.0, path=p, warn=lambda m: None)


def _write(path, text):
    path.write_text(text)
    return path


def test_read_shots_validates(tmp_path):
    ok = _write(tmp_path / "ok.csv", "shot_id,kind,duration_s,prompt,model,narration_id,text\n"
                "a,video,5,p,kling30_std,n1,\nb,card,2,,,,TITLE\n")
    shots = episode.read_shots(ok)
    assert [s.kind for s in shots] == ["video", "card"]
    bad_kind = _write(tmp_path / "b1.csv", "shot_id,kind,duration_s,prompt,model,narration_id,text\na,gif,5,,,,\n")
    with pytest.raises(ValueError, match="kind"):
        episode.read_shots(bad_kind)
    no_model = _write(tmp_path / "b2.csv", "shot_id,kind,duration_s,prompt,model,narration_id,text\na,video,5,p,,,\n")
    with pytest.raises(ValueError, match="model"):
        episode.read_shots(no_model)
    dup = _write(tmp_path / "b3.csv", "shot_id,kind,duration_s,prompt,model,narration_id,text\na,card,2,,,,x\na,card,2,,,,y\n")
    with pytest.raises(ValueError, match="duplicate"):
        episode.read_shots(dup)


def test_narration_rejects_em_dash(tmp_path):
    f = _write(tmp_path / "n.csv", "seg_id,text\nn1,One — two\n")
    with pytest.raises(ValueError, match="em dash"):
        episode.read_narration(f)


def test_segment_starts():
    shots = [episode.Shot("a", "card", 2), episode.Shot("b", "still", 3, narration_id="n1"),
             episode.Shot("c", "still", 4, narration_id="n1"), episode.Shot("d", "still", 1, narration_id="n2")]
    assert episode.segment_starts(shots) == {"n1": 2.0, "n2": 9.0}


def test_captions():
    assert captions.ts(3725.5) == "01:02:05,500"
    segs = [episode.Segment("n1", "word " * 30)]
    srt = captions.build(segs, {"n1": 1.0}, {"n1": 12.0})
    blocks = [b for b in srt.split("\n\n") if b.strip()]
    assert blocks[0].startswith("1\n00:00:01,000 --> ")
    assert all(len(line) <= 42 for b in blocks for line in b.splitlines()[2:])


def test_live_provider_needs_key(monkeypatch):
    monkeypatch.delenv("FAL_KEY", raising=False)
    with pytest.raises(RuntimeError, match="FAL_KEY"):
        providers.get("video", mock=False)
    assert providers.get("video", mock=True).name == "mock"


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")
def test_card_segment_renders(tmp_path):
    from pipeline import assemble
    from pipeline.media import duration
    out = assemble.shot_segment(episode.Shot("t", "card", 1.0, text="CASE 01: it's 100%"), None, tmp_path / "t.mp4")
    assert duration(out) == pytest.approx(1.0, abs=0.1)


def test_storyboard_build():
    from pipeline import storyboard
    script = ("# T\n\n## COLD OPEN\n\n[V: Black. Slow push-in on a cave mouth. Sound: sheep.]\n\n"
              + "Word " * 40 + "[IX]\n\n[V: Case-file stamp slams: CASE 01.]\n\n## 1. THE SCENE\n\n"
              + "[V: Witness-statement card: {{W1}}.]\n\n{{W1}}\n\n" + "More words here. " * 30
              + "\n\n---\n**Word count:** x\n")
    segs, shots = storyboard.build(script)
    assert segs[0]["text"].startswith("Word") and "[IX]" not in segs[0]["text"]
    assert any(s["kind"] == "card" and s["text"] == "CASE 01" for s in shots)
    assert any(s["kind"] == "card" and s["text"] == "{{W1}}" for s in shots)
    assert all("Sound" not in s["prompt"] for s in shots)
    assert all(s["duration_s"] <= storyboard.MAX_SHOT + 0.01 for s in shots if s["kind"] != "card")
    assert any(s["kind"] == "video" for s in shots)


def test_card_styles():
    from pipeline import assemble
    assert assemble.card_style("CASE 01") == "stamp"
    assert assemble.card_style("{{W1}}") == "papyrus"
    assert assemble.card_style("A long quotation that clearly runs past sixty characters in total length here") == "papyrus"
    assert assemble.card_style("THE CYCLOPS CASE") == "plain"


def test_weekly_report(tmp_path, monkeypatch):
    from pipeline import reports
    monkeypatch.setattr(config, "MONTHLY_BUDGET_USD", 100.0)
    p = tmp_path / "ledger.csv"
    ledger.log("fal", "video", 60.0, "s01e01", path=p, today=dt.date(2027, 1, 5))
    ledger.log("anthropic", "api", 20.0, "", kind="estimated", path=p, today=dt.date(2027, 1, 6))
    ledger.log("fal", "old", 5.0, "s01e01", path=p, today=dt.date(2026, 12, 28))
    ledger.log("mock", "video", 999.0, "s01e01", kind="mock", path=p, today=dt.date(2027, 1, 5))
    rep = reports.write_weekly("2027-01-06", path=p, out_dir=tmp_path)
    assert rep["week_total"] == pytest.approx(80.0)
    assert rep["month_to_date"] == pytest.approx(80.0)
    text = (tmp_path / "weekly-2027-01-10.md").read_text()
    assert "ALERT (75%+)" in text and "s01e01" in text and "—" not in text


def test_autonomy_streak(tmp_path):
    from pipeline import reports
    log = tmp_path / "autonomy-log.csv"
    import csv as _csv
    with log.open("w", newline="") as f:
        w = _csv.writer(f)
        w.writerow(reports.AUTONOMY_FIELDS)
        w.writerow(["2027-01-01", "script", "s01e00", "L1", "yes", "yes", "1", ""])
        for i in range(10):
            w.writerow(["2027-01-02", "script", f"s01e{i:02d}", "L1", "yes", "yes", "0", ""])
        w.writerow(["2027-01-02", "visuals", "s01e01", "L1", "yes", "yes", "0", ""])
    st = reports.stage_status(log)
    assert st["script"]["eligible"] and st["script"]["next"] == "L2"
    assert not st["visuals"]["eligible"] and st["visuals"]["clean_streak"] == 1
    assert st["publish"]["level"] == "L1"
    text = reports.autonomy_markdown(dt.date(2027, 1, 9), log)
    assert "Promote to L2" in text and "9 more clean items" in text
