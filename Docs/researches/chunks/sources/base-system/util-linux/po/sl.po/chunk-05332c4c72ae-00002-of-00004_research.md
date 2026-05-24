### `sources/base-system/util-linux/po/sl.po` (CHUNK `chunk-05332c4c72ae-00002-of-00004`)

**Purpose**
- This chunk is a Slovenian gettext catalog segment for util-linux CLI tools.
- It localizes help text, errors, warnings, and status output for many binaries (`login-utils/*`, `misc-utils/*`, `sys-utils/*`, `schedutils/*`).

**Important symbols/configuration**
- Core PO constructs in use: `msgid`, `msgstr`, `#, fuzzy`, `#, c-format`, `msgid_plural`, `msgstr[0..]`.
- Source mapping comments (`#: path:line`) tie each string to specific C callsites.
- Heavy option/help coverage (`--json`, `--raw`, `--noheadings`, `--filter`, etc.) means this file is part of user-facing CLI contract.
- Format-sensitive strings include complex specifiers (`%s`, `%d`, `%<PRId64>`, `%ju`) and embedded newlines.

**Dependencies**
- GNU gettext toolchain and locale loading at runtime.
- util-linux command implementations referenced in comments (e.g., `lsfd.c`, `findmnt.c`, `hwclock.c`, `dmesg.c`).
- Correct plural handling depends on Slovenian plural rules plus valid `msgstr[n]` entries.

**Integration role**
- Central localization layer for operational/system tools; impacts usability and safety messaging across account/login, storage, IPC, scheduling, and kernel diagnostics commands.
- Also acts as translation coverage indicator: many entries are still empty or fuzzy, so runtime may fall back to English.

**Risks observed in this chunk**
- Many `fuzzy`/empty translations: potential outdated or incorrect wording.
- Placeholder mismatch risk in `c-format` strings could break output or produce runtime format issues.
- Mojibake/encoding artifacts (`�`) appear in existing `msgstr` text, indicating possible charset/history issues.
- Security-critical messages (`bad security`, destructive ops, auth/session errors) may be mistranslated or untranslated, raising operator error risk.
- Option-description drift risk: translated text may not match current behavior as commands evolve.

**Study notes**
- Prioritize QA for high-impact tools in this chunk: `su/sulogin`, `blkdiscard/wipefs/fstrim`, `findmnt/lsblk`, `dmesg`, `hwclock`.
- Run automated checks for:
  - format specifier parity (`msgid` vs `msgstr`),
  - fuzzy/empty entry counts,
  - encoding validity (UTF-8),
  - plural completeness for `msgid_plural` blocks.
- For follow-up chunks, track whether untranslated/fuzzy density decreases or clusters by subsystem.
