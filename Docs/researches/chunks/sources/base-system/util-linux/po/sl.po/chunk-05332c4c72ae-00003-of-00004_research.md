## `sources/base-system/util-linux/po/sl.po` (CHUNK `chunk-05332c4c72ae-00003-of-00004`)

### Purpose
Slovenian gettext catalog for `util-linux` user-facing text.  
This chunk is dominated by translated CLI help, status, and error messages for many utilities (`ipcs`, `lsipc`, `irqtop/lsirq`, `losetup`, `lscpu`, `lsmem`, `lsns`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `zramctl`, `agetty`, `script*`, `more/pg/column/hexdump`, etc.).

### Important symbols/configuration observed
- Gettext units: `msgid` / `msgstr`.
- Metadata flags:
  - `#, fuzzy` (translation uncertain/outdated).
  - `#, c-format` / `#, no-c-format` (format-string handling).
- Source mapping comments: `#: path/file.c:line`.
- Plural handling present: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Obsolete entries present at end (`#~`), indicating retired strings retained for translator history.

### Dependencies
- Build/runtime i18n pipeline: GNU gettext (`xgettext`, `msgfmt`) + libc/libintl locale loading.
- Tight coupling to upstream C source strings and format placeholders from many `util-linux` modules.

### Integration role
- Provides Slovenian UX for command help and diagnostics across core system tools.
- Directly affects operator comprehension for command usage, safety warnings, and error handling in localized environments.

### Risks in this chunk
- High count of `fuzzy` entries and many empty `msgstr ""` entries -> partial localization and potential inconsistency.
- Format-specifier drift risk in `c-format` strings (`%u/%d/%ju/%<PRI...>` changes across upstream updates).
- Evidence of encoding/mojibake-like glyph corruption (`�`) in displayed text; likely charset/path handling issue that should be verified in raw file.
- Some split key/value msgids (`"size="`, `"bytes="`, etc.) increase semantic mismatch risk if translators convert them into full sentences.
- Help text for newer options appears untranslated in many places, reducing usability parity.

### Study notes
- Prioritize QA on:
  1. `c-format` entries (strict placeholder parity).
  2. Plural forms (`msgid_plural` correctness).
  3. `fuzzy` entries tied to safety/privilege tools (`mount`, `nsenter`, `setpriv`, `swapon`).
- Run `msgfmt --check --check-format` on `sl.po` as first validation gate.
- Compare this chunk against current POT for changed option docs in rapidly-evolving utilities (`lscpu`, `nsenter/unshare`, `setpriv`, `zramctl`).
