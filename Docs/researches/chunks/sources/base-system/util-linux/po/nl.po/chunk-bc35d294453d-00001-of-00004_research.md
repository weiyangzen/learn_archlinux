## `sources/base-system/util-linux/po/nl.po` (chunk `00001/00004`)

### Purpose
Dutch gettext catalog for `util-linux` user-facing strings.  
This chunk covers a large portion of CLI/help/error text for disk, filesystem, mount, and login utilities.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux-2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-16`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translation structure:
  - `msgid`/`msgstr` pairs with source refs (`#: path:line`)
  - `#, c-format` entries require strict placeholder parity
  - `#, fuzzy` flags mark uncertain/outdated translations
- Translator guidance embedded in comments:
  - Dutch style convention and domain terminology mappings
  - Multiple `FIXME` notes (capitalization/punctuation/wording consistency)

### Dependencies
- Gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Tight coupling to util-linux source strings across modules (`disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*`, etc.).
- Depends on stable format specifiers (`%s`, `%ju`, `%<PRIu64>`, plural forms).

### Integration role
- Provides Dutch localization for help output, prompts, warnings, and errors.
- Directly affects UX and operational safety messaging in partitioning/mount/fs tools (`fdisk`, `cfdisk`, `sfdisk`, `mkswap`, `fsck`, etc.).
- Used as one locale catalog among many in util-linux i18n packaging.

### Risks observed in this chunk
- Some entries are still `fuzzy` or untranslated (`msgstr ""`), causing fallback to English or inconsistent UX.
- Placeholder-sensitive strings are high risk: any mismatch can break formatting or produce incorrect runtime output.
- Mixed legacy/new wording and visible `FIXME` comments suggest unresolved quality debt.
- Security/operations-critical prompts are translated; ambiguity here can increase operator error risk.

### Study notes
- Validate `fuzzy`/empty entries in later chunks and prioritize high-impact commands (`fdisk/sfdisk/mount/fsck`).
- Run placeholder parity checks for all `c-format` strings before release.
- Review terminology consistency against top-of-file glossary and existing `FIXME` annotations.
- Track whether header dates/version indicate pending re-sync with newest POT updates.
