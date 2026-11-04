from pathlib import Path
from .analyze import enrich
from .curate import apply
from .ingest import scan
from .storage import FileStore


def process(root: Path, dry_run: bool = True) -> list[dict]:
    store = FileStore(root, dry_run=dry_run)
    results = []
    for item in scan(store.inbox):
        enrich(item)
        decision = apply(item, store)
        results.append({"file": item.path.name, "action": decision.action, "reason": decision.reason})
    return results
