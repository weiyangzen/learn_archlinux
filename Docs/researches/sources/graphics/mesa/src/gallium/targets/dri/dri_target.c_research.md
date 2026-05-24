# Research: sources/graphics/mesa/src/gallium/targets/dri/dri_target.c

Source group: `group-021222-0e77627d748a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/gallium/targets/dri/dri.sym.in](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/dri/dri.sym.in)
- Purpose: GNU ld version-script template controlling exported symbols for the Gallium DRI megadriver shared library; defaults everything to `local` except an explicit allowlist.
- Important symbols/configuration:
  - Exports core shared-glapi entrypoints (`_mesa_glapi_*`) needed for dispatch/context plumbing.
  - Exports many DRI frontend/loader ABI symbols via exact names and globs (`driCreate*`, `dri2_*`, `dri3*`, `loader_dri3*`, `__driDriverGetExtensions*`, fence/image/swap/query helpers).
  - Includes Meson-substituted placeholders like `@nouveau_drm_screen_create@`, `@amdgpu_winsys_create@`, `@va_driver_init@` for conditional symbol exposure.
  - `local: *;` hides everything else.
- Dependencies: consumed by linker flags (`--version-script`) when enabled; relies on build-time substitution from `sym_config`.
- Integration role: defines the public ABI boundary of `libgallium_dri`, ensuring loaders/drivers can resolve only intended interfaces.
- Risks:
  - Over-broad globs can unintentionally expose ABI.
  - Missing/renamed symbol breaks runtime loader compatibility.
  - Placeholder misconfiguration can create unresolved exports or missing expected entrypoints.
- Study notes: compare this file with actual generated `dri.sym` and `nm -D` output of built library to validate ABI surface.

### [sources/graphics/mesa/src/gallium/targets/dri/dri_target.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/dri/dri_target.c)
- Purpose: thin target TU used to assemble the DRI megadriver by pulling helper implementations through includes.
- Important symbols/configuration:
  - Includes `target-helpers/drm_helper.h` and `target-helpers/sw_helper.h`, suggesting this TU binds both DRM and software paths into one shared object.
  - Includes `util/detect_os.h` for OS-conditional behavior in helper code.
- Dependencies: compile-time dependency on Gallium helper headers and their macro/config environment.
- Integration role: likely the single compilation anchor used by Meson `shared_library()` for this target.
- Risks:
  - Behavior is indirect and macro-heavy; small config/header changes can alter emitted symbols/functionality.
  - Hard to reason about from this file alone because logic lives in included helper headers.
- Study notes: inspect helper headers and preprocessed output (`-E`) to understand actual compiled code paths.

### [sources/graphics/mesa/src/gallium/targets/dri/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/dri/meson.build)
- Purpose: build recipe for `libgallium_dri` megadriver, symbol export policy wiring, and optional VA-API driver symlink/install flow.
- Important symbols/configuration:
  - Link args add `--default-symver`; conditionally apply `--version-script dri.sym` and/or `--dynamic-list ../dri.dyn`.
  - Library naming toggles between `gallium_dri` and versioned `gallium-<project_version>` based on `unversion-libgallium`/Android.
  - `gnu_symbol_visibility: 'hidden'` plus explicit export controls.
  - Massive `dependencies` list hardwires many Gallium drivers into one shared library.
  - `link_whole : [libdri, ...]` forces full object inclusion for DRI frontend bits.
  - `with_gallium_va` branch creates `*_drv_video.so` symlinks to megadriver and install script wiring.
- Dependencies: Meson options (`with_*`, `with_ld_*`), libdrm/LLVM/thread/xmlconfig, Gallium frontend/winsys/static driver libs, installer helper scripts.
- Integration role: central orchestrator that turns many static driver/front-end components into one runtime DRI/VA artifact with controlled ABI.
- Risks:
  - Option matrix complexity can cause subtle ABI/link differences across builds.
  - Combining `hidden` visibility, version script, and dynamic list can be fragile if symbols drift.
  - Large driver aggregation increases binary size and potential for accidental cross-driver coupling.
- Study notes: trace key option combinations (`with_ld_version_script`, `with_ld_dynamic_list`, `with_gallium_va`, platform flags) and compare produced SONAME/exports/install artifacts per configuration.

