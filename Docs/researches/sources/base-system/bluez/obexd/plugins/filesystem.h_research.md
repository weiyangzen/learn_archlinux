# Research: sources/base-system/bluez/obexd/plugins/filesystem.h

## Purpose
Declares shared helpers from `filesystem.c` used by service plugins.

## Important symbols/config
- `ssize_t string_read(void *object, void *buf, size_t count);`
- `gboolean is_filename(const char *name);`
- `int verify_path(const char *path);`

## Dependencies
- Requires GLib types (`gboolean`) and POSIX `ssize_t` context from includers.

## Integration role
- Used by FTP/OPP/PBAP/IrMC/SyncEvolution layers to reuse safe name/path checks and buffered reads.

## Risks
- Header is minimal and assumes callers satisfy include-order/type requirements.

## Study notes
- Core security semantics (`verify_path`, `is_filename`) live in implementation, not in header docs.
