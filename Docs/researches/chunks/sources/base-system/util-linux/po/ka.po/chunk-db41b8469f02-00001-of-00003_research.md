## `sources/base-system/util-linux/po/ka.po` (Chunk 1/3)

### Purpose
Georgian (`ka`) gettext catalog for `util-linux` user-facing strings.  
This chunk mainly covers disk/partitioning, filesystem, mount/login, and low-level system utility messages.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: util-linux 2.38-rc4`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2022-12-23`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Standard gettext units:
  - `msgid`/`msgstr` pairs
  - source refs (`#: path:line`) linking strings to C files
  - flags like `#, fuzzy` indicating uncertain/outdated translations
- Scope in this chunk includes strings from:
  - `disk-utils/*` (`fdisk`, `cfdisk`, `sfdisk`, `mkswap`, `mkfs.*`, etc.)
  - `libfdisk/src/*`, `libmount/src/*`
  - `login-utils/*`, `lsfd-cmd/*`, `misc-utils/*`

### Dependencies
- GNU gettext toolchain/runtime behavior (`msgfmt`, `msgmerge`, locale loading).
- Tight coupling to upstream `util-linux` source string keys (`msgid` must match exactly).
- Plural handling depends on `Plural-Forms` correctness for Georgian.

### Integration role
Acts as the Georgian localization layer for many core system commands.  
At runtime, translated strings are used in CLI help text, prompts, warnings, and errors across critical admin workflows (partitioning, mounting, authentication tools).

### Risks observed in this chunk
- **Staleness drift:** POT date is 2026 while PO revision is 2022, implying potential lag.
- **Coverage gaps:** many entries still have empty `msgstr ""` (falls back to English).
- **Quality uncertainty:** numerous `fuzzy` entries and some awkward/misleading translations suggest semantic risk in critical prompts.
- **Operational UX risk:** unclear translation in destructive disk operations (`fdisk/sfdisk/cfdisk`) could increase operator error.

### Study notes
- Prioritize review of `fuzzy` and empty translations in high-risk commands (`fdisk`, `sfdisk`, `mkswap`, `mount/login` paths).
- Validate catalog with gettext checks (`msgfmt --check`) and plural-form correctness.
- Compare against current template (`msgmerge`) to reconcile new/changed upstream strings.
- Pay attention to confirmation prompts and irreversible-action wording for translation clarity and safety.
