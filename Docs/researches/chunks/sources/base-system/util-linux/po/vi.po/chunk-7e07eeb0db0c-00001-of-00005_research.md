## `sources/base-system/util-linux/po/vi.po` (CHUNK `chunk-7e07eeb0db0c-00001-of-00005`)

### Purpose
- Vietnamese localization catalog for `util-linux` CLI tools and shared libraries.
- Maps upstream English `msgid` strings to Vietnamese `msgstr` for user-facing output (help text, errors, prompts, warnings).

### Important symbols / configuration in this chunk
- PO header metadata:
  - `Project-Id-Version: util-linux-2.26-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2015-02-15`
  - `Language: vi`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation state markers:
  - `#, fuzzy` appears often (needs review).
  - Some entries have empty `msgstr ""` (untranslated in this slice).
- Source references (`#:`) span many util-linux components:
  - `disk-utils/*` (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `fsck*`, etc.)
  - `libfdisk/src/*`, `libmount/src/*`, `include/*`.
- Format-sensitive strings include C specifiers like `%s`, `%ju`, `%<PRIu64>`, `%d`, requiring exact placeholder compatibility.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) for catalog lifecycle.
- Runtime locale infrastructure (glibc locale selection, message lookup via gettext domains).
- Tight coupling to util-linux source string churn: when upstream changes `msgid`, this file must be merged/reviewed.

### Integration role
- This file is part of util-linux i18n assets used at build/install time.
- It directly affects safety-critical command UX in partitioning/mounting tools by localizing confirmations, warnings, and destructive-operation prompts.
- Acts as one locale variant among many under `po/`, feeding generated `.mo` catalogs.

### Risks observed in this chunk
- Major staleness risk: POT is from 2026 while PO revision is from 2015.
- High fuzzy/untranslated density can cause mixed-language output and ambiguous prompts.
- Placeholder mismatch risk in format strings could cause runtime formatting issues or misleading output.
- Terminology inconsistency across disk/partition concepts may increase operator error risk in destructive workflows.

### Study notes
- Prioritize review of `fuzzy`/empty entries in high-impact tools (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `mount` paths in this chunk).
- Run strict checks: `msgfmt --check --check-format`.
- Compare against current POT via `msgmerge` and inspect changed format specifiers first.
- Establish glossary consistency for partition/sector/label/UUID terms before broad translation refresh.
