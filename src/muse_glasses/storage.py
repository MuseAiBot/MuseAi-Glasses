import json, shutil
from pathlib import Path
from .models import MediaItem

class FileStore:
    def __init__(self, root: Path, dry_run: bool = True):
        self.root, self.dry_run = root, dry_run
        self.inbox = root / "inbox"; self.library = root / "library"
        self.quarantine = root / "quarantine"; self.audit = root / "audit.jsonl"
        if not dry_run:
            for p in (self.inbox, self.library, self.quarantine): p.mkdir(parents=True, exist_ok=True)

    def record(self, action: str, item: MediaItem, detail: str = "") -> None:
        event = {"action": action, "sha256": item.sha256, "path": str(item.path), "detail": detail}
        if self.dry_run: return
        self.audit.parent.mkdir(parents=True, exist_ok=True)
        with self.audit.open("a", encoding="utf-8") as f: f.write(json.dumps(event) + "\n")

    def retain(self, item: MediaItem) -> Path:
        target = self.library / item.path.name
        self.record("retain", item, str(target))
        if not self.dry_run: shutil.copy2(item.path, target)
        return target

    def quarantine_item(self, item: MediaItem) -> Path:
        target = self.quarantine / item.path.name
        self.record("quarantine", item, str(target))
        if not self.dry_run: shutil.move(str(item.path), target)
        return target

    def delete(self, item: MediaItem) -> None:
        self.record("delete", item)
        if not self.dry_run: item.path.unlink(missing_ok=True)
