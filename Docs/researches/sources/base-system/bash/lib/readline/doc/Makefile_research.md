# Research: sources/base-system/bash/lib/readline/doc/Makefile

- Purpose: Build script for Readline/History documentation artifacts (Info, DVI, PS, PDF, HTML, and text from manpages).
- Important symbols/config:
  - Toolchain variables: `MAKEINFO`, `TEXI2DVI`, `TEXI2HTML`, `TEXI2PDF`, `DVIPS`, `GROFF`, `NROFF`.
  - Source groups: `RLSRC` (`rlman.texi`, `rluser.texi`, `rltech.texi`, `version.texi`, `rluserman.texi`) and `HISTSRC` (`history.texi`, `hsuser.texi`, `hstech.texi`, `version.texi`).
  - Targets: `all`, `nodvi`, `info`, `html`, `text`, `pdf`, `ps`, `dvi`, with cleanup targets (`clean`, `distclean`).
- Dependencies: Texinfo suite (`makeinfo`, TeX, `texi2dvi`), groff/nroff, dvips, and optional PDF tools (`dvipdfm`, `gs`).
- Integration role: Central build entry for docs in `lib/readline/doc`; generated files (`*.aux`, `*.cp`, `*.fn`, `*.vr`, logs, and final docs) are downstream of these rules.
- Risks:
  - Uses legacy tooling assumptions (`dvipdfm`, shell wrappers), which may fail in minimal modern environments.
  - Duplicate `pdf:` target declarations can confuse maintainers (works in GNU make, but readability suffers).
  - Hardcoded install/no-install behavior means packaging systems must override if they need doc install steps.
- Study notes: `install` intentionally prints “should not be installed”; this confirms docs are treated as build-side artifacts, not install payload by default.
