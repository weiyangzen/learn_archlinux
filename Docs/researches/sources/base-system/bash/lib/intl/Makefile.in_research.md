# Research: sources/base-system/bash/lib/intl/Makefile.in
- Purpose: Build recipe for the bundled GNU gettext/libintl implementation used by Bash.
- Important symbols/config: `DEFS` sets `LOCALEDIR`, `LOCALE_ALIAS_PATH`, `IN_LIBINTL`; `HEADERS`, `SOURCES`, `OBJECTS`; generated files `libintl.h`, `libgnuintl.h`, `plural.c/h`; archive targets `libintl.a` and `libgnuintl.a`.
- Dependencies: Autoconf substitutions (`@...@`), bison/yacc for `plural.y`, sed transforms for header generation, toolchain (`AR`, `RANLIB`, `CC`).
- Integration role: Central wiring for how all intl modules compile and which compatibility headers/exports are produced.
- Risks: Heavy template substitution means misconfigured configure output can silently break ABI or visibility; generated plural parser depends on bison behavior.
- Study notes: Read dependency lines near bottom for true inter-file coupling (`dcigettext`+`loadmsgcat`+`plural-exp`, etc.).
