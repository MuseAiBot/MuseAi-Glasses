# Muse media connector specification

A future connector may expose the curated library to Muse through a controlled tool interface.

## Required operations

- `list_media(query, date_range, tags)`
- `get_media(id)`
- `retain(id, reason)`
- `quarantine(id, reason)`
- `delete(id, confirmation_token)`
- `create_journal(date)`

## Safety requirements

Every mutating operation must be idempotent, auditable, scoped to the Muse-controlled Drive, and explicit about whether it changes the original, creates a derivative, or changes only metadata. Delete requires a confirmation token and must never be the default action.
