# Research: sources/base-system/bluez/obexd/plugins/phonebook-dummy.c

## Purpose
Filesystem-based PBAP backend using local `.vcf` files and libical/vobject parsing to provide pull/get-entry/cache APIs.

## Important symbols/config
- `root_folder` defaults to `$HOME/phonebook`.
- `phonebook_pull()`: validates requested `*.vcf` object and maps it to directory-backed contact aggregation.
- `foreach_vcard()`: sorts `*.vcf` files by numeric handle and parses each card.
- `entry_notify()` extracts cache fields (`name`, `tel`) and numeric handle.
- Asynchronous behavior via `g_idle_add_full`; finalize uses `g_source_remove`.
- `phonebook_set_folder()` supports PBAP setpath logic with root checks and directory existence validation.

## Dependencies
- libical/vobject APIs for vCard parse/render.
- GLib list/string/idle helpers and POSIX directory/file APIs.

## Integration role
- One concrete implementation of `phonebook.h` backend contract consumed by PBAP and IrMC plugins.

## Risks
- Hard-coded storage location and limited field filtering (`FIXME` comments).
- Parsing assumptions around `.vcf` filename-as-handle and vCard shape.
- Async cancellation depends on main loop source removal timing.

## Study notes
- Useful minimal backend to understand PBAP backend contract behavior without Tracker/Evolution dependencies.
