### `sources/base-system/util-linux/po/zh_TW.po` (chunk `f8b465fa3273-00001-of-00004`)

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for `util-linux` CLI messages.
- Maps English `msgid` strings to localized `msgstr` used by many utilities (`fdisk`, `sfdisk`, `cfdisk`, `mount`, `login`, etc.).

**Important symbols / configuration in this chunk**
- PO header metadata:
  - `Project-Id-Version: util-linux 2.23.1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2013-06-07`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation units use:
  - `msgid` / `msgstr`
  - flags like `#, fuzzy` and `#, c-format`
  - source references (`#: disk-utils/...`, `libfdisk/...`, `libmount/...`, etc.)
- Large catalog coverage in this chunk includes disk partitioning, filesystem tools, mount/login flows, and partition-type name tables (`include/pt-gpt-partnames.h`, `include/pt-mbr-partnames.h`).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgfmt`, `msgmerge`) and locale runtime (`LC_MESSAGES`, `LANG`).
- Tight coupling to exact source strings from many util-linux subprojects; changed `msgid` values require merge/update.

**Integration role**
- Acts as a cross-cutting UX layer for nearly all user-facing diagnostics/help text in util-linux.
- Critical for safety-sensitive commands (partitioning, swap, mount) because warning clarity directly affects operator decisions.

**Risks observed in this chunk**
- Many entries are marked `fuzzy` or have empty `msgstr`, so runtime may fall back to English or stale wording.
- Header shows very old translation revision date vs recent POT date, implying likely drift.
- `c-format` messages are high risk if placeholders become mismatched during updates.
- Some translated wording appears awkward/inconsistent for destructive operations; this can reduce warning clarity.

**Study notes**
- For maintenance, prioritize:
  - safety/confirmation prompts (`write partition table`, `wipe`, `discard`, `mount` failures),
  - `c-format` entries,
  - fuzzy/untranslated entries.
- Because this is chunk `1/4`, final quality judgment needs remaining chunks before completeness/consistency conclusions.
