## CHUNK Notes — `sources/base-system/util-linux/po/sv.po` (bytes 262144–524288)

### Purpose
This chunk is a **Swedish gettext catalog segment** for util-linux, mapping `msgid` (upstream English UI strings) to `msgstr` (Swedish translations) for many commands (`login-utils`, `lsfd-cmd`, `misc-utils`, `schedutils`, `sys-utils`).

### Important symbols / configuration
- `#:` source references (e.g., `login-utils/login.c:1347`) bind each string to exact code locations.
- `#, c-format` marks format-string entries requiring placeholder integrity (`%s`, `%d`, `%ju`, etc.).
- `#, fuzzy` marks translations needing review; these are likely stale after upstream text changes.
- Pluralized entries use `msgid_plural` + `msgstr[0]/msgstr[1]`.
- CLI/help text coverage is broad: options, errors, warnings, and usage blocks.

### Dependencies
- Depends on **gettext/msgfmt** tooling and util-linux i18n build flow.
- Content depends on many util-linux modules (not code in this file, but referenced by path), including:
  - auth/session tools (`login`, `su`, `sulogin`, `newgrp`, `vipw`)
  - inspection/reporting tools (`lsblk`, `findmnt`, `lsfd`, `dmesg`, `lslocks`)
  - scheduler/sysadmin tools (`chrt`, `ionice`, `taskset`, `uclampset`, `blkdiscard`, `blkzone`, etc.)

### Integration role
- This file is a **UI contract layer**: it does not change logic, but directly affects operator-facing behavior, usability, and troubleshooting quality in Swedish locales.
- It tracks upstream feature evolution (new flags, new commands, changed usage syntax) through updated msgids.

### Risks observed in this chunk
- Multiple `fuzzy` and some untranslated/English `msgstr` entries suggest localization lag.
- High risk of **format-specifier mismatch** in `c-format` strings when upstream text changes.
- Help/usage drift risk: translated option descriptions can become semantically outdated (especially for newly added flags like JSON, new argument names, revised syntax).
- Terminology inconsistency across tools (e.g., mixed translations for similar concepts like raw/json/filter/context) can reduce operator clarity.

### Study notes
- Prioritize review of:
  1. all `#, fuzzy` entries,
  2. entries with empty or English `msgstr`,
  3. `c-format` strings for placeholder parity/order.
- This chunk shows significant updates around:
  - modern output modes (`--json`, `--hyperlink`, `--summary`),
  - namespace/process tooling (`getino`, pidfd-related messages),
  - storage/device introspection command help growth.
- For research continuity, compare this chunk with adjacent chunks to identify whether fuzzy/untranslated density is localized or systemic across `sv.po`.
