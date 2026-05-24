## `sources/base-system/util-linux/po/sl.po` (chunk `05332c4c72ae-00001-of-00004`)

### Purpose
- Slovenian gettext catalog (`.po`) for `util-linux` user-facing text.
- Maps English `msgid` strings from many utilities/libraries to Slovenian `msgstr` translations.
- Covers CLI help text, prompts, warnings, errors, and partition/filesystem terminology.

### Important symbols / configuration in this chunk
- PO header metadata:
  - `Project-Id-Version: util-linux 2.13-pre6` (very old project tag)
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2006-03-05`
  - `Content-Type: ... charset=ISO-8859-2`
- Core PO constructs:
  - `msgid` / `msgstr`
  - Source refs via `#:` (e.g., `disk-utils/*.c`, `libfdisk/src/*.c`, `libmount/src/*.c`, `login-utils/*.c`)
  - Flags like `#, fuzzy` and `#, c-format`
  - Plural entries (`msgid_plural` + `msgstr[0/1]`) appear in several places.
- Scope in this chunk is broad: disk tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`, `fsck*`), shared libs (`libfdisk`, `libmount`), and login/account tools.

### Dependencies
- Build/runtime i18n flow depends on gettext tooling (`msgfmt`, `xgettext`) and locale loading (`libintl` behavior in util-linux binaries).
- Tight coupling to source message keys: if English `msgid` changes, translation can go stale or drop unless merged/updated.
- `c-format` strings depend on format-placeholder compatibility with C printf semantics.

### Integration role
- Non-code asset, but directly affects operator UX, script readability, and troubleshooting quality in Slovenian locales.
- Centralized translation layer reused by many util-linux binaries; one file influences many commands.
- Critical for safety-sensitive workflows (partitioning/mounting), where prompt clarity matters.

### Risks observed in this chunk
- Many entries are `fuzzy` or empty `msgstr`, implying incomplete or outdated translation coverage.
- Metadata mismatch suggests long-term drift (`PO-Revision-Date` 2006 vs modern `POT-Creation-Date` 2026).
- Visible mojibake (`�`) indicates charset/encoding migration risk (legacy `ISO-8859-2` vs UTF-8 ecosystems).
- `c-format` translations can introduce runtime formatting errors if placeholders diverge.
- Inconsistent terminology across tools can confuse users during destructive operations (write/erase/repartition prompts).

### Study notes
- Treat this file as localization data, not behavior logic; validate with msgfmt checks and runtime locale smoke tests.
- Prioritize review of:
  - `#, fuzzy` entries
  - Empty translations
  - Safety prompts (`write table`, `wipe`, `discard`, `failed to ...`)
  - `c-format` and plural forms
- For modernization, a UTF-8 conversion + normalization pass should be evaluated carefully to avoid breaking historical translations.
