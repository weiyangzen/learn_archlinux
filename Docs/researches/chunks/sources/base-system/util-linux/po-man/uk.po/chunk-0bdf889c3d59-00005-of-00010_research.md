## `sources/base-system/util-linux/po-man/uk.po` (chunk `00005/00010`)

### Purpose
Ukrainian gettext catalog for util-linux manpages (`po-man`).  
This chunk maps English `msgid` strings from many manpage sources (`../misc-utils/*.adoc`, `../schedutils/*.adoc`, `../sys-utils/*.adoc`) to Ukrainian `msgstr`.

### Important symbols / configuration seen
- PO structure markers: `msgid`, `msgstr`, translator comments, source refs (`#:`), flags.
- Flags with workflow impact:
  - `#, fuzzy` = translation likely outdated/needs review.
  - `#, no-wrap` = preserve line formatting (important for command examples/tables).
- Placeholders/macros that must remain structurally intact:
  - AsciiDoc emphasis and placeholders: `*...*`, `_name_`, `{runstatedir}`, `{command}`, `{colon}`, `{copyright}`.
  - Literal command examples and option forms (`--pid`, `-C`, `-o`, etc.).
- Observed scope in this chunk: manpages for `rename`, `uuidd`, `uuidgen`, `uuidparse`, `waitpid`, `whereis`, `wipefs`, `chrt`, `coresched`, `ionice`, `taskset`, `uclampset`, `adjtime_config`, `blkdiscard`, `blkzone`, `blkpr`, `chcpu`, `chmem`, `choom`, `ctrlaltdel`, `dmesg`, `eject`, `fallocate`.

### Dependencies
- GNU gettext toolchain (`msgfmt`, merge/update workflow).
- Upstream util-linux manpage AsciiDoc sources referenced in `#:` paths.
- Build/docs pipeline that compiles translated manpages from PO entries.

### Integration role
This file is a localization layer between upstream manpage text and packaged Ukrainian docs.  
Correctness here directly affects CLI help/manpage accuracy for distro users.

### Risks in this chunk
- Many `msgstr ""` untranslated entries remain.
- Multiple `fuzzy` entries include option/semantic updates (e.g., `rename` expression→substring, newer `chrt` policy/options, `waitpid` syntax changes).
- Placeholder fragility: mistranslating/removing tokens (`_arg_`, `{colon}`, option dashes) can break rendered docs.
- Terminology/typo inconsistencies and minor mistranslations can alter technical meaning.
- Command examples/tables with `no-wrap` are sensitive to spacing and punctuation.
- Suspicious upstream placeholder still present (`RFC XXXX`) should be verified at source level before translating around it.

### Study notes
- Prioritize resolving `fuzzy` + empty `msgstr` for safety-critical/admin tools (`wipefs`, `blkdiscard`, scheduler and memory controls).
- Validate placeholders and inline markup with automated checks (`msgfmt --check`) and manual spot checks on rendered manpages.
- Review kernel/version-specific statements for precise wording (e.g., util-linux v2.42 behavior, kernel minimums).
- Keep CLI option spellings exact; translation should not alter option semantics or example commands.
