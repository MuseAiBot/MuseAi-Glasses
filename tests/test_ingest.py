from pathlib import Path
from muse_glasses.ingest import inspect_file, scan

def test_scan_media(tmp_path: Path):
    photo = tmp_path / "capture.jpg"; photo.write_bytes(b"sample")
    (tmp_path / "ignore.txt").write_text("x")
    items = scan(tmp_path)
    assert len(items) == 1
    assert items[0].media_type == "photo"
    assert inspect_file(photo).sha256
