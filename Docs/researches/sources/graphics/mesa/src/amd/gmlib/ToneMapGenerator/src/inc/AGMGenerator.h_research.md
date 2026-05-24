# Research: sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/src/inc/AGMGenerator.h

Source group: `group-020733-396224604026`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/src/inc/AGMGenerator.h`

### Purpose
Defines the C struct/API surface replacing a previous C++ `AGMGenerator` class, centered on gamut-map/tone-map application and lifecycle hooks.

### Important symbols / configuration
- `struct AGMGenerator`
  - Memory hooks: `TMGAlloc allocFunc`, `TMGFree freeFunc`, `void* memoryContext`.
  - State: `bool initalized` (note spelling), `s_gamut_map agmParams`, `s_gm_opts gamutMapParams`.
- `AGMGenerator_ApplyToneMap(...)`
  - Main operation entrypoint: applies tone mapping using source/destination HDR metadata, algorithm selector, runtime params, and flags (`updateSrcParams`, `updateDstParams`, `enableMerge3DLUT`).
- `AGMGenerator_SetGMAllocator(...)`
  - Injects allocator/free callbacks and memory context.
- `AGMGenerator_Exit(...)`
  - Destructor-style cleanup for the C replacement.

### Dependencies
- `ToneMapTypes.h` for metadata/types/enums (`ToneMapHdrMetaData`, `ToneMapAlgorithm`, `ToneMappingParameters`, `TMGReturnCode`).
- `gm_api_funcs.h` for gamut-map engine structs/functions (`s_gamut_map`, `s_gm_opts` and related behavior).

### Integration role
Acts as the stateful bridge between ToneMapGenerator’s higher-level tone mapping flow and lower-level GM library configuration/execution, with explicit memory-management injection.

### Risks
- `initalized` typo may propagate subtle bugs if similarly misspelled checks are inconsistent across implementation files.
- Allocator hooks are optional at type level; misuse/null hooks could break downstream GM allocations if not validated in implementation.
- API has multiple behavior flags; call-site combinations may create hard-to-test branches.

### Study notes
- Trace `.c` implementation of `AGMGenerator_ApplyToneMap` to confirm ownership/lifetime of LUT buffers and whether `updateSrcParams`/`updateDstParams` mutate persistent `agmParams`.
- Verify error-mapping policy from GM-lib return codes to `TMGReturnCode` for diagnosability consistency.

---

## FILE: `sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/src/inc/CSCGenerator.h`

### Purpose
Header-local CSC helper pipeline that maps ToneMap transfer-function/metadata inputs into CSC library options, generates CSC map, and emits/merges 3D LUT output.

### Important symbols / configuration
- `TranslateTfEnum(...)`
  - Converts `ToneMapTransferFunction` to CSC gamma enum (`cs_gamma_type`).
  - Supported: `TMG_TF_SRGB`, `TMG_TF_BT709`, `TMG_TF_G24`, `TMG_TF_HLG`, `TMG_TF_PQ`, `TMG_TF_NormalizedPQ`.
- `CSCSetOptions(...)`
  - Populates `s_csc_api_opts` from source/destination HDR metadata and `ToneMappingParameters`.
  - Configures 3D LUT merge fields:
    - `ptr_3dlut_rgb = tmParams->lutData`
    - `num_pnts_3dlut = tmParams->lutDim`
    - `bitwidth_3dlut = 12`
    - `en_merge_3dlut = merge3DLUT`
  - Sets custom colorimetry (`ECST_CUSTOM`) from metadata primaries/white point scaled by `/50000.0`.
  - Luminance range: min fixed `0.0`, max from `maxMasteringLuminance`.
  - PQ normalization:
    - `TMG_TF_NormalizedPQ` uses `tmParams->inputNormalizationFactor`.
    - Others use `MAX_LUMINANCE`.
- `CSCGenerator_ApplyCSC(...)`
  - Pipeline wrapper: ctor -> defaults -> set options -> gen map -> gen 3DLUT.

### Dependencies
- `csc_api_funcs.h` for CSC structs/functions (`csc_ctor`, `csc_api_set_def`, `csc_api_gen_map`, `csc_api_gen_3dlut`, enums/constants).
- `ToneMapTypes.h` for metadata/enums/return codes and `ToneMappingParameters`.
- Implicit constant use: `MAX_LUMINANCE` must be provided by included headers.

### Integration role
Provides the CSC stage likely used after/alongside tone-map generation to align source/destination color spaces and transfer functions, optionally merging with an existing LUT in `tmParams`.

### Risks
- `CSCGenerator_ApplyCSC` ignores `CSCSetOptions` return value; invalid transfer-function mapping can be silently dropped, yet pipeline still proceeds.
- No local null checks for `srcMetaData`, `dstMetaData`, `tmParams`, `tmParams->lutData`.
- Hardcoded `/50000.0` metadata normalization assumes fixed HDR metadata encoding; malformed/out-of-range values may propagate into CSC math.
- `bitwidth_3dlut` fixed to `12` may mismatch external LUT expectations.
- `TMG_TF_NormalizedPQ` output path reuses `inputNormalizationFactor`; semantics for output normalization may be incorrect depending on intended model.

### Study notes
- Confirm whether call sites rely on `CSCSetOptions` failure signaling; if yes, bug fix is to check and early-return error in `CSCGenerator_ApplyCSC`.
- Validate expected units/ranges for chromaticity and luminance metadata at ingestion boundary.
- Check whether CSC API expects destination PQ normalization separate from source normalization in normalized-PQ workflows.

