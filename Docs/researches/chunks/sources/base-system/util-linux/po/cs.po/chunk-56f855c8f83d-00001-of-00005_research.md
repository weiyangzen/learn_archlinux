## CHUNK Notes: `sources/base-system/util-linux/po/cs.po` (bytes 0–262144)

### Purpose
- Czech gettext catalog for `util-linux` user-facing strings.
- Maps `msgid` (English source text) to `msgstr` (Czech translation) across many utilities (`fdisk`, `cfdisk`, `sfdisk`, `mount`, `fsck`, `mkswap`, `partx`, `libfdisk`, `libmount`, etc.).
- Includes translator glossary and policy comments to keep terminology consistent.

### Important symbols / configuration
- PO header defines key metadata:
  - `Project-Id-Version: util-linux 2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-15`
  - `Language: cs`
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`
- Standard gettext structures present:
  - `msgid`, `msgstr`, `msgid_plural`, plural `msgstr[0..2]`
  - source references (`#:`), translator notes, and flags like `#, fuzzy`.
- Early-file glossary/TODO notes are operationally important (terminology normalization, placeholder-style migration hints).

### Dependencies
- Depends on GNU gettext/i18n toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime localization via libc/gettext.
- Coupled to upstream C sources by `#:` references and exact format strings (`%s`, `%d`, `%<PRIu64>`, etc.).
- Indirectly tied to util-linux library modules (`libfdisk`, `libmount`, helpers), since those emit translatable strings.

### Integration role
- Pure presentation-layer asset: no algorithmic behavior, but directly affects CLI UX, warnings/errors, and help output.
- High breadth: one PO file centralizes text for many binaries/libraries, so translation defects propagate widely.
- Critical for installer/recovery/admin workflows where messages must be precise (partitioning, fsck, mount errors).

### Risks observed in this chunk
- Multiple `fuzzy` entries and some empty/unfinished translations (`msgstr ""`) indicate potential stale or incomplete localization.
- Format-string integrity risk: translations must preserve placeholders and ordering exactly.
- Commented translator TODOs and typo notes suggest known quality debt/inconsistency.
- Terminology drift risk across tools due very large scope (disk labels, GPT/MBR terms, swap/fsck/mount vocabulary).

### Study notes
- Run validation passes focused on this file:
  - `msgfmt --check --check-format`
  - report fuzzy/untranslated counts (`msgattrib`/`msggrep`).
- Track placeholder-heavy entries first (especially with `PRI*` macros and multi-argument formats).
- Preserve and enforce glossary conventions in future updates to avoid cross-command wording divergence.
- Since this is chunk `1/5`, re-check risks after full-file view (counts/consistency can’t be finalized from partial content).
