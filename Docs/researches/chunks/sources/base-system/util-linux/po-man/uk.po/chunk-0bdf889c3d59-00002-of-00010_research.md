## `sources/base-system/util-linux/po-man/uk.po` (chunk `00002/00010`)

### Purpose
Ukrainian gettext catalog segment for util-linux manpage translations (`po-man`). This chunk covers documentation strings for disk/partition tools (`partx`, `raw`, `resizepart`, `sfdisk`, `swaplabel`), terminal color config, `libblkid`, `libsmartcols` filter syntax, `libuuid` APIs, and login utilities (`chfn`, `chsh`, `last`, `login`).

### Important symbols/configuration patterns
- Standard gettext units: `msgid` (English source), `msgstr` (Ukrainian translation), source refs like `#: ../disk-utils/sfdisk.8.adoc:...`.
- Flags:
  - `#, no-wrap`: preserve line formatting.
  - `#, fuzzy`: translation may be outdated/needs review.
- Heavy AsciiDoc/manpage markup that must stay intact:
  - option markup like `*-n*, *--nr*`
  - placeholders like `_device_`, `__partition-number__`
  - escaped literals and tokens (`{plus}`, `{asterisk}`, `\\n`, `\\(`).
- Content includes user-visible config/env names (must remain exact): e.g. `NO_COLOR`, `TERMINAL_COLORS_DEBUG`, `SFDISK_DEBUG`, `BLKID_CONF`, `BLKID_FILE`, login.defs keys.

### Dependencies
- Depends on upstream util-linux AsciiDoc man sources (line refs in comments).
- Processed by gettext tooling (`msgfmt`/PO workflow) during manpage localization.
- Semantically coupled to command behavior and CLI options documented in util-linux binaries/libs.

### Integration role
- Feeds localized manpage/help documentation for Ukrainian users.
- Acts as a synchronization layer between upstream doc changes and translated output.
- Cross-cuts many subsystems (disk utils, libs, login tools), so translation drift here impacts broad doc quality.

### Risks observed in this chunk
- Multiple `fuzzy` entries indicate possible mismatch with updated upstream wording/options.
- At least a few entries appear untranslated/empty in `msgstr` (e.g. some `libblkid` / `scols-filter` lines), causing fallback or incomplete localization.
- High risk of markup breakage if translators alter formatting tokens, escapes, or option spellings.
- Technical accuracy risk in sensitive sections (`sfdisk --move-data`, discard/wipe operations, UUID semantics): mistranslation can mislead users in destructive operations.

### Study notes
- Prioritize review of `fuzzy` and empty `msgstr` items first.
- Validate option-name fidelity against upstream (`-N` vs `--partno`, `--time-format`, etc.).
- Spot-check complex docs with dense syntax:
  - `sfdisk` input formats and headers.
  - `terminal-colors.d` precedence and escape-sequence tables.
  - `libuuid` API contracts and return semantics.
- Run PO lint/compile checks after edits to catch format/escape regressions early.
