## Chunk `chunk-c35900ba42bf-00003-of-00006` — `sources/base-system/util-linux/po-man/ko.po`

- **Purpose**
  - Korean gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` strings from `.adoc` man sources to Korean `msgstr`.
  - This chunk spans many manuals (`getopt`, `hardlink`, `kill`, `logger`, `lsblk`, `pipesz`, `rename`, `uuid*`, `taskset`, `chrt`, `dmesg`, `chmem`, etc.), so it is localization content, not command implementation code.

- **Important symbols / configuration patterns**
  - `msgid` / `msgstr`: source string and Korean translation target.
  - `#, fuzzy`: translation likely outdated or uncertain; should be reviewed before release.
  - `#, no-wrap`: preserve formatting exactly (critical for manpage layout/tables/examples).
  - Translator guards like `TRANSLATORS: Keep {plus} untranslated.` and similar (`{colon}`, `{copyright}`): placeholders/macros must remain intact.
  - Source anchors (`#: ../misc-utils/*.adoc:<line>`) tie each string to a specific upstream manpage location.

- **Dependencies**
  - Upstream AsciiDoc manpage files under `../misc-utils`, `../schedutils`, `../sys-utils`, etc.
  - Gettext/manpage localization toolchain (PO parsing, merge/update, localized manpage generation).
  - Consistency with macro expansion and AsciiDoc formatting rules (examples, tables, inline markup like `*bold*`, `_italics_`, backticks).

- **Integration role**
  - Feeds Korean manpage build artifacts for util-linux documentation packages.
  - Acts as a synchronization layer between evolving English docs and localized output; changed CLI options in upstream docs must be reflected here.

- **Risks observed in this chunk**
  - Many `msgstr ""` entries are untranslated; localized manpages will be partially English/incomplete.
  - Multiple `fuzzy` entries around changed option syntax (e.g., new flags/forms) risk semantic drift.
  - Highly technical option docs (e.g., `kill` pidfd form, `lsblk --filter/--ct`, `chrt` `SCHED_EXT`, `uuidgen` v6/v7, `chmem --memmap-on-memory`) are easy to mistranslate and can cause operational misuse.
  - Formatting-sensitive blocks (command examples, tables, escaped sequences) can break rendering if edited incorrectly.
  - Placeholder tokens and braces must be preserved exactly; mistranslation can break generated docs.

- **Study notes for follow-up**
  - Prioritize non-empty + non-fuzzy coverage for safety-critical/storage/scheduling tools in this chunk (`wipefs`, `blkdiscard`, `chcpu/chmem`, `taskset/chrt`, `dmesg`).
  - Validate newly added/changed options against referenced `.adoc` lines before translating.
  - Run a targeted QA pass for:
    - placeholder preservation (`{plus}`, `{colon}`, etc.),
    - example command correctness,
    - manpage formatting integrity (`no-wrap`/tables).
