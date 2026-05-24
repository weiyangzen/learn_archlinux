# Research: sources/multimedia/libcamera/src/ipa/rpi/vc4/meson.build

Source group: `group-025422-edfe15449f23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/meson.build`

**Purpose**
- Defines build rules for the Raspberry Pi VC4 IPA shared module (`ipa_rpi_vc4`) in libcamera.
- Ensures the module is optionally signed and installed into the IPA module directory.

**Important symbols / configuration**
- `ipa_name = 'ipa_rpi_vc4'`: module target name.
- `vc4_ipa_deps`: links against `libcamera_private` and `libatomic`.
- `vc4_ipa_libs`: `link_whole` pulls in RPi IPA helper/common/controller static libs.
- `vc4_ipa_sources`: only `vc4.cpp`.
- `shared_module(...)`: builds loadable IPA `.so` with no prefix, installs to `ipa_install_dir`.
- `ipa_sign_module` block: emits `<module>.so.sign` using `ipa_sign` + private key when signing is enabled.
- `subdir('data')`: includes data/tuning-related sub-build logic.
- `ipa_names += ipa_name`: registers module name in broader IPA list.

**Dependencies**
- Build-time Meson variables from parent scope: `ipa_includes`, `libipa_dep`, `ipa_install_dir`, signing vars.
- Internal libcamera/RPi IPA libraries listed in `vc4_ipa_libs`.

**Integration role**
- Connects VC4-specific IPA implementation into libcamera’s IPA plugin system so pipeline handlers can load `rpi/vc4`.

**Risks**
- Missing parent-scope Meson vars or signing toolchain breaks build/sign path.
- `link_whole` can increase binary size and expose tight coupling to internal libs.

**Study notes**
- Compare with other RPi IPA Meson files (e.g., `pisp`/`vc5` if present) to see shared pattern vs platform-specific differences.
- Verify how `.so.sign` is consumed at runtime in the platform security model.

---

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/vc4.cpp`

**Purpose**
- Implements the VC4/BCM2835 IPA backend (`IpaVc4`) that translates controller metadata/statistics into BCM2835 ISP V4L2 controls and vice versa.
- Exposes IPA module entrypoints (`ipaModuleInfo`, `ipaCreate`) for dynamic loading.

**Important symbols / configuration**
- `class IpaVc4 : public IpaBase`: VC4 platform specialization via overrides:
  - `platformInit`: validates tuning target must be `"bcm2835"`.
  - `platformConfigure`: caches ISP control map, validates required controls, maps lens shading DMA buffer.
  - `platformPrepareIsp` / `platformPrepareAgc`: applies per-frame control programming from controller metadata.
  - `platformProcessStats`: converts raw `bcm2835_isp_stats` into `RPiController::Statistics`.
- Required ISP controls checked in `validateIspControls()`:
  - WB gains, digital gain, CCM, gamma, black level, GEQ, denoise, sharpen, DPC, lens shading, CDN.
- Control application helpers (`applyAWB`, `applyDG`, `applyCCM`, `applyGamma`, etc.) serialize Linux BCM2835 ISP structs into `ControlValue` payloads.
- Lens shading path:
  - `lsTableHandle_` + `mmap`ed `lsTable_`, `MaxLsGridSize` bound.
  - `applyLS` chooses grid cell size and writes U4.10 table data.
  - `resampleTable` performs bilinear resample from 16x12 center-sampled source to destination corner-sampled grid.
- Denoise mode mapping in `handleControls` translates libcamera draft control enums to `RPiController::DenoiseMode`.
- AF integration: `applyAF` emits `V4L2_CID_FOCUS_ABSOLUTE` via `setLensControls`.

**Dependencies**
- Kernel interface: `<linux/bcm2835-isp.h>` structs and BCM2835 ISP V4L2 CIDs.
- libcamera core: `ControlList`, `ControlInfoMap`, metadata/control IDs, logging.
- RPi controller stack: status structs (`AwbStatus`, `AgcStatus`, etc.), algorithms (`AgcAlgorithm`, `DenoiseAlgorithm`), `IpaBase` lifecycle/signals.
- POSIX memory APIs: `mmap`, `munmap`.

**Integration role**
- Sits between Raspberry Pi pipeline handler/controller and the VC4 ISP driver:
  - Upstream: consumes controller-produced metadata/status and user controls.
  - Downstream: emits ISP control lists and lens controls.
  - Reverse path: ingests ISP statistics, normalizes/scales them, and feeds controller algorithms.

**Risks**
- Memory/resource handling: LS buffer mapping errors or size mismatches can disable lens shading.
- Control contract fragility: missing required ISP controls causes configure failure.
- Numeric/precision behavior:
  - Fixed-point conversions (`*1000`, U4.10 clamp to `16383`) can clip/quantize.
  - Weighted AGC/stat sums cast into integer types may lose precision.
- Algorithm availability assumptions:
  - Missing `"SDN"`/`"denoise"` algorithm logs warning and exits control handling early.
- Threading/ordering sensitivity:
  - Metadata locking strategy is explicit; incorrect future changes could introduce race/order bugs.
- Hard target check (`"bcm2835"`) rejects mismatched tuning configurations.

**Study notes**
- Trace `IpaBase` to understand frame pipeline timing and when `platformPrepareIsp` vs `platformPrepareAgc` are called.
- Cross-check BCM2835 ISP struct layouts/CID semantics with kernel headers for compatibility constraints.
- Validate how `MaxLsGridSize` is defined and guaranteed versus worst-case `(w*h*4*2)` usage.
- Review sibling IPA implementations for shared patterns and VC4-specific deviations (especially stats normalization and denoise/CDN coupling).

