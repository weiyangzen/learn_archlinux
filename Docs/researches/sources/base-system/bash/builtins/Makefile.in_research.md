# Research: sources/base-system/bash/builtins/Makefile.in

Purpose: Autoconf-generated make template for building Bash builtin objects, `mkbuiltins`, help artifacts, and `libbuiltins.a`.

Important symbols/config:
- Core build variables: `CC`, `CC_FOR_BUILD`, `AR`, `RANLIB`, `CPPFLAGS`, `CFLAGS`, `LDFLAGS`, `BUILD_DIR`.
- Generation pipeline: `MKBUILTINS`, `DEFSRC`, `.def.o` and `.def.c` suffix rules, `builtext.h`, `builtins.c`.
- Link sets: `STATIC_SOURCE`, `OFILES`, `CREATED_FILES`, `CREATED_OBJECTS`.
- Optional/help targets: `HELPFILES_TARGET`, `helpdoc`, `install-help`, `builtins.texi`.

Dependencies:
- Heavy include-level dependencies on `../config.h`, top-level headers, readline/history/intl trees.
- Uses helper scripts/programs (`psize.sh`, `mkbuiltins`, `gen-helpfiles`) and generated headers.

Integration role:
- Primary orchestrator for converting `.def` specs into C objects and bundling all builtin implementations into `libbuiltins.a`.
- Controls install-time helpfile generation and gettext extraction target (`po`).

Risks:
- Build host vs target caveat for `psize.aux` (explicitly noted in file).
- Stale generated artifacts (`builtins.c`, `builtext.h`) can cause confusing diffs/build skew.
- Conditional dependency complexity (readline/intl/config defines) can break nonstandard toolchains.

Study notes:
- The `.def` workflow is central: most builtin behavior enters compilation through `mkbuiltins` transforms.
- `command`/execution behavior comments in sources align with this makefile’s generation and static archive flow.
