## Chunk Notes: `sources/base-system/util-linux/po-man/uk.po` (partial)

- **Purpose**
  - Ukrainian gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` text to Ukrainian `msgstr`.
  - This chunk covers many `sys-utils` manuals, including `fallocate`, `flock`, `fsfreeze`, `fstab`, `fstrim`, `hwclock`, `ipc*`, `irqtop/lsirq`, `ldattach`, `losetup`, `lscpu`, `lsipc`, `lsmem`, and start of `lsns`.

- **Important symbols / configuration patterns**
  - PO structure: `msgid` (source), `msgstr` (translation), with source anchors `#:` back to `*.adoc` and line numbers.
  - Metadata flags seen here: `fuzzy`, `no-wrap`; `fuzzy` marks potentially stale/inexact translations.
  - Markup that must be preserved literally: `*--option*`, `_placeholder_`, `{copyright}`, `{ADJTIME_PATH}`, escaped spaces (`\040`) and tabs (`\011`), command examples, and ioctl/API names.
  - Several entries are untranslated (`msgstr ""`) in this chunk, indicating pending localization.

- **Dependencies**
  - Upstream manpage sources under `../sys-utils/*.adoc`.
  - Gettext PO toolchain semantics (format/flags/merge behavior).
  - Kernel/filesystem/userland terminology consistency from util-linux docs (e.g., ioctl names, mount options, kernel version notes).

- **Integration role**
  - Feeds localized manpage build/distribution for Ukrainian docs.
  - Acts as a translation layer only; behavior is defined by upstream man content, but translation quality directly affects operator understanding of system utilities.

- **Risks observed**
  - `fuzzy` entries around newer options (`--report-holes`, `--write-zeroes`, updated wording) risk semantic drift from current upstream.
  - Empty `msgstr` values cause English fallback or incomplete localization.
  - Minor wording/typo issues can alter technical meaning (especially for filesystem, timekeeping, and IPC semantics).
  - High-risk areas: placeholders/macros and option tokens must not be altered; broken formatting can corrupt rendered manpages.

- **Study notes**
  - Prioritize review of `fuzzy` + empty entries first; these likely correspond to upstream option additions/edits.
  - Cross-check translations where behavior changed (e.g., `losetup --remove`, `lscpu --list-columns`, `hwclock` drift/NTP notes).
  - Validate that technical tokens/macros remain exact while improving Ukrainian phrasing for operational clarity.
