# Research: sources/desktop/kwin/src/kcms/CMakeLists.txt

Source group: `group-011258-4e849886c396`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/kcms/CMakeLists.txt`

### Purpose
Top-level CMake entry for KWin KCM modules under `src/kcms`. It defines shared compile-definition behavior for this subtree and includes each KCM component directory into the build.

### Important symbols / configuration
- `remove_definitions(...)` removes these macros for this scope/subdirs:
  - `QT_NO_CAST_FROM_ASCII`
  - `QT_STRICT_ITERATORS`
  - `QT_NO_CAST_FROM_BYTEARRAY`
  - `QT_NO_KEYWORDS`
- `if (KWIN_BUILD_TABBOX) ... endif()` gates inclusion of `tabbox` KCM on a build option/feature flag.

### Dependencies and structure
Build-time dependency is mostly directory-structured via:
- Always included: `common`, `animations`, `options`, `decoration`, `rules`, `screenedges`, `scripts`, `desktop`, `effects`, `virtualkeyboard`, `xwayland`
- Conditionally included: `tabbox` (when `KWIN_BUILD_TABBOX` is enabled)

Each subdirectory is expected to provide its own `CMakeLists.txt` and targets.

### Integration role
Acts as an aggregation and policy layer for KWin’s control modules:
- Central place deciding which KCM feature areas are part of the build
- Applies Qt-related compile-definition policy before descending into module-specific build scripts

### Risks / maintenance concerns
- Removing Qt safety/strictness macros at this level can broadly affect all child modules; behavior may differ from other project areas that keep stricter flags.
- Adding/removing subdirectories here directly changes shipped configuration modules.
- `KWIN_BUILD_TABBOX` toggle can create feature drift across builds if downstream packaging assumes tabbox always exists.

### Study notes
- Trace where `KWIN_BUILD_TABBOX` is defined (root/project options) to understand feature matrix.
- Compare compile definitions here with neighboring KWin subtrees to see whether this relaxed Qt macro policy is intentional and consistent.
- Review each listed subdir `CMakeLists.txt` to map concrete targets/plugins installed by this aggregator.

