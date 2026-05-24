# Research: sources/base-system/zstd/build/meson/contrib/gen_html/meson.build

Source group: `group-009545-3870700ae4cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/build/meson/contrib/gen_html/meson.build`

### Purpose
Defines Meson build logic for Zstandard’s `contrib/gen_html` utility and wires it into a custom build step that generates `zstd_manual.html` from `lib/zstd.h` plus version metadata.

### Important Symbols / Configuration
- `zstd_rootdir = '../../../..'`  
  Relative anchor used to resolve source paths from this Meson subdir.
- `gen_html_includes`  
  Include search paths for compiling `gen_html.cpp`:
  - `programs`
  - `lib`
  - `lib/common`
  - `contrib/gen_html`
- `gen_html = executable('gen_html', ..., native: true, install: false)`  
  Builds a host-native helper executable (not installed).
- `zstd_manual_html = custom_target('zstd_manual.html', ...)`  
  Build target producing `zstd_manual.html` via command:
  1. `gen_html` executable
  2. `zstd_version` (provided elsewhere in Meson config)
  3. path to `lib/zstd.h`
  4. `@OUTPUT@`

### Dependencies
- Source dependency: `contrib/gen_html/gen_html.cpp`
- Header input for manual generation: `lib/zstd.h`
- Build-system dependency: `zstd_version` Meson variable from parent scope
- Meson functions/types: `include_directories`, `executable`, `custom_target`, `join_paths`

### Integration Role
This sub-build connects documentation generation to the Meson pipeline, ensuring HTML manual output is derived from current API headers and version info during build (without installing helper/tool or output by default).

### Risks / Fragility
- Heavy reliance on relative path depth (`../../../..`): directory layout changes can break resolution.
- `zstd_version` is external to this file; missing/renamed variable will fail target command setup.
- `native: true` is correct for build-time tools, but cross-build environments must ensure host toolchain availability.
- No explicit install step for generated HTML; downstream packaging must handle artifact pickup separately.

### Study Notes
- Trace where `zstd_version` is defined in parent Meson files to understand full command contract.
- Inspect `gen_html.cpp` to see how it parses `zstd.h` and formats manual sections.
- Check top-level docs/packaging Meson logic for whether `zstd_manual.html` is built by default or only when explicitly requested.

