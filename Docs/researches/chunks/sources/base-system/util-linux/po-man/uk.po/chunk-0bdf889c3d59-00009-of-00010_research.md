## Chunk Notes: `sources/base-system/util-linux/po-man/uk.po` (bytes `2097152-2359296`)

**Purpose**
- This chunk is part of the Ukrainian gettext catalog for util-linux manpages (`po-man/uk.po`).
- It maps manpage source strings (`msgid`) to Ukrainian translations (`msgstr`) for many tools in `sys-utils`, `term-utils`, and `text-utils`.

**Important symbols / configuration**
- `msgid` / `msgstr`: canonical gettext translation pairs.
- Source anchors like `#: ../sys-utils/unshare.1.adoc:...` tie each string to a specific manpage line.
- Flags:
  - `#, fuzzy` indicates stale/uncertain translations needing review.
  - `#, no-wrap` preserves formatting-sensitive lines.
- Markup-sensitive tokens must stay intact: `*--option*`, `_arg_`, `**bold**`, escape sequences, code blocks, and paths.

**Dependencies**
- Depends on gettext/PO processing in the util-linux docs pipeline.
- Depends on upstream AsciiDoc manpage sources (e.g., `swapon.8.adoc`, `umount.8.adoc`, `agetty.8.adoc`).
- Runtime output quality depends on correct preservation of manpage markup conventions during localization.

**Integration role**
- Feeds localized manpage generation for `uk` locale.
- This chunk covers options/behavior text for: `swapon/swapoff`, `switch_root`, `tunelp`, `umount`, `unshare`, `wdctl`, `zramctl`, `agetty`, `mesg`, `script/scriptlive/scriptreplay`, `setterm`, `wall`, `write`, `col`, `colcrt`, `colrm`, `column`.

**Risks observed in this chunk**
- Many untranslated entries (`msgstr ""`), especially around newer options and examples (`unshare`, `script*`, `agetty`, `umount`, `zramctl`), causing mixed-language manpages.
- Multiple `fuzzy` entries indicate potential semantic drift from old source text.
- Apparent translation defects/typos that can mislead users:
  - Wrong heading carryover (e.g., `FSTAB CONFIGURATION` mapped to old “date-time” text).
  - Potential helper-path confusion (`umount` helper line appears translated as `/sbin/mount...`).
  - Typos like `cgorup`.
- Markup fragility: malformed emphasis/escaping (example includes odd `**switch_root*` pattern), which can break rendered man formatting.

**Study notes**
- Prioritize reviewing all `fuzzy` and empty `msgstr` entries first; they cluster around recently added upstream docs/options.
- Validate option names and literals remain exact (`--forward-signals`, `--kill-child`, `--map-users`, `--log-io`, etc.).
- Run consistency pass for technical nouns and kernel/user-namespace terminology across related pages (`unshare`, `umount`, `script*`).
- Add QA checks for formatting integrity (asterisks, underscores, backslashes, code blocks) before publishing localized manpages.
