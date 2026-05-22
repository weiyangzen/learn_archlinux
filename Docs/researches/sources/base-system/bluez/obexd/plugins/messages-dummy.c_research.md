# Research: sources/base-system/bluez/obexd/plugins/messages-dummy.c

## Purpose
Filesystem-backed dummy MAP backend for testing: folder traversal, message listing parsing from `mlisting.xml`, and full message retrieval from files.

## Important symbols/config
- `root_folder` from `MAP_ROOT` env or `$HOME/map-messages`.
- `messages_set_folder()`: updates logical/absolute cwd with simple validation.
- Folder listing pipeline: `get_subdirs()` + sort (`folder_names_cmp`) + async callback fanout.
- Message listing pipeline: reads/parses `mlisting.xml` with GLib markup parser.
- `messages_get_message()`: `mmap` full file and returns contents through callback.
- Write/update APIs (`set_read`, `set_delete`, `update_inbox`) return `-ENOSYS`.

## Dependencies
- GLib idle scheduling and markup parser.
- POSIX dir/file APIs and `mmap`.

## Integration role
- Concrete implementation of `messages.h` used by MAS for local/mock data.

## Risks
- Minimal filtering logic (subject length and many MAP filters not deeply enforced).
- Heavy reliance on well-formed XML listing file.
- Uses asynchronous idle callbacks without robust request queueing.

## Study notes
- Useful for offline protocol testing without Tracker/message daemon dependencies.
