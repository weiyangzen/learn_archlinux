# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/meson.build

Source group: `group-025408-e1bc95baa593`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/meson.build`
- **Purpose**: Defines build/install/signing for the Raspberry Pi PiSP IPA shared module (`ipa_rpi_pisp`).
- **Important symbols/config**:
  - `ipa_name = 'ipa_rpi_pisp'`
  - Dependency sets: `pisp_ipa_deps`, `pisp_ipa_libs`, `pisp_ipa_includes`
  - Sources: only `pisp.cpp`
  - `shared_module(...)` settings: no prefix, `link_with : libipa`, `link_whole : pisp_ipa_libs`, install to `ipa_install_dir`, `cpp_args : '-Wno-address-of-packed-member'`
  - Optional signing path via `ipa_sign_module` and `custom_target(... .so.sign ...)`
  - `subdir('data')` indicates extra per-IPA data packaging
  - `ipa_names += ipa_name` registers module in the IPA build list
- **Dependencies**: internal libcamera/private IPA libs plus `libatomic` and `libpisp`.
- **Integration role**: Build-system glue that makes the runtime-loadable IPA plugin artifact available and optionally signed.
- **Risks**:
  - Warning suppression may hide real packed-struct access bugs.
  - `link_whole` can increase binary size / symbol-scope complexity.
  - Signature artifact is `install : false`; deployment/signing flow must be handled elsewhere.
- **Study notes**: inspect `subdir('data')` contents and top-level IPA loader/signature validation path to understand runtime trust/loading behavior.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/pisp.cpp`
- **Purpose**: Implements PiSP-specific IPA logic (`IpaPiSP`) that translates controller metadata/algorithms into PiSP FrontEnd/BackEnd hardware configuration and converts hardware stats back into controller statistics.
- **Important symbols/config**:
  - Helpers: `clampField`, `generateLut`, `generateDecompandLut`, `packLscLut`, `resampleTable`
  - Core class: `ipa::RPi::IpaPiSP : IpaBase`
  - Lifecycle hooks: `platformInit`, `platformStart`, `platformConfigure`, `platformPrepareIsp`, `platformPrepareAgc`, `platformProcessStats`, `handleControls`
  - Hardware config writers: `applyWBG`, `applyCAC`, `applyCCM`, `applyLensShading`, `applyTdn`, `applyStitch`, `applyTonemap`, etc.
  - FE/BE state: `SharedFD feFD_/beFD_`, mapped pointers `FrontEnd *fe_`, `BackEnd *be_`
  - Temporal runtime state: `tdnReset_`, `lastExposure_`, `lastStitchExposures_`, `lastStitchHdrStatus_`
  - Module entrypoints: `ipaModuleInfo` (`"rpi/pisp"`), `ipaCreate()`
- **Dependencies**:
  - `libpisp` FrontEnd/BackEnd APIs and PiSP config structs/constants.
  - RPi controller algorithms/status types (`AwbStatus`, `AgcStatus`, `TdnStatus`, etc.).
  - libcamera metadata/controls/logging infrastructure.
- **Integration role**:
  - Sits between pipeline handler + controller + PiSP blocks.
  - Programs per-frame FE/BE enables/LUTs/gains/noise/HDR controls.
  - Emits lens controls (AF) and optional raw stats metadata output.
- **Risks**:
  - `mmap` failure check is likely incorrect (`if (!fe_ || !be_)`); `MAP_FAILED` is not null, so failure could be missed.
  - `platformPrepareIsp()` dereferences `deviceStatus` for `lastExposure_` without local null check.
  - Saturation control clamps hardware shift fields to `<=2` but shifts WBG gains by unbounded status values (`>> shiftR/G/B`), which can be unsafe/undefined for large shifts.
  - Many feature enables depend on presence of per-frame metadata; missing status can silently disable/skip blocks.
- **Study notes**:
  - Read `common/ipa_base.h` for call ordering, thread model, and shared members (`controller_`, `mode_`, `hdrStatus_`, `stitchSwapBuffers_`).
  - Cross-check struct bit widths in `libpisp` headers against `clampField` usage.
  - Trace metadata key producers (`*.status` names) in controller algorithms to verify nullability assumptions and frame-delay semantics.

