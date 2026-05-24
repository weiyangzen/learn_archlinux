# Research: sources/multimedia/gstreamer/subprojects/packagefiles/libvmaf/0001-Declare-dependency-to-use-it-as-subproject.patch

Source group: `group-025324-3b9c9359de2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/packagefiles/libvmaf/0001-Declare-dependency-to-use-it-as-subproject.patch`

- Purpose: Adds a Meson `declare_dependency()` object (`libvmaf_dep`) in `libvmaf/src/meson.build` so libvmaf can be consumed cleanly as a Meson subproject dependency.
- Important symbols/configuration:
  - `libvmaf_dep = declare_dependency(...)`
  - `link_with: libvmaf`
  - `include_directories: [libvmaf_inc, include_directories('../include/libvmaf')]`
- Dependencies: Relies on existing `libvmaf` build target and include dir variables already defined in libvmaf Meson files.
- Integration role: This is a packaging/interop patch for GStreamer’s vendored `packagefiles` flow, making `dependency('libvmaf', fallback: ...)`-style use practical in parent projects.
- Risks:
  - Path sensitivity (`../include/libvmaf`) may break if upstream layout changes.
  - Patch drift risk as upstream `libvmaf/src/meson.build` evolves.
  - Potential duplicate/competing dependency objects if upstream later defines its own canonical dep.
- Study notes:
  - Confirm where parent Meson expects the dep variable name (`libvmaf_dep`) and whether `meson.override_dependency()` is used elsewhere.
  - Track whether this patch is still needed once upstream includes equivalent logic.

## `sources/multimedia/gstreamer/subprojects/packagefiles/libvmaf/meson.build`

- Purpose: Top-level Meson project definition for libvmaf (version `3.0.0`), compiler feature checks, platform flags, and subdir orchestration.
- Important symbols/configuration:
  - `project('libvmaf', ['c', 'cpp'], ...)` with defaults: `c11`, `c++11`, `warning_level=2`, `buildtype=release`, `default_library=both`.
  - Version split variables: `vmaf_api_version_major/minor/revision`.
  - `libvmaf_src_root`, `cc`, `libvmaf_inc`.
  - Platform defines:
    - Linux/Windows/Cygwin: `-D_GNU_SOURCE`
    - Darwin: `-D_DARWIN_C_SOURCE`
  - Atomic compatibility gate:
    - Native `stdatomic.h`, or MSVC compat include, or GCC builtins probe, else hard error.
  - Build graph entry points: `subdir('libvmaf/include|src|tools|doc|test')`.
- Dependencies:
  - Meson `>=0.56.1`.
  - C/C++ toolchains with atomic support (native or compat path).
  - Downstream dependencies are likely resolved in subdirs (not shown here).
- Integration role: Core build entry for the vendored libvmaf source used by GStreamer’s subproject packaging; controls portability and feature gating before lower-level targets are declared.
- Risks:
  - `default_library=both` may increase artifact/output complexity for consumers expecting only shared/static.
  - Hard fail on atomics can block less common toolchains.
  - Global project args (`add_project_arguments`) can influence feature tests and subcomponents unexpectedly.
- Study notes:
  - Check subdir Meson files for exported targets/dependencies and install semantics.
  - Verify whether parent project overrides options (tests/docs/tools) to avoid unnecessary build surface.

## `sources/multimedia/gstreamer/subprojects/packagefiles/libvmaf/meson_options.txt`

- Purpose: Declares configurable libvmaf build options exposed to Meson users/parents.
- Important symbols/configuration:
  - `enable_tests` (default `true`)
  - `enable_docs` (default `true`)
  - `enable_asm` (default `true`)
  - `enable_avx512` (default `true`, requires `nasm 2.14`)
  - `built_in_models` (default `true`)
  - `enable_float` (default `false`)
  - `enable_cuda` (default `false`)
  - `enable_nvtx` (default `false`)
  - `enable_nvcc` (default `true`, description says “Use clang to compile CUDA code.”)
- Dependencies:
  - Toolchain/hardware-dependent options (NASM/AVX-512, CUDA/NVTX).
  - Option interactions are enforced in subdir logic (not visible in this file).
- Integration role: Provides parent projects (including GStreamer subproject flows) knobs to reduce footprint or enable acceleration/features.
- Risks:
  - Defaults (`tests/docs/asm/avx512` enabled) can overbuild in packaging contexts unless explicitly disabled.
  - CUDA/NVTX toggles may create confusing partial configs if toolchain checks are weak downstream.
  - `enable_nvcc` naming/description can be misread (NVCC vs clang workflow nuance).
- Study notes:
  - Audit option consumption in `libvmaf/src` and `tools/test/doc` Meson files to confirm real effects and guardrails.
  - For reproducible packaging, document a recommended option profile (e.g., disable tests/docs where not needed).

