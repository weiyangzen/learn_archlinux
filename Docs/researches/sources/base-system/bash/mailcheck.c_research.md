# Research: sources/base-system/bash/mailcheck.c

## Purpose
Implements periodic mail-file monitoring for `MAILCHECK`/`MAILPATH`/`MAIL`, including custom per-path notifications and "mail has been read" warnings.

## Important symbols
- `FILEINFO` cache (`name`, optional `msg`, access/mod times, size, flags).
- Global state: `mailfiles`, `mailfiles_count`, `last_time_mail_checked`, `mail_warning`.
- Timing/control API:
  - `time_to_check_mail`, `reset_mail_timer`, `remember_mail_dates`, `check_mail`
  - `reset_mail_files`, `free_mail_files`, `init_mail_dates`
- Path parsing: `parse_mailpath_spec` extracts `?`/`%` message suffix in `MAILPATH` entries.
- Change detection: `file_mod_date_changed`, `file_access_date_changed`, `file_has_grown`.

## Dependencies
- Shell variable access, expansion (`expand_string_to_string`), tilde/full path helpers, `mailstat`, readline state checks to avoid checks during completion/dispatch.

## Integration role
User-facing notification feature invoked from interactive command loop timing logic.

## Risks and study notes
- Relies on file timestamps and size; semantics vary by filesystem/mount options (`atime` behavior).
- Updates `_` shell variable while printing mail messages, then restores it; this coupling can surprise debugging if flow is interrupted.
