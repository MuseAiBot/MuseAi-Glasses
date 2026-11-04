import argparse, json
from pathlib import Path
from .pipeline import process
from .storage import FileStore


def main() -> None:
    parser = argparse.ArgumentParser(prog="muse-glasses")
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init"); init.add_argument("--root", type=Path, default=Path("runtime"))
    scan = sub.add_parser("scan"); scan.add_argument("--root", type=Path, required=True); scan.add_argument("--dry-run", action="store_true")
    run = sub.add_parser("process"); run.add_argument("--root", type=Path, default=Path("runtime")); run.add_argument("--dry-run", action="store_true", help="explicitly select the safe preview mode"); run.add_argument("--apply", action="store_true", help="perform filesystem moves/copies and write the audit log")
    args = parser.parse_args()
    if args.command == "init":
        FileStore(args.root, dry_run=False); print(f"Initialized {args.root}")
    elif args.command == "scan":
        from .ingest import scan as scan_files
        print(json.dumps([x.as_dict() for x in scan_files(args.root)], indent=2))
    else:
        print(json.dumps(process(args.root, dry_run=not args.apply), indent=2))


if __name__ == "__main__":
    main()
