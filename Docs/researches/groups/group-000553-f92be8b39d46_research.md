# Group Research: group-000553-f92be8b39d46 (Worker slot 38)

## Scope Summary
This group covers pacman `src/common` foundational utilities and build manifest glue:
- INI parser interface and implementation (`ini.h`/`ini.c`).
- Shared utility library for strings, paths, stat behavior, robust line reading, and token splitting (`util-common.h`/`util-common.c`).
- Meson list wiring for inclusion in common library sources (`meson.build`).

Together these files form a low-level support layer reused by higher-level pacman configuration and runtime code.

## Cross-File Integration Notes
- `ini.c` depends on `util-common` (`safe_fgets`, `strtrim`) and callback typing in `ini.h`.
- `meson.build` binds all four code/interface files into `libcommon_sources`, making them available to parent targets.
- Utility APIs expose mixed ownership and mutability contracts; correct call-site discipline is required for memory and safety.

## Risk Highlights
- Parser permissiveness means semantic validation must be enforced by callback consumers.
- `wordsplit` and `llstat` in `util-common.c` are the primary correctness-sensitive helpers due to parsing edge cases and mutable input requirements.
- Build-manifest drift in `meson.build` can cause subtle missing-symbol or missing-file integration failures.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/src/common/ini.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/common/ini.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/common/meson.build_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/common/util-common.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/common/util-common.h_research.md`
