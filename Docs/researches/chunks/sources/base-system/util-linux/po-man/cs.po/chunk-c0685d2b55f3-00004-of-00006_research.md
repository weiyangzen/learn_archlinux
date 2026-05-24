## CHUNK: `sources/base-system/util-linux/po-man/cs.po` (bytes 786432–1048576)

### Purpose
This chunk is a **Czech gettext PO translation segment** for util-linux man pages (`po-man`). It maps English manpage source strings (`msgid`) from `../sys-utils/*.adoc` to Czech `msgstr` values.

### Important symbols / configuration
- `msgid` / `msgstr`: source vs translated text.
- Flags:
  - `#, fuzzy` = translation likely outdated/needs review.
  - `#, no-wrap` = preserve line breaks exactly.
- Source references like `#: ../sys-utils/mount.8.adoc:...` tie each string to upstream AsciiDoc manpage lines.
- Inline manpage markup must be preserved: `*option*`, `_arg_`, escaped sequences (`\040`, `\011`), placeholders like `{ADJTIME_PATH}`, `{copyright}`.
- Many entries are `msgstr ""` (untranslated), especially in newer/expanded sections.

### Dependencies
- Depends on util-linux AsciiDoc man sources in `sys-utils/*.adoc`.
- Depends on gettext toolchain semantics (`msgfmt`, PO flags, fuzzy workflow).
- Semantically coupled to command behaviors/options in manpages (e.g., `mount`, `hwclock`, `losetup`, `fstrim`, `flock`, IPC tools).

### Integration role
- Feeds localized manpage generation for Czech docs in util-linux packaging.
- Acts as a documentation compatibility layer: when upstream options change, PO entries must track exact syntax and semantics.
- This chunk specifically covers a large sys-utils span (fallocate/flock/fsfreeze/fstab/fstrim/hwclock/ipc*/irq*/ls*/mount).

### Risks
- High `fuzzy` + empty `msgstr` density suggests **translation drift** vs upstream.
- Option-token mistranslations (e.g., short/long flags) can mislead users and cause operational mistakes.
- Placeholder/escape/markup corruption risk:
  - broken `{...}` tokens,
  - malformed escapes (`\040` etc.),
  - altered `*--option*` literals.
- Chunk is partial (starts/ends mid-entry), so consistency issues may exist outside visible range.

### Study notes
- Prioritize review of:
  1. `fuzzy` entries for CLI options and warnings.
  2. untranslated `msgstr ""` in safety-critical docs (`mount`, `hwclock`, `losetup`, `fstrim`).
  3. formatting-sensitive strings (`no-wrap`, placeholders, escaped whitespace).
- Verify technical parity against referenced `.adoc` lines before polishing Czech style.
