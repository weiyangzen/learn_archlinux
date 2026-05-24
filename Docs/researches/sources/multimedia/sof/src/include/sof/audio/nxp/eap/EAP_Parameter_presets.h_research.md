# Research: sources/multimedia/sof/src/include/sof/audio/nxp/eap/EAP_Parameter_presets.h

Source group: `group-025887-6d333b124219`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-025887-6d333b124219

### `sources/multimedia/sof/src/include/sof/audio/nxp/eap/EAP_Parameter_presets.h`
- **Purpose:** Provides EAP preset parameter blobs, either by including real preset headers or by exposing zeroed stub arrays when `CONFIG_COMP_NXP_EAP_STUB` is enabled.
- **Important symbols/configuration:**
  - Compile-time switch: `CONFIG_COMP_NXP_EAP_STUB`.
  - Non-stub path includes preset headers such as `EAP_Parameter_AllEffectOff.h`, `..._VoiceEnhancer.h`, etc.
  - Stub path defines:
    - `InstParams_allEffectOff[28]`
    - `ControlParamSet_*[216]` for multiple presets.
- **Dependencies:**
  - `nxp/eap/EAP_Includes/EAP16.h` (likely for fixed-width types or EAP common types).
  - External preset headers under `Example_Application/CONFIG_HEADER/`.
- **Integration role:** Acts as a central preset-selection shim so higher-level EAP code can reference consistent symbol names independent of whether full preset assets are present.
- **Risks:**
  - Stub arrays are **definitions in a header** (not `extern`/`static`), which can cause multiple-definition linker failures if included by more than one translation unit.
  - Stub presets are all-zero data; behavior may be invalid/silent/non-representative versus production tuning.
  - Hardcoded blob sizes (`28`, `216`) are brittle if upstream preset formats change.
- **Study notes:**
  - Check where these symbols are referenced and whether only one TU includes this header in stub builds.
  - Confirm whether size constants map to ABI-defined parameter block lengths.
  - Validate include-path ownership of `Example_Application/CONFIG_HEADER/*` in the SOF build graph.

### `sources/multimedia/sof/src/include/sof/audio/nxp/eap/eap_lib_defines.h`
- **Purpose:** Central compile-time feature defines for NXP EAP library capabilities.
- **Important symbols/configuration:**
  - Enables many algorithms via `#define ... 1`: `ALGORITHM_CS`, `ALGORITHM_DBE`, `ALGORITHM_EQNB`, `ALGORITHM_AVL`, `ALGORITHM_VC`, `ALGORITHM_XO`, etc.
  - `LVCS_MS_COEFFS_SMALL 1` suggests a specific coefficient-set variant.
  - `NXP_PLATFORM_PROTECTION 0` explicitly disables platform protection path.
- **Dependencies:** Pure macro header; consumed by preprocessor conditionals in EAP sources/build units.
- **Integration role:** Defines the feature matrix at build time, likely controlling compiled code paths and footprint.
- **Risks:**
  - Unconditional `1` flags can increase binary size/CPU if all algorithms are compiled in by default.
  - If different modules assume different macro sets, this header becomes a single point of configuration drift risk.
  - `NXP_PLATFORM_PROTECTION 0` may have security/compliance implications depending on target requirements.
- **Study notes:**
  - Trace each `ALGORITHM_*` usage to identify dead/required paths and runtime coupling.
  - Verify whether these should be Kconfig-derived instead of hardcoded.
  - Check whether `LVCS_MS_COEFFS_SMALL` affects audio quality/performance tradeoffs on target platforms.

