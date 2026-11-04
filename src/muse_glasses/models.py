from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class MediaItem:
    path: Path
    media_type: str
    captured_at: datetime
    sha256: str
    size_bytes: int
    tags: list[str] = field(default_factory=list)
    caption: str | None = None
    transcript: str | None = None
    important: bool = False
    explicitly_kept: bool = False
    source: str = "phone-camera-roll"
    metadata: dict[str, Any] = field(default_factory=dict)

    def as_dict(self) -> dict[str, Any]:
        return {
            "path": str(self.path), "media_type": self.media_type,
            "captured_at": self.captured_at.isoformat(), "sha256": self.sha256,
            "size_bytes": self.size_bytes, "tags": self.tags,
            "caption": self.caption, "transcript": self.transcript,
            "important": self.important, "explicitly_kept": self.explicitly_kept,
            "source": self.source, "metadata": self.metadata,
        }
