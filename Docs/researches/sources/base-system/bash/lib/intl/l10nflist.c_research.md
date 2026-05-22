# Research: sources/base-system/bash/lib/intl/l10nflist.c
- Purpose: Builds and caches locale-dependent catalog filename candidates and inheritance chains.
- Important symbols/config: `_nl_make_l10nflist`, `_nl_normalize_codeset`, `pop()` bit-count helper, successor graph in `struct loaded_l10nfile`.
- Dependencies: `loadinfo.h`, `filename.h` (outside libc), optional `argz` in libc builds.
- Integration role: Core filename expansion engine used by `finddomain` to represent fallback search order.
- Risks: Recursive list expansion and dynamic allocation can be costly; malformed inputs or extreme directory lists can stress memory.
- Study notes: Drops locale specificity in order modifier -> territory -> codeset -> normalized-codeset when generating fallbacks.
