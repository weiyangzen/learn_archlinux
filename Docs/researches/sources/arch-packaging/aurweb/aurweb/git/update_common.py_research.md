# Research: sources/arch-packaging/aurweb/aurweb/git/update_common.py

## Purpose
Shared utility layer for both Git update hook implementations (`update.py` and `update_legacy.py`), centralizing package base creation, notifications, error/warning formatting, and blob size enforcement.

## Important symbols/config
- Module config:
- `notifications.notify-cmd` -> `notify_cmd`
- `update.max-blob-size` -> `max_blob_size`
- `size_humanize(num)`: converts byte counts to readable units.
- `create_pkgbase(conn, pkgbase, user)`: inserts `PackageBases` and initial `PackageNotifications` row.
- `update_notify(conn, user, pkgbase_id)`: asynchronous `notify-cmd update ...`.
- `die`, `warn`, `die_commit`: standardized stderr/error exits.
- `validate_blob_size(blob, commit)`: rejects blobs larger than configured threshold.

## Dependencies
- `aurweb.config` for command and policy values.
- `pygit2` for blob typing.
- `subprocess`, `sys`, `time`.

## Integration role
- Shared invariants across old/new parser pipelines.
- Ensures both paths produce consistent error semantics and package creation side effects.

## Risks
- Notification calls use `subprocess.Popen` without explicit error handling; delivery failures are silent.
- `create_pkgbase` assumes username exists and immediately dereferences `fetchone()[0]`.
- Blob limit policy applies only where callers invoke it during tree walks.

## Study notes
- `create_pkgbase` sets submitter and maintainer to pusher at creation time and initializes `FlaggerComment` to empty string.
- `validate_blob_size` only checks `pygit2.Blob` objects, so caller tree traversal strategy determines coverage.
