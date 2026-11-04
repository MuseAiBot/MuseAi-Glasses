# Architecture

## Working path

1. The user captures with the glasses.
2. Meta AI and the phone perform the supported import to the camera roll.
3. A phone sync tool copies media to the Muse-controlled Drive inbox.
4. The library watcher deduplicates by SHA-256 and creates a normalized `MediaItem`.
5. Analysis adds non-sensitive deterministic tags and optional provider output.
6. Curation applies explicit keep/important rules. Unmarked items go to quarantine, not permanent storage.
7. A human or Muse review action can retain, edit, export, or delete items. Journals are generated from retained items.

## Design principles

- Least privilege and no credentials in code.
- Dry-run before destructive actions.
- Audit log for every retention/quarantine/delete decision.
- No biometric identification or sensitive inference.
- Provider adapters are explicit, replaceable, and disabled by default.
