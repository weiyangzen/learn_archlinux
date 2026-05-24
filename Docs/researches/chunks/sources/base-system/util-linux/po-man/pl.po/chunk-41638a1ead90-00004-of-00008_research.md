## `sources/base-system/util-linux/po-man/pl.po` (chunk `00004/00008`)

### Purpose
This chunk is a Polish gettext catalog segment for util-linux manpages (`po-man/pl.po`). It localizes documentation strings from many AsciiDoc sources (for example `misc-utils/*.adoc`, `schedutils/*.adoc`, `sys-utils/*.adoc`) into Polish via `msgid`/`msgstr` pairs.

### Important symbols/configuration in this chunk
- Gettext structure: `msgid`, `msgstr`, source refs (`#:`), flags (`#, fuzzy`, `#, no-wrap`).
- Translation quality markers:
  - `fuzzy` entries indicate uncertain/outdated translations needing review.
  - Several entries have empty `msgstr ""` (untranslated strings).
- Embedded technical tokens that must remain exact in translations:
  - CLI options and metavars (`--ct-filter`, `--highlight`, `_expression_`, etc.).
  - Env vars (`LSBLK_DEBUG`, `LSBLK_COLUMNS`, `LSCLOCKS_COLUMNS`, `LSLOCKS_COLUMNS`).
  - Manpage cross-references (`*foo*(1)`, `*bar*(2)`, RFC links).
  - Literal paths (`/sys/dev/block`, `/proc/...`, `/dev/...`) and shell examples.

### Dependencies
- Upstream English manpage sources referenced in comments (e.g., `../misc-utils/lsblk.8.adoc`).
- Gettext/manpage localization toolchain (PO parsing/compilation and manpage generation).
- Formatting conventions from AsciiDoc/man macros reflected inside translatable strings.

### Integration role
- Serves as the localization layer between util-linux source manpages and generated Polish manpages.
- This chunk covers a broad tool surface (`logger`, `look`, `lsblk`, `lsclocks`, `lslocks`, `mcookie`, `namei`, `pipesz`, `rename`, `uuid*`, `waitpid`, `whereis`, `wipefs`, `chrt`, `coresched`, `ionice`, `taskset`, `uclampset`, `chcpu`, `chmem`, `choom`, `dmesg`, `eject`), so changes here directly affect Polish documentation consistency across core admin commands.

### Risks observed in this chunk
- High density of `fuzzy` entries suggests drift from upstream English docs (semantic mismatch risk).
- Empty `msgstr` fields cause untranslated output in Polish manpages.
- Complex option syntax/examples are easy to break if punctuation/placeholders are altered.
- Some visible wording artifacts/typos and mixed old/new terminology imply potential QA debt.
- Newer feature docs (experimental filters/counters, new sched policies, new tools) are especially likely to lag.

### Study notes
- Prioritize review of:
  1. `fuzzy` and empty `msgstr` entries first.
  2. Strings with shell syntax, placeholders, and references.
  3. Rapidly evolving pages (`lsblk`, `lslocks`, scheduler tools, UUID tools).
- Validate that translations preserve:
  - option names exactly,
  - argument metavars and quoting,
  - exit-code semantics,
  - machine-parsable examples.
