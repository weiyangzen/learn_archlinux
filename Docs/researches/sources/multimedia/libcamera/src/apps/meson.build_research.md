# Research: sources/multimedia/libcamera/src/apps/meson.build

Source group: `group-025381-028fec4a33f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/apps/meson.build`

**Purpose**
- Top-level Meson entry for libcamera user-space apps.
- Resolves app-level optional dependencies, includes app subdirectories, and emits an `Applications` build summary.

**Important symbols / configuration**
- `opt_cam = get_option('cam')`
- `opt_lc_compliance = get_option('lc-compliance')`
- `libevent` resolution is staged:
  - First: `dependency('libevent_pthreads', required : opt_cam)`
  - Fallback: same dependency with `required : opt_lc_compliance` if first probe not found.
- `libtiff = dependency('libtiff-4', required : get_option('apps-output-dng'))`
- Subdir flow:
  - `common`
  - `lc-compliance`
  - `cam`
  - `qcam`
  - `ipa-verify`
- Summary keys reference build-state variables: `cam_enabled`, `cam_options`, `qcam_enabled`, `lc_compliance_enabled`, plus `libtiff.found()`.

**Dependencies**
- `libevent_pthreads`: conditionally required for `cam` / `lc-compliance` feature options.
- `libtiff-4`: conditionally required for DNG output (`apps-output-dng` option).

**Integration role**
- Acts as the orchestration layer for app components under `src/apps`.
- Bridges Meson feature options to dependency requirements and presents final app capability status via `summary()`.

**Risks / edge cases**
- Dual-probe `libevent` logic is subtle because Meson feature options are not plain booleans; behavior depends on option states (`enabled/disabled/auto`).
- `summary()` relies on variables defined elsewhere (`cam_enabled`, etc.); ordering and subdir definitions must remain consistent.
- Enabling DNG output without `libtiff-4` availability can force configuration failure when option is required.

**Study notes**
- Verify how `cam` / `lc-compliance` options are declared (`feature` vs boolean) in parent Meson files.
- Trace where `cam_enabled`, `cam_options`, `qcam_enabled`, `lc_compliance_enabled` are set (likely in included subdirs/common logic).
- Compare with sibling app Meson files to confirm consistent optional-dependency handling patterns.

