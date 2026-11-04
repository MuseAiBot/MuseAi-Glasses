from pathlib import Path
from muse_glasses.curate import decide
from muse_glasses.models import MediaItem
from datetime import datetime, timezone

def item(**kwargs):
    base = dict(path=Path("x.jpg"), media_type="photo", captured_at=datetime.now(timezone.utc), sha256="x", size_bytes=1)
    base.update(kwargs); return MediaItem(**base)

def test_explicit_keep():
    assert decide(item(important=True)).action == "retain"

def test_default_is_quarantine():
    assert decide(item()).action == "quarantine"

def test_sensitive_is_quarantine():
    assert decide(item(tags=["medical"])).reason.startswith("sensitive")
