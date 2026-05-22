# Research: sources/arch-packaging/aurweb/aurweb/scripts/votereminder.py

## Purpose
Finds active proposal votes ending within a configured time window and sends reminder notifications.

## Important symbols/config
- `main()`:
  - reads current epoch via `time.utcnow()`,
  - window offsets from config `range_start` and `range_end`,
  - queries `VoteInfo` where `End` is in `[filter_from, filter_to]`,
  - for each match sends `notify.VoteReminderNotification(voteinfo.ID)`.
- Config keys:
  - `[votereminder] range_start`, `range_end` (seconds offsets).
- `notify_cmd` is read from `[notifications] notify-cmd` at import time but unused in this file.

## Dependencies
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.time`, `VoteInfo`, `aurweb.scripts.notify`.
- External: SQLAlchemy `and_`.

## Integration role
- Cron-style trigger script delegating email construction and delivery to `notify.py`.

## Risks
- `assert`-based config validation can be disabled under Python optimization flags.
- Unused `notify_cmd` may indicate legacy behavior or drift.

## Study notes
- Window logic uses relative offsets from current time, enabling “ending soon” reminder scheduling.
