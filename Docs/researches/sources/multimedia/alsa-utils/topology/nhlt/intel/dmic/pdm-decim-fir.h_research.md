# Research: sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/pdm-decim-fir.h

Source group: `group-023256-bbe65e61c6ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/dmic-debug.c`

- **Purpose**: Debug-only dump utilities for Intel DMIC NHLT vendor-blob internals and serialized bytes.
- **Important symbols/config**
  - `#ifdef NHLT_DEBUG`: real implementations only when debug is enabled.
  - `dmic_print_bytes_as_hex()`: prints serialized blob byte-by-byte.
  - `dmic_print_integers_as_hex()`: prints blob as 32-bit words.
  - `dmic_print_internal()`: prints key `intel_dmic_params` register-mirror fields and FIR coefficients.
  - `#else` stubs: no-op functions to keep callers unconditional.
- **Dependencies**
  - `dmic-debug.h` and transitively `dmic-internal.h` for `intel_dmic_params`, constants like `DMIC_HW_CONTROLLERS`.
  - ALSA/common config headers (`aconfig.h`, `alsa/asoundlib.h`), stdio/stdint.
- **Integration role**: Used by processing path (`dmic-process.c`) after calculation and blob construction to inspect generated configuration.
- **Risks**
  - Potential indexing bug pattern in FIR remainder printing (`line += 1` after loop) may not correspond to next unwritten offset.
  - Verbose stdout logging could expose large blobs; should stay debug-gated.
- **Study notes**
  - Treat as diagnostics, not authoritative serialization logic.
  - Compare printed fields with hardware bitfield macros in `dmic-internal.h` when debugging invalid blobs.

## FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/dmic-debug.h`

- **Purpose**: Public declarations for DMIC debug dump helpers.
- **Important symbols/config**
  - Declares `dmic_print_bytes_as_hex`, `dmic_print_integers_as_hex`, `dmic_print_internal`.
- **Dependencies**
  - Includes `dmic-internal.h` for `intel_dmic_params` and integer types.
- **Integration role**: Included by calculation/serialization code so debug calls compile regardless of `NHLT_DEBUG`.
- **Risks**: None significant; behavior differences are compile-time (`NHLT_DEBUG`) in implementation, not visible here.
- **Study notes**: Keep this header lightweight; debug ABI surface is intentionally small.

## FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/dmic-intel.h`

- **Purpose**: Packed wire-format structs for Intel DMIC NHLT vendor-specific blob layout.
- **Important symbols/config**
  - `DMIC_TS_GROUP_SIZE` (4).
  - Packed structs: `dmic_intel_config_data` (top-level), `dmic_intel_pdm_ctrl_cfg`, `dmic_intel_fir_config` with flexible arrays for nested variable-length FIR coeff data.
- **Dependencies**
  - `<stdint.h>` only; wire schema definitions are standalone.
- **Integration role**
  - Used as in-memory register/blob mirror in `intel_dmic_params`.
  - Serialization code copies these struct blocks into final vendor blob.
- **Risks**
  - `__attribute__((packed))` plus flexible arrays requires strict copy/order discipline.
  - Any struct field change is ABI/wire-format sensitive for firmware compatibility.
- **Study notes**
  - This is schema, not policy; mapping and value programming happen in `dmic-process.c`.

## FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/dmic-internal.h`

- **Purpose**: Internal constants, bitfield macros, fixed-point helpers, capability limits, and working structs for DMIC mode search/config.
- **Important symbols/config**
  - HW limits: `DMIC_HW_CONTROLLERS=2`, `DMIC_HW_FIFOS=2`, `DMIC_HW_FIR_LENGTH_MAX=250`, decimation/shift bounds.
  - Fixed-point macros: `Q_MULTSR_32X32`, `Q_CONVERT_FLOAT`, `SATP_INT32`, `INT_MAX(N)`.
  - Register bitfield macros for OUTCONTROL/CIC/MIC/FIR programming.
  - Core runtime structs: `dmic_calc_*`, `dmic_config_*`, and aggregate `intel_dmic_params`.
- **Dependencies**
  - `dmic-intel.h`; also assumes generic macros (`BIT`, `MASK`, `SET_BIT`, `SET_BITS`, `MAX`, `MIN`) come from external/common headers.
- **Integration role**
  - Central contract between topology parsing, decimator mode selection, register programming, and blob emission.
- **Risks**
  - Macro-heavy bit manipulations are error-prone and hard to unit-test in isolation.
  - `intel_dmic_params` mixes input config and output blob state; sequencing mistakes can produce stale/cross-DAI data.
- **Study notes**
  - Start debugging from this header’s limits/macros; most runtime validation in `.c` maps directly to these constants.

## FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/dmic-process.c`

- **Purpose**: End-to-end DMIC configuration engine: parse-set params, search valid decimation modes, choose/scale FIRs, program register-mirror structs, and serialize vendor blob.
- **Important symbols/config**
  - FIR candidate list `fir_list[]` references decimation tables from `pdm-decim-fir.h`.
  - Core helpers:
    - Mode search/matching: `find_modes`, `match_modes`, `select_mode`, `get_fir`.
    - Math: `ceil_divide`, `find_max_abs_int32`, `norm_int32`, `fir_coef_scale`.
    - Register composition: `ipm_helper1/2`, `stereo_helper`, `configure_registers`.
  - Public API:
    - Init/setters: `dmic_init_params`, `dmic_set_*`.
    - Compute: `dmic_calculate`.
    - Readback/serialization: `dmic_get_*`, `dmic_get_vendor_blob_*`.
- **Dependencies**
  - `intel-nhlt.h` for parent context (`intel_nhlt_params`), `dmic-internal.h`, `pdm-decim-fir.h`, `dmic-debug.h`.
  - Uses shared utility macros (`BIT`, `MAX`, `MIN`) assumed from included headers.
- **Integration role**
  - This is the orchestration layer between topology parser inputs and final NHLT endpoint vendor payload.
  - Maintains `dmic_count` to indicate successful computed blobs.
- **Risks**
  - State coupling across two FIFOs and two PDM controllers is complex; cross-DAI interference is explicitly noted in comments.
  - FIR coefficient comment says “reverse order” but loop writes forward (`j=0..length-1`), worth verifying against HW expectation.
  - `dmic_set_mic_params` increments `num_mics` per call without visible bounds check against `vendor[8]`.
  - Assumes caller-provided `vendor_blob` has enough size; relies on separate size query discipline.
- **Study notes**
  - Best reading path: `dmic_calculate` -> `find_modes/match_modes/select_mode` -> `configure_registers` -> blob getters.
  - Error prints are descriptive; useful for deriving topology constraints during bring-up.

## FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/dmic-process.h`

- **Purpose**: Public interface for DMIC NHLT processing module.
- **Important symbols/config**
  - Declares lifecycle: init, set params, calculate, query endpoint params, query/emit vendor blob.
- **Dependencies**
  - `<stdint.h>`; type `struct intel_nhlt_params` is referenced but not defined here (must be visible at include site).
- **Integration role**
  - API boundary used by topology/NHLT builder code.
- **Risks**
  - Header relies on external forward declarations/includes for `intel_nhlt_params`; include-order mistakes can break compilation.
- **Study notes**
  - Interface is mutable-state oriented; call order matters (`init` -> setters -> `calculate` -> getters).

## FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic/pdm-decim-fir.h`

- **Purpose**: Embedded FIR decimation coefficient database used by DMIC mode selection and register programming.
- **Important symbols/config**
  - `struct pdm_decim` metadata: decimation factor, length, shift, band/ripple descriptors, coefficient pointer.
  - Multiple `const int32_t` FIR tap arrays and associated `struct pdm_decim` descriptors (factors 2,3,4,5,6,8,10,12 etc.).
- **Dependencies**
  - `<stdint.h>` only; consumed by `dmic-process.c` via extern-like inclusion of definitions.
- **Integration role**
  - Provides concrete filter options that determine which decimation modes are realizable under HW cycle/RAM constraints.
- **Risks**
  - Header contains large non-`static` definitions; inclusion in multiple C translation units would risk duplicate symbol/link errors unless only included once in practice.
  - Coefficient ordering/metadata must stay consistent with selection assumptions (higher-spec first for same factor).
- **Study notes**
  - This file is data-heavy; algorithmic behavior comes from how `dmic-process.c` prioritizes entries and length constraints.

