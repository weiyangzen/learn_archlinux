## `sources/base-system/util-linux/po-man/pl.po` (chunk `00001/00008`)
### Purpose
Polish gettext catalog for util-linux manpages (`msgid` English source strings, `msgstr` Polish translations). This chunk covers shared manpage fragments (`man-common/*`) plus large parts of `disk-utils/*` docs (`addpart`, `blockdev`, `cfdisk`, `fdisk`, `fsck`, `mkfs*`, `partx`, `raw`, `resizepart`, `sfdisk`).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux-man-2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-21`
  - `Plural-Forms: nplurals=3; ...` (critical for Polish plural logic)
- Structural markers:
  - `#:` source refs (e.g., `../disk-utils/fdisk.8.adoc:...`) tie each entry to upstream AsciiDoc.
  - flags like `fuzzy`, `no-wrap` indicate review status / formatting behavior.
- Placeholder-sensitive strings:
  - `{command}`, `{configfile}`, `{lib}`, `{firstversion}`, `%1`, and inline markup (`*...*`, `_..._`) must remain semantically intact.

### Dependencies
- Depends on upstream util-linux manpage source strings from `*.adoc`.
- Depends on gettext/PO processing in the documentation build path (msg extraction + localized output generation).
- High coupling to shared reusable fragments in `man-common/*` (one translation affects many manpages).

### Integration role
This file is the localization layer for Polish man docs in util-linux packaging. It centralizes translations for both common snippets and command-specific manuals, so downstream builds can emit Polish manpages consistently across many tools.

### Risks observed in this chunk
- Multiple `#, fuzzy` entries suggest potentially stale or unreviewed translations.
- At least one untranslated entry (`msgstr ""`) appears (e.g., `LIBSMARTCOLS_JSON` description).
- Semantic drift risk: some fuzzy strings still reflect old meanings (e.g., hyperlink/mountpoint wording reused for newer `--annotate`/`--hyperlink` text).
- Translator comments (`FIXME`) indicate known syntax/argument mismatches (`_mode_` vs `_when_`).
- Placeholder/markup integrity is fragile; incorrect edits could break rendered man formatting.
- Chunk ends mid-entry (partial file view), so full consistency cannot be judged yet.

### Study notes
- Priority review targets: all `fuzzy` entries, empty `msgstr`, and entries with translator `FIXME`.
- Because `man-common/*` text is reused broadly, fixing those first yields largest quality impact.
- Verify technical terms and units carefully (sector sizes, ioctl behavior, deprecated options) to avoid subtle operational mistranslations in sysadmin docs.
