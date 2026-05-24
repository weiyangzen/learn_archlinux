# Research: sources/graphics/mesa/src/meson.build

Source group: `group-020673-0b67b7edcd4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/.clang-format`

- **Purpose:** Repository-local `clang-format` policy for Mesa `src/`, mainly used as a shared base config while defaulting formatting to disabled.
- **Important configuration/symbols:**
  - `DisableFormat: true` at the end is the controlling switch; child configs can override with `DisableFormat: false`.
  - Style choices: `IndentWidth: 3`, `ContinuationIndentWidth: 3`, `UseTab: Never`, `PointerAlignment: Right`, `ColumnLimit: 0` (no hard wrap), custom brace behavior via `BreakBeforeBraces: Custom` + `BraceWrapping`.
  - Include ordering via `IncludeBlocks: Preserve` and three `IncludeCategories` regex priorities.
  - Large `ForEachMacros` allowlist ensures many project-specific iteration macros are parsed as loop constructs by `clang-format` (spanning util/nir/wayland/vulkan/asahi/freedreno/intel/etc.).
- **Dependencies:** Depends on `clang-format` behavior and explicit macro names staying in sync with Mesa macro definitions; comments reference LLVM issue `84359` (no macro list extension mechanism beyond explicit enumeration).
- **Integration role:** Acts as the canonical style baseline inherited by subdirectories/drivers; supports selective opt-in formatting without losing Mesa-specific loop/macro semantics.
- **Risks:**
  - New foreach-like macros not added here may be misformatted.
  - `ColumnLimit: 0` can permit very long lines if teams rely on formatter for wrapping discipline.
  - Since formatting is disabled by default, style consistency depends on per-subtree override hygiene.
- **Study notes:** Track which subtrees re-enable formatting; audit whether newly added macro families are reflected in `ForEachMacros` to avoid formatter regressions.

## FILE: `sources/graphics/mesa/src/meson.build`

- **Purpose:** Top-level Meson orchestration for `src/`, defining include roots, generated headers, and conditional inclusion of Mesa subsystems/drivers/frontends/tools.
- **Important symbols/configuration:**
  - Include dir variables: `inc_mesa`, `inc_src`, `inc_gallium`, `inc_amd_common`, `inc_tool`, `inc_virtio`, etc., used downstream across many subdirs.
  - LLVM-sensitive include: `inc_amd_common_llvm` only when `dep_llvm.found()`.
  - Generated file target: `sha1_h = custom_target('git_sha1.h', ...)` with `build_always_stale: true` to refresh commit SHA even without source edits.
  - Platform/toolchain gates: `cc.get_argument_syntax() == 'msvc'` controls `getopt` subdir use.
  - Feature gates (`with_*`) drive subdir graph: compiler, gallium, vulkan, amd/intel/freedreno/asahi/etc., egl/glx/gbm loaders/targets, optional tools.
  - Packaging: `pkg.generate(...)` for `gl` when GLX enabled and GLVND disabled.
- **Dependencies:** Meson option variables and dependency objects defined earlier in the build (e.g., `dep_llvm`, `with_gallium*`, `with_any_vk`, `with_glx`, `libgl`, `gl_priv_libs`, `pkg`, Python generator inputs).
- **Integration role:** Central dispatcher that assembles the build DAG for virtually all graphics stacks in Mesa; controls which codepaths and artifacts exist for a given configuration.
- **Risks:**
  - Conditional complexity can create invalid/untested option combinations.
  - Ordering assumptions matter (explicit comment notes `pkg.generate` must happen after subdirs that define `libgl`).
  - Feature flags crossing APIs/drivers (Gallium/Vulkan/GLX/EGL/GBM) increase regression surface when options change.
- **Study notes:** Useful next pass is mapping each `with_*` guard to its Meson option declaration and default, then tracing which final libs/targets appear per common build profiles (desktop GL, Vulkan-only, CI minimal).

