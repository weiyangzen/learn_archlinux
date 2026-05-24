## `sources/base-system/shadow/man/po/ru.po` (chunk 2/4)

### Purpose
This chunk is part of the Russian gettext catalog for Shadow suite manpages. It maps English `msgid` strings from generated man XML (`*.xml.out`) to Russian `msgstr` translations.

### Important symbols/configuration seen in this chunk
- Gettext structure: `msgid`, `msgstr`, translator comments, source refs (`#: login.1.xml.out:...`), and `#, fuzzy` markers.
- XML/itstool placeholders inside strings:
  - New-style placeholders like `<_:command-1/>`, `<_:filename-1/>`, `<_:option-1/>`
  - Inline semantic tags preserved in translation (`<emphasis>`, `<filename>`, `<envar>`, etc.)
- Heavy coverage of security/account docs and config knobs, including:
  - `login.defs` keys (e.g., `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`, `USE_TCB`, `ENCRYPT_METHOD`, `UID/GID` ranges, `CREATE_HOME`, `ENV_PATH`, `ENV_SUPATH`, etc.)
  - Account/auth files: `/etc/passwd`, `/etc/shadow`, `/etc/login.defs`, `/etc/pam.d/*`, `/etc/porttime`, `/var/run/utmp`, `/var/log/wtmp`, etc.
  - Commands/manpages: `login`, `su`, `passwd`, `useradd`, `newusers`, `pwck`, `pwconv`, `shadow(3)/(5)`, `suauth`, `porttime`, `nologin`.

### Dependencies
- GNU gettext PO toolchain.
- `itstool`/DocBook manpage generation flow (evidenced by `*.xml.out` and placeholder style).
- Shadow man source/man build system and localization install path for `ru` locale.

### Integration role
This file is a localization layer, not executable logic. At build/install time it feeds translated manpages/help text, especially for administrative/security tools where terminology precision matters.

### Risks in this chunk
- Many `#, fuzzy` entries indicate potentially stale or partially migrated translations.
- Mixed placeholder generations (`<placeholder-1/>` vs `<_:.../>`) suggest ongoing template migration; mistranslation can break markup rendering.
- Some `msgstr` are empty while `msgid` exists (untranslated output risk).
- Security-sensitive wording (password expiry/lock semantics, account disable behavior, date epochs) can be misread if translation drifts from source meaning.

### Study notes
- Treat this chunk as documentation-data QA work:
  1. Prioritize resolving `fuzzy` entries in auth/security manpages (`login`, `su`, `passwd`, `shadow`, `pw*`).
  2. Validate all placeholder/tag preservation mechanically.
  3. Check semantic consistency for lock/expire/inactive distinctions.
  4. Track untranslated `msgstr ""` entries and complete high-impact ones first.
