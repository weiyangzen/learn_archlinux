## CHUNK Research Notes — `sources/base-system/util-linux/po/et.po` (bytes `262144-524288`)

- **Purpose**
  - This chunk is part of the Estonian gettext catalog for util-linux (`et.po`).
  - It localizes runtime messages, errors, and `--help` text for many tools (notably `login-utils/*`, `lsfd-cmd/*`, `misc-utils/*`, `schedutils/*`, `sys-utils/*`).

- **Important symbols / configuration in this chunk**
  - `msgid` / `msgstr`: source English string and Estonian translation.
  - Source references (`#:`) map each string to exact C files/lines (for example `login-utils/su-common.c`, `misc-utils/lsblk.c`, `sys-utils/dmesg.c`).
  - Flags:
    - `#, c-format`: translation must preserve printf placeholders and types.
    - `#, fuzzy`: translation is tentative/outdated and needs review.
  - Plural handling appears via `msgid_plural` + `msgstr[0]`, `msgstr[1]`.
  - Many entries are currently untranslated (`msgstr ""`) in this slice.

- **Dependencies**
  - Depends on GNU gettext tooling and runtime locale loading.
  - Tied to util-linux command sources referenced in comments; string changes in C files drive PO updates.
  - Formatting safety depends on `msgfmt` checks (`c-format`, plural form consistency).

- **Integration role**
  - Acts as a shared localization layer across many executables; one PO file feeds user-visible text for broad command surface.
  - Critical for CLI UX parity: option descriptions, diagnostics, and security-relevant warnings (`su`, `sulogin`, `wipefs`, `blkdiscard`, etc.) are translated here.

- **Risks observed in this chunk**
  - High count of `fuzzy` and empty `msgstr` means mixed-language output and potentially stale wording.
  - `c-format`/plural mismatches are a correctness risk (broken formatting or runtime issues if placeholders diverge).
  - Apparent mojibake in excerpted `msgstr` content suggests encoding/display-path risk during editing/review.
  - Help text/options are dense; minor translation mistakes can mislead operational commands.

- **Study notes**
  - Prioritize review of:
    - `c-format` and plural entries first.
    - Security/operational messages (`su`, `sulogin`, destructive storage commands).
    - Option help blocks where mutual exclusivity/constraints are documented.
  - For this file, useful follow-up checks are `msgfmt --check` and targeted grep of `#, fuzzy` / empty `msgstr` to quantify remaining translation debt.
