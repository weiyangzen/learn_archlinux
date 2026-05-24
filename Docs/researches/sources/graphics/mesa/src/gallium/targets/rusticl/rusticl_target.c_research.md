# Research: sources/graphics/mesa/src/gallium/targets/rusticl/rusticl_target.c

Source group: `group-021229-b0db4ca19d47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/targets/rusticl/meson.build`
- **Purpose**: Defines the Gallium Rusticl OpenCL target build artifact (`libRusticlOpenCL.so.1.0.0`), its link composition, symbol/export policy wiring, and ICD vendor file installation.
- **Important symbols/config**:
  - `opencl_version = '1'` drives both shared library version and ICD filename suffix.
  - `with_ld_version_script` gates `-Wl,--version-script .../rusticl.sym`.
  - `librusticl = shared_library('RusticlOpenCL', ...)` builds/installs the runtime library.
  - `configure_file(... rusticl.icd.in -> rusticl.icd ...)` installs ICD entry to `${sysconfdir}/OpenCL/vendors`.
  - `devenv.prepend('OCL_ICD_VENDORS', meson.current_build_dir() / '')` enables dev-time ICD discovery from build dir.
- **Dependencies**:
  - Links/whole-links Gallium/OpenCL stack pieces (`libpipe_loader_static`, sw/drm winsys libs, `libgalliumvl_stub`, etc.).
  - Hard dependency set on many Gallium drivers (`asahi`, `freedreno`, `iris`, `nouveau`, `r600`, `panfrost`, `radeonsi`, `swrast`, `v3d`, `zink`) plus `nir`, `vtn`, `mesautil`.
- **Integration role**: This is the target-level assembly point that turns lower-level Rusticl/Gallium pieces into the OpenCL ICD-consumable shared object and vendor descriptor.
- **Risks/notes**:
  - Version coupling: ICD template hardcodes `.so.@OPENCL_VERSION@`; mismatched versioning logic would break loader resolution.
  - Symbol-version script path is optional; without it, export surface may differ by toolchain/linker defaults.
  - Name reuse (`librusticl` in `link_whole` and assignment target) is easy to misread; check outer scope when modifying.

### FILE: `sources/graphics/mesa/src/gallium/targets/rusticl/rusticl.icd.in`
- **Purpose**: Template for OpenCL ICD loader vendor file content.
- **Important symbols/config**:
  - Single line: `libRusticlOpenCL.so.@OPENCL_VERSION@`.
  - `@OPENCL_VERSION@` is filled from Meson `configuration_data()`.
- **Dependencies**: Consumed by Meson `configure_file`; consumed at runtime by the OpenCL ICD loader.
- **Integration role**: Bridges build-time produced library name/version to runtime ICD discovery.
- **Risks/notes**:
  - Filename/version must stay aligned with actual SONAME/version emitted by Meson.
  - Any change in library naming convention requires updating this template and install logic together.

### FILE: `sources/graphics/mesa/src/gallium/targets/rusticl/rusticl.sym`
- **Purpose**: Linker version script controlling exported symbols for Rusticl shared library.
- **Important symbols/config**:
  - Explicit global exports: `clGetPlatformInfo`, `clGetExtensionFunctionAddress`, `clIcdGetPlatformIDsKHR`.
  - `local: *;` hides all other symbols.
- **Dependencies**: Activated only when `with_ld_version_script` is enabled in Meson.
- **Integration role**: Enforces minimal/public ABI surface expected by OpenCL ICD interaction and reduces accidental symbol leakage.
- **Risks/notes**:
  - Missing required OpenCL entrypoints here would cause runtime loader/client failures.
  - Toolchain/linker behavior differs if version-script support is disabled or unavailable.

### FILE: `sources/graphics/mesa/src/gallium/targets/rusticl/rusticl_target.c`
- **Purpose**: Minimal C translation unit for target glue; pulls in helper implementations via headers.
- **Important symbols/config**:
  - Includes only:
    - `target-helpers/drm_helper.h`
    - `target-helpers/sw_helper.h`
- **Dependencies**: Relies on Gallium target-helper infrastructure; likely causes helper-provided registration/entrypoint code to be compiled into this target.
- **Integration role**: Acts as a thin target shim so Rusticl target binary gets DRM/software helper wiring.
- **Risks/notes**:
  - File is intentionally tiny; most behavior is indirect via helper headers/macros, so debugging requires following helper definitions.
  - Header-side implementation patterns can obscure symbol provenance and compile/link ownership during refactors.

