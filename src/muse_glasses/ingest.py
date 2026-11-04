from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from .models import MediaItem

PHOTO = {".jpg", ".jpeg", ".png", ".heic", ".webp", ".dng"}
VIDEO = {".mp4", ".mov", ".m4v", ".webm"}
AUDIO = {".m4a", ".wav", ".mp3", ".aac"}


def media_type(path: Path) -> str | None:
    suffix = path.suffix.lower()
    if suffix in PHOTO: return "photo"
    if suffix in VIDEO: return "video"
    if suffix in AUDIO: return "audio"
    return None


def fingerprint(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_file(path: Path) -> MediaItem | None:
    kind = media_type(path)
    if not kind or not path.is_file(): return None
    stat = path.stat()
    return MediaItem(path=path, media_type=kind,
        captured_at=datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc),
        sha256=fingerprint(path), size_bytes=stat.st_size)


def scan(root: Path) -> list[MediaItem]:
    return [item for path in sorted(root.rglob("*")) if (item := inspect_file(path))]
