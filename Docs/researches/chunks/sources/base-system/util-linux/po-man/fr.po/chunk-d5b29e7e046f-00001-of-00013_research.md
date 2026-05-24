## `sources/base-system/util-linux/po-man/fr.po` (chunk `00001/00013`) — Research Notes

### Purpose
- French gettext catalog for util-linux man pages (`util-linux-man`), mapping English `msgid` strings from AsciiDoc sources to French `msgstr`.
- This chunk covers shared man-page fragments (`man-common/*.adoc`) and a large portion of `disk-utils/*` docs (`addpart`, `blockdev`, `cfdisk`, `fdisk`, `fsck`, `mkfs*`, `mkswap`, `partx`, `sfdisk`, etc.).

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: util-linux-man 2.41-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-03-09`
  - `Language: fr`, `Plural-Forms: nplurals=2; plural=(n >= 2);`
- Core PO mechanics present:
  - `msgid` / `msgstr`, source refs (`#:`), flags (`#, fuzzy`, `no-wrap`)
  - Translator comments and substitution constraints (e.g., keep `*{command}*`, `{plus}`, `%1` unchanged)
- Markup-sensitive content is pervasive: AsciiDoc formatting (`*bold*`, `_italic_`, links, literal paths, option syntax).

### Dependencies
- Depends on gettext/PO tooling and util-linux manpage generation pipeline consuming this catalog.
- Tight coupling to source AsciiDoc files referenced by `#:`; upstream text churn directly impacts fuzzies and untranslated entries.
- Relies on correct preservation of placeholders, option spellings, and markup syntax for rendered manpage integrity.

### Integration Role
- Acts as localization layer for packaged French man pages in util-linux.
- Shared strings in `man-common` propagate across many commands, so mistakes here have broad downstream impact.
- Command-specific sections in this chunk localize behavior-critical admin docs (partitioning, fs checks, swap setup).

### Risks Observed in This Chunk
- Multiple `#, fuzzy` entries indicate uncertain/stale mappings (notably new `--annotate` / `--hyperlink` texts still carrying old colorization translation).
- Several untranslated `msgstr ""` entries for newly added content (e.g., `NO_COLOR` support text, `LIBSMARTCOLS_JSON`, some `mkswap` endianness lines).
- High risk of semantic drift because `POT` is newer than `PO revision`.
- Formatting/token safety risk: many strings include placeholders and command syntax where minor translation mistakes can break meaning or generated output.

### Study Notes
- Prioritize review of all `fuzzy` and empty `msgstr` entries before release.
- Validate with strict PO checks (`msgfmt --check --check-format`) and a rendered man-page smoke pass for option/placeholder fidelity.
- In later chunks, verify consistency of recurring technical terms (`partition`, `secteur`, `lecture seule`, `verrou BSD`) across commands.
