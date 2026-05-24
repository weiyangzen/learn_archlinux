## CHUNK: `sources/base-system/util-linux/po/zh_CN.po` (bytes 0-262144)

### Purpose
Simplified Chinese gettext catalog for `util-linux`, mapping English UI/CLI strings (`msgid`) to Chinese (`msgstr`) across many components (notably disk/partition tools like `fdisk`, `sfdisk`, `cfdisk`, `partx`, filesystem/swap tooling, `libfdisk`, `libmount`, and login utilities).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux-2.40.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2024-08-27`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
- Structure and flags:
  - `#: file:line` references tie strings to source locations.
  - `#, c-format` marks format-sensitive strings (must preserve placeholders).
  - `#, fuzzy` indicates potentially outdated/unverified translations.
  - Some entries still have empty `msgstr` (untranslated).

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and util-linux i18n build pipeline.
- Source message templates (`.pot`) generated from C sources.
- Runtime locale resolution via libc/gettext (`LC_MESSAGES`, textdomain).

### Integration role
- Central localization asset consumed by many util-linux binaries at runtime.
- Affects safety-critical and high-impact command UX (partitioning, wipe/discard, mount/umount, swap setup, fsck prompts, destructive confirmations).
- Also provides translated partition type taxonomies (`pt-gpt-partnames.h`, `pt-mbr-partnames.h`) shown in interactive/list outputs.

### Risks observed in this chunk
- Placeholder safety risk in `c-format` strings (`%s`, `%zu`, `%<PRIu64>`, positional `%1$s`): any mismatch can break output or mislead users.
- `fuzzy` and empty translations can produce mixed-language UX and stale semantics.
- Some likely quality issues/inconsistencies visible in this chunk (terminology drift, typo-like option names, directional/menu wording mismatches) may confuse operators.
- In destructive workflows (write partition table, wipe/discard, resize), ambiguous translation is a usability/safety hazard.

### Study notes
- Treat this file as a high-blast-radius UX layer, not “just text”.
- Prioritize review of:
  1. `fuzzy` entries,
  2. empty `msgstr`,
  3. all `c-format` entries,
  4. confirmation/warning strings in `fdisk/sfdisk/cfdisk/mkswap/libmount`.
- This chunk is a partial view ending mid-entry; full-file validation is required before drawing completeness conclusions.
