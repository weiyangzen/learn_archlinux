# Research: sources/graphics/mesa/src/egl/egl-entrypoint-check.py

Source group: `group-020888-76c12f045317`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/egl/.clang-format`
- **Purpose:** Local formatting override for EGL subtree, inheriting parent style but forcing specific line-break behavior.
- **Important configuration:**
  - `BasedOnStyle: InheritParentConfig`
  - `ColumnLimit: 80`
  - `AlwaysBreakAfterReturnType: All`
  - `DisableFormat: false` (formatting is active)
- **Dependencies / integration role:** Consumed by `clang-format` tooling during development/CI; shapes consistency of edited EGL source files.
- **Risks:** `AlwaysBreakAfterReturnType: All` can cause high churn when signatures change and may diverge from neighboring Mesa style if parent config evolves.
- **Study notes:** Compare with repository root `.clang-format` to understand why EGL enforces stricter return-type wrapping.

### `sources/graphics/mesa/src/egl/egl-entrypoint-check.py`
- **Purpose:** Test helper that validates EGL entrypoint declarations in `main/eglentrypoint.h` for sort order and GLVND list consistency.
- **Important symbols/configuration:**
  - Prefix parsing: `EGL_ENTRYPOINT(` and `EGL_ENTRYPOINT2(`.
  - `GLVND_ENTRYPOINTS` imported from `generate.eglFunctionList`.
  - `GLVND_EXCLUDED_ENTRYPOINTS` explicitly excludes KHR debug entrypoints from GLVND list checks.
  - `check_entrypoint_sorted()` enforces lexical ordering.
  - `check_glvnd_entrypoints()` enforces bidirectional membership checks + exclusion checks.
- **Dependencies / integration role:** Wired from `meson.build` as test `egl-entrypoint-check`; depends on generated/maintained function list and header macros.
- **Risks:**
  - Strict string parsing assumes one-line macro formatting and exact suffix `)`.
  - Uses `exit(1)` directly; no granular diagnostics beyond print messages.
  - Lexicographic sort may not match intended extension grouping conventions.
- **Study notes:** If entrypoint tests fail after adding EGL APIs, update both `eglentrypoint.h` ordering and `generate/eglFunctionList.py` (unless explicitly excluded).

### `sources/graphics/mesa/src/egl/egl-glvnd-symbols.txt`
- **Purpose:** Expected exported-symbol allowlist for GLVND build variant of `libEGL`.
- **Important symbols/configuration:**
  - `__egl_Main`
  - `MesaGLInteropEGLQueryDeviceInfo`
  - `MesaGLInteropEGLExportObject`
  - `MesaGLInteropEGLFlushObjects`
- **Dependencies / integration role:** Used by `symbols_check` test when `with_glvnd` is enabled.
- **Risks:** Any new required GLVND-visible symbol must be added here or CI/test will fail; stale entries can hide ABI drift if test setup changes.
- **Study notes:** Keep this synchronized with `egl-glvnd.sym` and GLVND-facing implementation files.

### `sources/graphics/mesa/src/egl/egl-glvnd.sym`
- **Purpose:** Linker version-script for GLVND EGL library build, controlling exported vs hidden symbols.
- **Important symbols/configuration:**
  - `global`: `__egl_Main`, `MesaGLInteropEGL*` functions listed explicitly.
  - `local: *;` hides everything else.
- **Dependencies / integration role:** Passed via `-Wl,--version-script` in `meson.build` when `with_glvnd && with_ld_version_script`.
- **Risks:** Missing symbol entries break runtime loading/integration; overly broad exports increase ABI surface unintentionally.
- **Study notes:** Cross-check against `egl-glvnd-symbols.txt`; both should represent the same intended public ABI.

### `sources/graphics/mesa/src/egl/egl-symbols.txt`
- **Purpose:** Expected exported-symbol list for non-GLVND EGL library build.
- **Important symbols/configuration:**
  - Core EGL API functions (`eglBindAPI`, `eglCreateContext`, `eglSwapBuffers`, etc.).
  - Mesa GL interop extension exports (`MesaGLInteropEGL*`).
- **Dependencies / integration role:** Selected by `meson.build` for `symbols_check` when `with_glvnd` is disabled.
- **Risks:** List is explicit and maintenance-heavy; forgetting to add/remove symbols when API surface changes causes test failures or unnoticed ABI mismatch if checks are disabled.
- **Study notes:** Compare with `egl.sym` pattern-based export rules (`egl*`, `MesaGLInteropEGL*`) to ensure policy and test expectations align.

### `sources/graphics/mesa/src/egl/egl.sym`
- **Purpose:** Linker version-script for non-GLVND EGL build.
- **Important symbols/configuration:**
  - `global: egl*; MesaGLInteropEGL*;`
  - `local: *;`
- **Dependencies / integration role:** Enabled in `meson.build` via `-Wl,--version-script` when `with_ld_version_script && !with_glvnd`.
- **Risks:** Wildcard export (`egl*`) can unintentionally expose internal symbols if naming overlaps; requires disciplined symbol naming.
- **Study notes:** Validate actual exported set with `egl-symbols.txt` and `symbols_check` to catch wildcard side effects.

### `sources/graphics/mesa/src/egl/meson.build`
- **Purpose:** Full EGL build orchestration for Mesa, including source selection, platform/driver conditionals, GLVND mode, symbol visibility, tests, install metadata.
- **Important symbols/configuration:**
  - Build toggles: `with_dri`, `with_platform_windows`, `with_platform_wayland`, `with_platform_x11`, `with_gbm`, `with_platform_android`, `with_glvnd`, `with_ld_version_script`, `with_symbols_check`.
  - Generated dispatch sources: `g_egldispatchstubs.c/.h` from `generate/gen_egl_dispatch.py` + `egl.xml` inputs.
  - GLVND mode changes:
    - Library naming/version (`EGL_<vendor>`, soversion `0`).
    - Adds `main/eglglvnd.c` and dispatch stubs.
    - Links `dep_glvnd`.
    - Installs vendor JSON in `glvnd/egl_vendor.d`.
  - Non-GLVND mode generates pkg-config metadata (`pkg.generate`).
  - Symbol control:
    - GLVND: `egl-glvnd.sym` and `egl-glvnd-symbols.txt`.
    - Non-GLVND: `egl.sym` and `egl-symbols.txt`.
  - Tests:
    - `egl-symbols-check` (ABI exports)
    - `egl-entrypoint-check` (header/list consistency)
- **Dependencies / integration role:** Central integration node connecting EGL core, platform backends, DRI/Gallium pieces, loader libs, protocol-generated Wayland files, and QA checks.
- **Risks:**
  - High conditional complexity can create configuration-specific breakage.
  - Generated-file dependency drift (`eglFunctionList.py`, XML inputs) can break dispatch/API consistency.
  - ABI control depends on both linker scripts and symbols-check tests; disabling checks reduces safety.
  - Platform matrix breadth (X11/Wayland/DRM/Android/Windows/Haiku) increases maintenance and test coverage burden.
- **Study notes:** For debugging build/runtime issues, first identify active option path (`with_*` flags), then verify chosen symbol script, selected sources, and whether GLVND JSON points to expected library path.

