from datetime import date
from pathlib import Path
from .models import MediaItem


def build_daily_journal(items: list[MediaItem], day: date) -> str:
    rows = [f"# Muse journal — {day.isoformat()}", "", f"Retained items: {len(items)}", ""]
    for item in items:
        label = item.caption or item.path.name
        tags = ", ".join(item.tags) or "untagged"
        rows.append(f"- **{label}** — {item.media_type}; tags: {tags}")
        if item.transcript: rows.append(f"  - Transcript: {item.transcript}")
    return "\n".join(rows) + "\n"


def write_daily_journal(items: list[MediaItem], output: Path, day: date) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_daily_journal(items, day), encoding="utf-8")
    return output
