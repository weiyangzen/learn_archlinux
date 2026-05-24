## `sources/base-system/util-linux/po/uk.po` (chunk `1aea8199a4fd-00001-of-00005`)

### Purpose
- GNU gettext PO catalog for Ukrainian (`Language: uk`) translations in util-linux.
- Maps English `msgid` strings to Ukrainian `msgstr` across many utilities (`fdisk`, `sfdisk`, `mkswap`, `fsck`, `partx`, `libfdisk`, shared headers).

### Important symbols/configuration
- PO metadata defines translation context and lifecycle:
  - `Project-Id-Version: util-linux 2.42-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2026-03-26`
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural logic)
- Source references (`#:`) tie each message to exact C source files/lines.
- Extensive use of format strings (`%s`, `%d`, `%ju`, `%<PRIu64>`) and plural blocks (`msgid_plural` + `msgstr[0..3]`).

### Dependencies
- Build-time: gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and util-linux i18n integration.
- Runtime: locale environment (`LANG/LC_MESSAGES=uk_*`) and gettext lookup domains used by util-linux binaries.

### Integration role
- Central localization layer for user-visible CLI text: usage/help output, prompts, warnings/errors, partition-type names, and diagnostics from both app code and `libfdisk`.
- Shared strings in headers (`include/c.h`, `pt-gpt-partnames.h`, `pt-mbr-partnames.h`) propagate to multiple tools consistently.

### Risks observed in this chunk
- Placeholder/format mismatch risk is high due many printf-style tokens and plural forms.
- Semantic drift risk: a few entries look suspicious in this chunk (example patterns where meaning seems shifted, such as “invalid start argument” translated like “invalid length”, and “Minimum size...” rendered as “Maximum size...”).
- Behavior-sensitive prompts can be risky if translated incorrectly (confirmation tokens, yes/no flows).
- Chunk ends mid-message, so this is a partial view and not a complete validation of file consistency.

### Study notes
- Validate with strict checks: `msgfmt --check --check-format`.
- Audit high-risk entries first:
  - destructive operations (`write partition table`, `wipe`, `discard`, delete prompts)
  - numeric/size boundary messages
  - all `%...` specifiers and pluralized forms.
- Compare Ukrainian strings against upstream POT for semantic accuracy, not only syntax.
- Re-check entries where untranslated literals (`yes`, `y/n`) may be intentionally required by parsing logic.
