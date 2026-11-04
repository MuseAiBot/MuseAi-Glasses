# Operations checklist

## Before first live run

- Create or designate the Muse-controlled Google account/Drive.
- Decide the phone sync tool and test it with non-sensitive sample files.
- Set `MUSE_DRY_RUN=true` and inspect planned decisions.
- Confirm the inbox, library, quarantine, and journal folders.
- Confirm backups and a deletion/recovery policy.

## During operation

- Review quarantine regularly.
- Check audit logs and duplicate rates.
- Monitor Drive quota and sync failures.
- Keep the glasses powered off when not needed; folding is not necessarily full power-off.

## Incident response

If an unintended file lands in the library: revoke sharing, preserve the audit event, move it to quarantine, and delete only after confirming all synced copies. If credentials leak, revoke them immediately and rotate the account's secrets.
