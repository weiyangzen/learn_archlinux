# Research: sources/base-system/bash/lib/sh/mailstat.c

## Purpose
`stat`-like view for mailbox paths, with special aggregation for Maildir directories.

## Important symbols/config
- `mailstat(const char *path, struct stat *st)`:
  - if path is regular non-dir: returns normal `stat` result.
  - if Maildir-like (`cur/`, `tmp/`, `new/`): synthesizes file-like stats:
    - `st_size`: total bytes in `new` + `cur` messages
    - `st_blocks`/`st_nlink`: message count surrogate
    - timestamps from newest message/activity
    - `st_mode`: forces regular-file bit.
- Caches prior `new/` stat (`st_new_last`) to short-circuit repeated scans.

## Dependencies
- POSIX dir/stat APIs, path length constants.

## Integration role
Supports shell mail-check functionality with Maildir compatibility without requiring caller awareness of directory layout.

## Risks
- Uses fixed stack buffers with path-length guard; very long names fail.
- Cache shortcut assumes unchanged `new/` implies unchanged aggregate.

## Study notes
Designed as “good enough” mailbox metadata emulation for prompt/mail polling workflows.
