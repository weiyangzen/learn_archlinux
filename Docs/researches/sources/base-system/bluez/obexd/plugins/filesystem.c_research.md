# Research: sources/base-system/bluez/obexd/plugins/filesystem.c

## Purpose
Provides generic filesystem-backed MIME handlers used by multiple OBEX services: regular file I/O, folder listing XML generation, and capability object handling.

## Important symbols/config
- `verify_path()`: security gate to keep paths under `obex_option_root_folder()` unless symlinks are enabled.
- `is_filename()`: rejects path traversal-like names (`/`, `.`, `..`).
- XML constants for folder listing (`FL_*`) and PCSuite variant preamble.
- `filesystem_open/read/write/close`, plus move/copy/remove integration.
- `capability_open()` supports either static file reads or command execution when name starts with `!`.
- MIME drivers registered: generic file, `x-obex/capability`, `x-obex/folder-listing` (FTP and PCSuite targeting variants).

## Dependencies
- POSIX file APIs (`open`, `read`, `write`, `rename`, `statvfs`, `sendfile`, `fork`).
- GLib `GString`, spawning and child watch APIs.
- OBEX MIME-driver registration and options APIs.

## Integration role
- Shared infrastructure beneath FTP/OPP/PCSuite and other plugins using `obex_get_stream_start` / `obex_put_stream_start` with filesystem paths.
- Exposes `string_read()` and path utilities via `filesystem.h`.

## Risks
- `filesystem_exit()` unregisters `folder`, `capability`, `file` but not `pcsuite` MIME driver; potential stale registration asymmetry.
- Capability command execution (`!cmd`) can be high-risk if reachable by untrusted peers.
- `sendfile` copy uses child process logic; partial-copy and error propagation are coarse.

## Study notes
- Key security behavior is centralized in `verify_path()`.
- Folder listing includes escaped names and timestamps in UTC-like formatting.
