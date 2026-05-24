## CHUNK Notes: `sources/base-system/util-linux/po/eu.po` (bytes `262144-524288`)

**Purpose**
- This chunk is a GNU gettext PO segment for Basque (`eu`) translations in util-linux.
- It maps English `msgid` strings from many utilities to localized `msgstr` values, mostly CLI help text, diagnostics, and runtime errors.

**Important symbols/configuration surfaced in this chunk**
- PO mechanics: `msgid`, `msgstr`, `#, c-format`, `#, fuzzy`, plural blocks (`msgid_plural` + indexed `msgstr`).
- High option density indicates broad CLI surface updates, including newer flags like:
  - `lsfd`: `--filter`, `--summary`, `--counter`, `--threads`, `--hyperlink`, `--inet`
  - `findmnt`: `--kernel=listmount`, `--uniq-id`, `--poll`, `--verify`
  - `lsblk`: custom counters (`--ct`), filters/highlighting, `--zoned`, `--properties-by`
  - many tool-specific advanced flags (`uuidd`, `hwclock`, `fallocate`, `blkdiscard`, `ipc*`, scheduler tools).

**Dependencies**
- Build/runtime i18n path depends on gettext toolchain and locale loading.
- Source references (`file.c:line`) bind entries to C modules across util-linux subprojects (`login-utils`, `misc-utils`, `sys-utils`, `schedutils`), so msg catalog freshness depends on sync with upstream source string changes.

**Integration role**
- This file is a shared localization layer for many independent binaries in util-linux.
- The chunk suggests one locale catalog centrally serving help/error UX consistency across system administration commands.

**Risks**
- Many entries are `fuzzy` or empty `msgstr ""`, so Basque users will see partial English fallback.
- `c-format` strings carry placeholder-order risk if translators change `%s/%d/%ju/...` semantics.
- Large-volume option/help churn raises drift risk: stale translations can become misleading even when technically valid.

**Study notes**
- Validate with `msgfmt --check --check-format` to catch format/placeholder issues.
- Track and prioritize `fuzzy` + empty entries by high-impact commands (`mount/findmnt/lsblk/hwclock/kill`).
- Because this is a mid-file chunk, confirm header metadata (plural forms, charset, language-team fields) in file start before concluding locale quality.
