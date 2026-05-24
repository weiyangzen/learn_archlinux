## CHUNK Notes — `sources/base-system/procps/po-man/pl.po` (chunk-27412cedbf8c-00002-of-00002)

### Purpose
This chunk is a Polish gettext catalog segment for procps manpages, mostly covering:
- `top(1)` detailed field definitions, interactive command reference, alternate display behavior, filtering/searching, config files, env vars, and “stupid tricks”.
- `procps(3)`, `procps_misc(3)`, `procps_pids(3)` API docs for `libproc2`.
It maps English `msgid` strings to Polish `msgstr` translations for localized manpage generation.

### Important symbols/configuration
- Troff/man macros and escapes are preserved inside translatable strings: `\*(...)`, `E<lt>...E<gt>`, `B<...>`, `I<...>`, `%d`, `\et`, `\e0`.
- `top(1)` runtime/config surfaces documented in text:
  - Personal rcfile location (XDG-aware), system defaults `/etc/topdefaultrc`, secure restrictions `/etc/toprc`.
  - Env var: `LIBPROC_HIDE_KERNEL`.
  - Interactive toggles/commands (`H`, `I`, `f`, `O/o`, `V/v`, `^E`, etc.).
- `libproc2` API symbols shown in signatures:
  - Generic: `procps_new/ref/unref/get/select/reap/sort`.
  - Misc: `procps_cpu_count`, `procps_hertz_get`, `procps_pid_length`, `procps_linux_version`, namespace helpers.
  - PIDs: `procps_pids_new/get/reap/select/sort/reset`, `fatal_proc_unmounted`.
- Obsolete historical translations are present as `#~` entries.

### Dependencies
- GNU gettext PO workflow (msgid/msgstr semantics).
- Upstream manpage sources referenced by comments (`#: ../man/top.1:...`, etc.).
- Correct preservation of roff formatting and placeholder tokens used by procps man rendering.
- `libproc2` API naming/headers (`<libproc2/...>`), as documented text.

### Integration role
This file feeds localized (Polish) manpage output for procps/base-system docs. It is documentation-only but tightly coupled to upstream man source text and markup; translation quality directly affects usability/readability of installed `man` pages.

### Risks
- Many `msgstr` are empty in this chunk, so large portions likely fall back to English.
- High risk of formatting breakage if translators alter escapes/placeholders (`%d`, `\et`, roff macros, angle-tag syntax).
- Command/key docs are dense; small mistranslations can invert behavior (e.g., include vs exclude filters, sort mode semantics).
- API docs can become stale if upstream signatures or semantics change.
- Mixed translated/untranslated state plus many `#~` obsolete entries increases maintenance burden.

### Study notes
- Treat this as a formatting-sensitive translation asset, not plain prose.
- Validate translations with checks focused on:
  - Placeholder parity (`%d`, escapes).
  - Macro integrity (`B<>`, `I<>`, `E<>`, `\*()`).
  - Consistency of key-command terminology across `top(1)` sections.
- Prioritize untranslated high-impact operator guidance (`filtering`, `sorting`, `secure mode`, rcfile rules) since user errors there are costly.
