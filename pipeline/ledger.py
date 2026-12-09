"""Cost ledger and budget guards (governance Section 9)."""
import csv
import datetime as dt
from pathlib import Path

from . import config

FIELDS = ["date", "tool", "item", "amount_usd", "episode", "kind", "note"]


class BudgetStop(RuntimeError):
    """Raised when a governance spending limit blocks further generation."""


def _ensure(path: Path) -> None:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="") as f:
            csv.writer(f).writerow(FIELDS)


def log(tool, item, amount, episode="", kind="actual", note="", path=None, today=None):
    path = Path(path or config.LEDGER)
    _ensure(path)
    row = [(today or dt.date.today()).isoformat(), tool, item, f"{amount:.4f}", episode, kind, note]
    with path.open("a", newline="") as f:
        csv.writer(f).writerow(row)
    return row


def rows(path=None):
    path = Path(path or config.LEDGER)
    if not path.exists():
        return []
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def month_total(month=None, path=None):
    month = month or dt.date.today().strftime("%Y-%m")
    return sum(float(r["amount_usd"]) for r in rows(path) if r["date"].startswith(month) and r["kind"] != "mock")


def episode_total(episode, path=None):
    return sum(float(r["amount_usd"]) for r in rows(path) if r["episode"] == episode and r["kind"] != "mock")


def check(episode="", style="crime", publishing=False, next_cost=0.0, path=None, month=None, warn=print):
    """Raise BudgetStop if the next charge would break a governance limit; warn at 75%."""
    spent = month_total(month, path)
    budget = config.MONTHLY_BUDGET_USD
    if spent + next_cost >= budget * config.STOP_SHARE and not publishing:
        raise BudgetStop(f"Monthly budget reached (${spent:.2f} of ${budget:.0f}). Non-publishing generation stops; escalate to Owner.")
    if spent + next_cost >= budget * config.ALERT_SHARE:
        warn(f"ALERT: {100 * (spent + next_cost) / budget:.0f}% of monthly budget. Showrunner must notify the Owner.")
    if episode:
        cap = config.STYLE_EPISODE_BUDGET.get(style, 0) * config.EPISODE_CAP_MULTIPLIER
        ep = episode_total(episode, path)
        if cap and ep + next_cost >= cap:
            raise BudgetStop(f"Episode {episode} at ${ep:.2f} would pass its cap ${cap:.2f} (150% of budget). Escalate to Owner.")
    return spent
