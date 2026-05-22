# Research: sources/base-system/acl/libacl/__acl_to_any_text.c

## Purpose
Internal formatter that renders ACL objects into textual forms used by `acl_to_text` and `acl_to_any_text`.

## Important symbols/config
- `__acl_to_any_text(acl_t acl, ssize_t *len_p, const char *prefix, char separator, const char *suffix, int options)`.
- `acl_entry_to_any_str` handles per-entry tag/qualifier/permission formatting.
- Supports `TEXT_ABBREVIATE`, `TEXT_NUMERIC_IDS`, `TEXT_SOME_EFFECTIVE`, `TEXT_ALL_EFFECTIVE`, `TEXT_SMART_INDENT`.
- `snprint_uint`, `user_name`, `group_name` helpers for ID/name conversion.

## Dependencies
- libc user/group lookup (`getpwuid`, `getgrgid`).
- `misc.h` quoting helpers (`__acl_quote`).
- Internal object conversion macros and dynamic `string_obj` allocation.

## Integration role
Central presentation layer for ACL diagnostics and CLI-style textual interoperability.

## Risks
- Name lookups are locale/NSS dependent and may vary across environments.
- Buffer-growth loop relies on successful realloc; OOM returns NULL after partial work.
- Effective-rights display depends on presence/correct selection of mask entry.

## Study notes
The routine computes required length semantics similarly to modern `snprintf` behavior and tries to preserve stable column alignment with tab heuristics.
