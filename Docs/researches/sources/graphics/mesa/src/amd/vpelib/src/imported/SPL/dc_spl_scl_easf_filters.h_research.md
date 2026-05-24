# Research: sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_scl_easf_filters.h

Source group: `group-020764-6837efb42627`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/Makefile`
- **Purpose:** Declares the SPL subcomponent object list and appends them into AMD display build inputs.
- **Important symbols/config:** `SPL` object list, `AMDDALPATH`, `AMD_DAL_SPL`, `AMD_DISPLAY_FILES +=`.
- **Dependencies:** Assumes DAL path layout `$(AMDDALPATH)/dc/sspl/`.
- **Integration role:** Build glue; ensures scaler core, filter tables, fixed-point/custom-float helpers are linked together.
- **Risks:** Path mismatch (`dc/sspl` vs local `imported/SPL`) can silently break integration in nonstandard trees.
- **Study notes:** Start here to identify SPL compilation unit boundaries quickly.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl.c`
- **Purpose:** Main SPL scaler engine: computes recout, ratios, taps, viewport/inits, DSCL programming fields, EASF/iSHARP/UPSP configuration.
- **Important symbols/config:**  
  - Entry points: `spl_calculate_scaler_params`, `spl_get_number_of_taps`.  
  - Geometry/pipe slicing: `calculate_plane_rec_in_timing_active`, `calculate_mpc_slice_in_timing_active`, `calculate_odm_slice_in_timing_active`.  
  - Quality decisions: `spl_get_optimal_number_of_taps`, `enable_easf`, `spl_get_isharp_en`, `spl_get_dscl_mode`.  
  - Compile-time gates: `CONFIG_DRM_AMD_DC_DCN6_0`, `TRIM_SPL_VPE` (YUV422 path, chroma divisors, UPSP support).  
- **Dependencies:** `dc_spl.h`, `dc_spl_scl_easf_filters.h`, `dc_spl_isharp_filters.h`, `spl_debug.h`, plus fixed-point helpers/macros from SPL namespace/types.
- **Integration role:** Converts high-level plane/stream state (`spl_in`) into register-ready `dscl_prog_data` inside `spl_out`.
- **Risks:**  
  - Heavy reliance on asserts for bounds/format assumptions; release builds may miss invalid inputs.  
  - Many hardware-tuned magic constants (EASF/ISHARP PWL, thresholds) are brittle for porting.  
  - Mutates policy state (`lls_pref` auto-selection) during calculation, which can affect caller expectations.  
- **Study notes:** Best learning path is call-flow tracing: `spl_calculate_scaler_params` → taps/ratios/recout → inits/viewports → dscl data → EASF/iSHARP fill.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl.h`
- **Purpose:** Public SPL interface for scaler parameter computation and tap-only query.
- **Important symbols/config:** `BLACK_OFFSET_RGB_Y`, `BLACK_OFFSET_CBCR`, function declarations for two exported APIs.
- **Dependencies:** `dc_spl_types.h`, `SPL_NAMESPACE` macro convention.
- **Integration role:** Thin boundary header used by callers in display pipeline code.
- **Risks:** Minimal; correctness depends entirely on `dc_spl_types.h` ABI stability.
- **Study notes:** Use this file to identify the only externally intended APIs in this slice.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_filters.c`
- **Purpose:** Utility conversion from S1.10 filter coefficients to S1.12.
- **Important symbols/config:** `convert_filter_s1_10_to_s1_12`, `NUM_PHASES_COEFF`.
- **Dependencies:** `dc_spl_filters.h`.
- **Integration role:** Generic helper for coefficient format conversion (currently simple multiply by 4).
- **Risks:** No bounds checks; caller must size output correctly.
- **Study notes:** Tiny but foundational for understanding coefficient quantization conventions.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_filters.h`
- **Purpose:** Declares filter conversion helper and phase-count constant.
- **Important symbols/config:** `NUM_PHASES_COEFF 33`, conversion API signature.
- **Dependencies:** `dc_spl_types.h`.
- **Integration role:** Shared utility header used by EASF/ISHARP filter modules.
- **Risks:** Constant coupling; if phase count changes globally this header must stay aligned.
- **Study notes:** Confirms table layout assumption: `num_entries = 33 * taps`.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_isharp_filters.c`
- **Purpose:** iSHARP support data and logic: blur-scale coefficient tables, adaptive 1D LUT generation, sharpness scaling policy mapping.
- **Important symbols/config:**  
  - LUT generation/cache: `spl_build_isharp_1dlut_from_reference_curve`, `filter_isharp_1D_lut_pregen`.  
  - Sharpness mapping: `spl_calculate_sharpness_level_adj`, `spl_calculate_sharpness_level`.  
  - Coeff accessors: `spl_dscl_get_blur_scale_coeffs_64p`, `_s1_10`, `spl_set_blur_scale_data`.  
- **Dependencies:** `spl_debug.h`, `dc_spl_filters.h`, `dc_spl_isharp_filters.h`, fixed-point ops.
- **Integration role:** Supplies iSHARP LUT/filter payload consumed by `dc_spl.c` when iSHARP is enabled.
- **Risks:**  
  - Static pregen cache is shared mutable state; thread-safety depends on broader call discipline.  
  - Policy-dependent sharpness adjustments are nontrivial and easy to misinterpret in tuning/debug.  
- **Study notes:** Verify behavior by checking `(setup, sharpnessX1000)` cache hit logic and discrete-to-physical sharpness mapping.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_isharp_filters.h`
- **Purpose:** Public declarations/types for iSHARP filter utilities.
- **Important symbols/config:** `system_setup` enum (`SDR/HDR`, `L/NL`), `isharp_1D_lut_pregen`, sharpness adjustment mapping structs, exported APIs.
- **Dependencies:** `dc_spl_types.h`.
- **Integration role:** Contract between scaler core and iSHARP helper implementation.
- **Risks:** Enum/order stability matters because tables are indexed by `setup`.
- **Study notes:** Treat `system_setup` as a key cross-module control dimension.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_scl_easf_filters.c`
- **Purpose:** EASF scaler filter bank and register-tuning lookup logic.
- **Important symbols/config:**  
  - Large coefficient tables for taps `3/4/6`, ratio bins `0.30..1.00`, in both `S1.10` and converted `S1.12`.  
  - Selector APIs: `spl_dscl_get_easf_filter_coeffs_64p`, `_s1_10`.  
  - Parameter lookup APIs: `spl_get_v_bf3_mode`, `spl_get_reducer_gain*`, `spl_get_gainRing*`, `spl_get_3tap_*`.  
  - `spl_set_filters_data` switches between EASF coefficients (using reciprocal ratios) and legacy scaler coefficients.  
- **Dependencies:** `spl_debug.h`, `dc_spl_filters.h`, `dc_spl_scl_filters.h`, `dc_spl_scl_easf_filters.h`.
- **Integration role:** Supplies adaptive filtering coefficients and per-ratio control words used by `dc_spl.c` when EASF is active.
- **Risks:**  
  - Data-heavy, magic-value-driven implementation; regression risk when editing tables is high.  
  - Ratio-threshold comparisons are fixed-point and strictly `<`; edge-bin behavior should be validated carefully.  
- **Study notes:** Key concept is ratio domain mismatch: EASF tables are selected with `output/input` (`recip_ratios`), not standard `input/output`.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_scl_easf_filters.h`
- **Purpose:** Header for EASF filter selection and ratio-to-register lookup APIs.
- **Important symbols/config:** `scale_ratio_to_reg_value_lookup` struct; exported coefficient and reg-value query functions.
- **Dependencies:** `dc_spl_types.h`.
- **Integration role:** Stable API surface for EASF plumbing in scaler core.
- **Risks:** Sentinel-table convention (`numer < 0`) is implicit and must remain consistent in implementation.
- **Study notes:** Use this header to enumerate all EASF-tuned knobs without digging through giant tables first.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_scl_filters.c`
- **Purpose:** Baseline (non-EASF) scaler coefficient provider for taps `2..8` with ratio-binned table selection.
- **Important symbols/config:**  
  - Main API: `spl_dscl_get_filter_coeffs_64p`.  
  - Ratio bins for taps `3..8`: `<1`, `<4/3`, `<5/3`, otherwise highest bin.  
  - `2-tap` has a dedicated table; `1-tap` returns `NULL` (bypass semantics handled elsewhere).  
- **Dependencies:** `spl_debug.h`, `dc_spl_scl_filters.h`, fixed-point helpers.
- **Integration role:** Default coefficient source used when EASF is disabled.
- **Risks:**  
  - Table selection hard-codes coarse bins; quality/perf tuning needs full retuning if bins change.  
  - Returning `NULL` for 1-tap requires caller discipline to avoid dereference mistakes.
- **Study notes:** Compare this file with EASF selector logic to understand when SPL chooses “classic” vs adaptive filters.

## `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_scl_filters.h`
- **Purpose:** Declares public non-EASF scaler coefficient accessor.
- **Important symbols/config:** `spl_dscl_get_filter_coeffs_64p(int taps, struct spl_fixed31_32 ratio)`.
- **Dependencies:** `dc_spl_types.h`.
- **Integration role:** Shared API consumed by EASF wrapper and scaler core.
- **Risks:** Small surface; main risk is tap/ratio contract misuse by callers.
- **Study notes:** This is the canonical entry for standard DSCL filter-table retrieval.

