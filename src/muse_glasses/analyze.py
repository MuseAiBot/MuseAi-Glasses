from .models import MediaItem


def deterministic_tags(item: MediaItem) -> list[str]:
    """Low-risk tags that do not infer identity or sensitive traits."""
    tags = [item.media_type]
    if item.size_bytes > 50_000_000: tags.append("large-file")
    if item.path.suffix.lower() in {".m4a", ".wav", ".mp3", ".aac"}: tags.append("voice-candidate")
    return tags


def enrich(item: MediaItem) -> MediaItem:
    item.tags = sorted(set(item.tags + deterministic_tags(item)))
    return item


class AnalysisProvider:
    """Boundary for caption/transcription providers; intentionally no default cloud call."""
    def caption(self, item: MediaItem) -> str | None:
        return None

    def transcribe(self, item: MediaItem) -> str | None:
        return None
