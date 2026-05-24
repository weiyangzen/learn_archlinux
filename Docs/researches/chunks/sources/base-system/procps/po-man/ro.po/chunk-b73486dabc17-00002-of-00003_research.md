## Chunk Notes: `sources/base-system/procps/po-man/ro.po` (chunk-b73486dabc17-00002-of-00003)

### Purpose
This chunk is Romanian gettext content for procps manpages, mainly:
- `ps(1)` field descriptions, env vars, and personality modes.
- Start of `top(1)` manpage (macros, overview, memory model, options, interactive commands).

It localizes documentation text while preserving roff/man markup.

### Important Symbols / Configuration
- gettext structure: `msgid` (English source) -> `msgstr` (Romanian), with source anchors like `#: ../man/ps.1:...`, `#: ../man/top.1:...`.
- roff/man markup must be preserved: `B<>`, `I<>`, `\*(WE`, `\[oq]`, escape sequences, tables (`#. type: tbl table`), section markers (`#. type: SH`, `SS`, `TP`).
- Key `ps` config/env variables translated here:
  - `PS_PERSONALITY`, `CMD_ENV`, `I_WANT_A_BROKEN_PS`, `LC_TIME`, `LIBPROC_HIDE_KERNEL`, `PS_FORMAT`, `POSIXLY_CORRECT`, `POSIX2`, `UNIX95`, `_XPG`.
- `ps` field/alias vocabulary covered heavily: container/systemd fields (`lxc`, `machine`, `slice`, `unit`), memory/fault metrics (`RSS`, `PSS`, `USS`, `MAJFLT`, `MINFLT`), namespaces (`pidns`, `netns`, etc.), I/O fields (`rbytes`, `wbytes`, `wops`), signal masks.
- `top` macro dictionary (`ds` definitions) appears at start, then CLI + interactive control docs (`-b`, `-d`, `-H`, `-o`, `-p`, `-u/-U`, `-w`, `-1`, etc.).

### Dependencies
- Depends on upstream man sources `../man/ps.1` and `../man/top.1` for msgid stability.
- Depends on gettext/NLS toolchain for compilation/install of translated man text.
- Depends on roff parser behavior; malformed escapes/macros can break rendered manuals.
- Runtime behavior references Linux `/proc` semantics and kernel features (NUMA, cgroups, namespaces, smaps, scheduler policies), though this file only documents them.

### Integration Role
- Acts as localization layer for procps docs; no runtime logic change, but directly affects user-facing CLI documentation quality.
- This chunk is a transition segment: end of `ps(1)` translation and early/mid `top(1)` translation in the same `.po`.

### Risks
- Markup integrity risk: small token changes in `B<>/I<>`, escapes, or `\*(...)` macros can corrupt formatting.
- Semantic drift risk in technical terms (OOM, scheduling classes, cgroups/namespaces, memory accounting) if translation is too literal or inconsistent.
- Option-name fidelity risk: flags/aliases must remain exact (`-u` vs `-U`, `%CPU`, `TGID`, etc.).
- Chunk is partial: begins/ends mid-entry, so cross-entry consistency and plural/header metadata cannot be fully validated here.

### Study Notes
- Prioritize validation of markup-preserving translations over stylistic polish.
- Spot-check high-impact sections: `ENVIRONMENT VARIABLES`, `PERSONALITY`, `top` memory model, and interactive command tables.
- Run consistency checks for recurring terms (`task/process/thread`, `swap`, `resident`, `namespace`) across adjacent chunks before concluding translation quality.
