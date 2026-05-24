# Research: sources/graphics/mesa/src/gbm/gbm-symbols.txt

Source group: `group-021381-0c5fec98ba05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gbm/gbm-symbols.txt`

**Purpose**
- Canonical exported-symbol allowlist for the GBM shared library ABI check.
- Acts as a contract for which public GBM entry points must remain visible/stable.

**Important symbols / configuration**
- Buffer object lifecycle + metadata: `gbm_bo_create*`, `gbm_bo_destroy`, `gbm_bo_get_*`, `gbm_bo_import`, `gbm_bo_map/unmap`, `gbm_bo_write`.
- Device API: `gbm_create_device`, `gbm_device_destroy`, `gbm_device_get_*`, `gbm_device_is_format_supported`.
- Surface API: `gbm_surface_create*`, `gbm_surface_destroy`, `gbm_surface_lock_front_buffer`, `gbm_surface_release_buffer`, `gbm_surface_has_free_buffers`.
- Utility: `gbm_format_get_name`.
- Presence of `*_with_modifiers` and `*_with_modifiers2` indicates explicit multi-plane/modifier-aware public ABI surface.

**Dependencies**
- Consumed by build/test logic (see Meson `gbm-symbols-check` test) rather than compiled code directly.

**Integration role**
- Guards ABI during CI/build: catches missing/extra symbol exports from `libgbm`.
- Complements hidden default symbol visibility by explicitly pinning intended public API.

**Risks**
- Any API addition/removal requires synchronized updates to this file and implementation/export behavior.
- Drift between this list and actual headers (`gbm.h`) can create false ABI confidence or failing symbol checks.

**Study notes**
- Use this file as the “public API index” before diving into implementation files.
- When investigating regressions, compare this list against `nm -D` output of built `libgbm`.

---

### FILE: `sources/graphics/mesa/src/gbm/meson.build`

**Purpose**
- Build/install/package definition for Mesa’s GBM library (`libgbm`) and GBM-specific tests/ABI checks.

**Important symbols / configuration**
- Source set: `main/backend.c`, `main/gbm.c` (+ headers for includes/exported API).
- Compile define: `-DDEFAULT_BACKENDS_PATH="..."` via `args_gbm` injects runtime backend search path.
- Library naming rule:
  - Default: `gbm`
  - Android SDK >= 30: `gbm_mesa` (name conflict/compat handling).
- Shared library options:
  - `gnu_symbol_visibility : 'hidden'` (default hidden; public symbols must be explicitly exported).
  - Version: `1.0.0`
  - Links to `libloader`; depends on `libdrm` and `idep_xmlconfig`.
- Headers installed: `main/gbm.h`, `main/gbm_backend_abi.h`.
- `pkg.generate(...)` exports pkg-config metadata including `gbmbackendspath`.
- Optional tests:
  - `gbm-abi-check` executable.
  - `gbm-symbols-check` against `gbm-symbols.txt` when `with_symbols_check`.

**Dependencies**
- Internal Mesa deps: `inc_loader`, `inc_gallium`, `inc_util`, `libloader`, `idep_xmlconfig`.
- External/system: `libdrm`.
- Build options gate behavior: `with_platform_android`, `platform-sdk-version`, `with_tests`, `with_symbols_check`.

**Integration role**
- Central integration point that turns GBM source into a consumable shared lib + pkg-config dep (`dep_gbm`).
- Enforces ABI hygiene through symbol checks tied to the exported-symbol manifest.

**Risks**
- Misconfigured `gbm_backends_path` can break backend discovery at runtime.
- Hidden visibility + missing export annotations can accidentally drop required API symbols.
- Android-specific renaming may surprise downstream consumers if pkg-config/link assumptions are hardcoded.
- ABI check toggles (`with_symbols_check`) disabled in some builds can let regressions pass locally.

**Study notes**
- For packaging/debug, inspect generated `gbm.pc` and `gbmbackendspath` value first.
- For ABI issues, correlate Meson symbol-check test, export attributes in code, and `gbm-symbols.txt`.


