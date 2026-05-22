# Research: sources/base-system/bash/lib/intl/log.c

## Purpose
Appends untranslated message occurrences to a log file for diagnostics/localization workflows.

## Important Symbols / Config
- `_nl_log_untranslated(...)`: exported logger.
- `_nl_log_untranslated_locked(...)`: internal implementation.
- `print_escaped(...)`: emits quoted escaped msg strings.
- `MSGCTXT_SEPARATOR` (`'\004'`) to split context from msgid.
- Caches `last_logfilename` and `last_logfile` to reuse file handle.

## Dependencies
- stdio/stdlib/string.
- Optional libc lock macros in `_LIBC` builds.

## Integration Role
Used when translation lookup fails and logging is enabled, producing `.po`-style stubs for missing entries.

## Risks
- In non-`_LIBC` builds, shared static cache is not protected by lock here.
- Log file path changes trigger close/reopen each time; failure leaves silent drop.
- No fsync or durability guarantees.

## Study Notes
- Output format is intentionally close to gettext catalog snippets (`domain`, `msgctxt`, `msgid`, `msgstr`).
