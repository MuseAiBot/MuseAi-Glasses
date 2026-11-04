# Drive curation policy

The goal is not to keep everything forever. It is to make everything available quickly, then preserve only what Muse or the user considers important.

Default behavior in this scaffold:

- Explicit `important`, `keep`, or `memory` markers are retained.
- Sensitive markers are quarantined for review.
- Everything else is quarantined rather than immediately destroyed.
- Deletion should be a separately enabled, reviewed operation with an audit trail.

Before production use, add a Drive-side idempotency key, retry/backoff, quota handling, malware/file-type checks, and a human confirmation path for deletion.
