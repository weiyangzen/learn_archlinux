# Research: sources/graphics/mesa/src/gallium/targets/va/vaon12.def.in

Source group: `group-021346-ac4c3aa45f31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/targets/va/meson.build`

- **Purpose**: Defines how Gallium’s VA-API target shared driver is built/installed, with separate Windows (`vaon12_drv_video.dll`) and non-Windows (`gallium_drv_video.<suffix>`) paths.
- **Important symbols/config**:
  - `va_link_args`, `va_link_depends`: linker flags/dependencies, conditionally populated by `with_ld_version_script` and `with_ld_dynamic_list`.
  - `va_sym = configure_file(... va.sym.in ...)`: generates linker version script input.
  - `link_with_libva_gallium`: core static libs linked into target; extended by platform/GLX options.
  - `devenv.set('LIBVA_DRIVERS_PATH', ...)`: sets runtime driver lookup path for dev environment.
  - Non-Windows loop over `[with_gallium_*, driver_name]` builds per-driver `.so` names and install-time megadriver mapping.
- **Dependencies**:
  - Core Gallium/VA static libs (`libva_st`, `libgallium*`, winsys libs, loaders).
  - Platform/driver deps (`driver_d3d12`, `driver_r600`, `driver_radeonsi`, `driver_nouveau`, `driver_virgl`, `dep_libdrm`, `idep_mesautil`).
  - Tools/scripts: `prog_ln`, `install_megadrivers`, `gen_vs_module_defs_normal_command`.
- **Integration role**: This is the build-system entrypoint that turns common Gallium VA code into loadable VA drivers and wires symbol-export policy, platform naming, and install layout.
- **Risks**:
  - Export control is split across version script/dynamic list/DEF behavior; config drift can break loader discovery.
  - Driver-name mapping (`virtio_gpu`, `d3d12`, etc.) must stay aligned with runtime expectations.
  - Windows stdcall decoration (`@4`) in generated DEF must match actual ABI.
- **Study notes**:
  - Trace `sym_config` population and `with_ld_*` option definitions upstream.
  - Inspect `install_megadrivers` behavior to confirm link/copy semantics.
  - Check where `with_gallium_*` and `with_gallium_d3d12_video` are set to understand final artifact set.

## `sources/graphics/mesa/src/gallium/targets/va/va.sym.in`

- **Purpose**: Template for GNU ld version script controlling exported symbols of the VA shared library.
- **Important symbols/config**:
  - Exports `__vaDriverInit_*_*` globally (VA entrypoint pattern).
  - Placeholder lines (`@radeon_drm_winsys_create@`, `@amdgpu_winsys_create@`, `@ac_init_shared_llvm_once@`) are filled by Meson config, likely conditional exports.
  - `local: *;` hides all other symbols.
- **Dependencies**: Consumed by Meson `configure_file` and linker `--version-script`.
- **Integration role**: Enforces minimal symbol surface while allowing required init/winsys/LLVM-related symbols.
- **Risks**:
  - Missing placeholder substitution can produce malformed/empty lines or incorrect export set.
  - Overly restrictive exports can cause runtime unresolved symbol issues.
- **Study notes**:
  - Verify actual generated `va.sym` in build dir for each driver config.
  - Cross-check exported symbols with VA loader requirements and LLVM workaround rationale.

## `sources/graphics/mesa/src/gallium/targets/va/va_target.c`

- **Purpose**: Minimal translation unit that includes target helper headers for DRM and software paths.
- **Important symbols/config**: No direct symbols shown; behavior is likely induced by included helper headers/macros.
- **Dependencies**:
  - `target-helpers/drm_helper.h`
  - `target-helpers/sw_helper.h`
- **Integration role**: Build anchor source for the VA target shared library (`shared_library(..., 'va_target.c', ...)`).
- **Risks**:
  - If helper headers change generated declarations/definitions, this file can silently alter exported/init behavior.
- **Study notes**:
  - Inspect those helper headers to understand where `__vaDriverInit_*_*` and related glue are materialized.

## `sources/graphics/mesa/src/gallium/targets/va/vaon12.def.in`

- **Purpose**: Template for Windows module-definition export list.
- **Important symbols/config**:
  - Single placeholder `@__vaDriverInit_X_Y@`, replaced in Meson with versioned/decorated init symbol (`__vaDriverInit_<major>_<minor>@4`).
- **Dependencies**: Used by `configure_file` then transformed into final `.def` via `custom_target`.
- **Integration role**: Ensures Windows DLL exports the exact VA init symbol name expected by loader/ABI.
- **Risks**:
  - Wrong version or stdcall suffix breaks dynamic loading.
- **Study notes**:
  - Confirm resulting `vaon12.def` content matches built symbol table of `vaon12_drv_video.dll`.

