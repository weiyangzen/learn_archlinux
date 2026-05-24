## `sources/base-system/procps/po-man/sv.po` (chunk `00003/00003`)  

### Purpose
This chunk is the tail of the Swedish gettext catalog for procps manpages (`po-man`).  
It localizes:
- `top(1)` (sections on filtering examples, config files, inspect entries, env vars, “stupid tricks”, bugs/see also)
- `procps(3)` generic libproc2 API
- `procps_misc(3)` misc `/proc` API
- `procps_pids(3)` process enumeration API

### Important symbols/configuration in this chunk
- PO structure: `msgid` (source English), `msgstr` (Swedish), refs like `#: ../man/top.1:...`, and `#, no-wrap`.
- `top(1)` config/env semantics translated here:
  - personal rc path logic (`$XDG_CONFIG_HOME`, `$HOME/.config`, legacy dotfile naming)
  - system files `/etc/topdefaultrc`, `/etc/toprc`
  - secure-mode restrictions (`k`, `r`, `d/s`)
  - env var `LIBPROC_HIDE_KERNEL`
  - inspect-entry schema (`file|pipe`, tab-separated 3 fields, `%d` PID formatting)
- libproc2 API identifiers documented in translated manpages:
  - generic: `procps_new/ref/unref/get/select/reap/sort`
  - misc: `procps_cpu_count`, `procps_hertz_get`, `procps_uptime*`, namespace helpers, mask-name resolvers
  - pids: `procps_pids_new/get/reap/select/sort/reset`, `fatal_proc_unmounted`
  - debug hook: `-DXTRA_PROCPS_DEBUG`, `libproc2/xtra-procps-debug.h`

### Dependencies and integration role
- Depends on gettext PO processing and procps manpage build pipeline (`po4a`/gettext-style extraction flow).
- Tightly coupled to roff/man macro text (`\[oq]`, `\*(We`, `E<gt>`, etc.); translator must preserve escape/macro tokens.
- Integration role: this file is the Swedish localization source that feeds installed/manpackaged Swedish docs for procps/libproc2.

### Risks observed in this chunk
- Token/escape fragility: any altered roff/gettext placeholders (`%d`, `\et`, `E<gt>`, macro markers) can corrupt rendered manpages.
- Apparent translation-quality/typo issues (spelling/grammar inconsistencies) and at least one suspicious malformed escape (`\\{oq]`), plus some garbled text fragments; these can degrade readability or formatting.
- Because this is the final chunk, regressions here impact high-value reference docs (API usage, caveats, debug guidance), increasing user misconfiguration risk.

### Study notes
- Treat this file as documentation-localization data, not executable code.
- For review, focus on:
  1. placeholder fidelity (`%d`, tabs, redirection tokens),
  2. roff escape integrity,
  3. path/env var exactness,
  4. consistency of API symbol names vs upstream English `msgid`.
- Especially verify entries with command examples and rcfile syntax, since minor character mistakes can change meaning.
