from dataclasses import dataclass
from .models import MediaItem
from .storage import FileStore

@dataclass
class Decision:
    action: str
    reason: str


def decide(item: MediaItem) -> Decision:
    if item.explicitly_kept or item.important: return Decision("retain", "explicitly important")
    if "keep" in item.tags or "important" in item.tags or "memory" in item.tags:
        return Decision("retain", "keep tag")
    if "private" in item.tags or "medical" in item.tags or "financial" in item.tags:
        return Decision("quarantine", "sensitive tag requires review")
    return Decision("quarantine", "not marked important")


def apply(item: MediaItem, store: FileStore) -> Decision:
    decision = decide(item)
    getattr(store, decision.action if decision.action == "retain" else "quarantine_item")(item)
    return decision
