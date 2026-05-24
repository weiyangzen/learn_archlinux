# Research: sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/src/src/ToneMapGenerator.c

Source group: `group-020734-3ecf503e36b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/src/src/AGMGenerator.c`

- **Purpose**
  - Wraps GMLib AGM tone/gamut mapping setup and execution.
  - Converts external `ToneMappingParameters` + HDR metadata into `gamutMapParams`, then runs map + 3D LUT generation.

- **Important symbols/configuration**
  - `TranslateTfEnum(...)`: maps public `TMG_TF_*` to internal `cs_gamma_type` (`EGT_*`); rejects unsupported TFs.
  - `AGMGenerator_SetGMAllocator(...)`: installs allocator/free/context used later by `gm_ctor`.
  - `AGMGenerator_ApplyToneMap(...)`: lazy-inits AGM once (`GMCtor`, defaults), then calls:
    1. `AGMGenerator_SetAgmOptions`
    2. `AGMGenerator_GMGenerateMap`
    3. `AGMGenerator_GMGenerate3DLUT`
  - `AGMGenerator_SetAgmOptions(...)` key config:
    - Algorithm switch: `TMG_A_AGM` => `EGMM_TM_CHTO` + hue rotation; else `EGMM_TM` + no hue rotation.
    - Update mask logic with `GM_UPDATE_SRC` / `GM_UPDATE_DST`.
    - LUT config (`ptr_3dlut_rgb`, `num_pnts_3dlut`, `bitwidth_3dlut=12`, merge flag).
    - Source/destination chromaticities loaded from fixed-point metadata (`/50000.0`).
    - Luminance and PQ normalization setup (`MAX_LUMINANCE` fallback unless normalized PQ).
    - Corrective luminance-bound adjustment forcing src bounds to cover dst bounds and marking src update.

- **Dependencies**
  - Internal GMLib API: `gm_api_set_def`, `gm_api_gen_map`, `gm_api_gen_3dlut`, `gm_ctor`, `gm_dtor`.
  - Types/constants from AGM/GMLib headers (`GM_*`, `EGT_*`, `EGMM_*`, `EHRM_*`, etc.).

- **Integration role**
  - Core AGM backend used by higher-level `ToneMapGenerator` orchestration.
  - Accepts optional incoming LUT state and merge flag, enabling LUT stage chaining (CSC + AGM).

- **Risks / notable issues**
  - No null-pointer validation for input pointers (`p_agm_generator`, metadata, `tmParams`).
  - Allocator callbacks are accepted without validation before constructor use.
  - `ApplyToneMap` initialization depends on field `initalized` (spelling as in code); correctness relies on struct definition consistency.
  - Hardcoded tuning constants (`step_samp`, point counts, mode flags) may be fragile if content/display regimes vary.

- **Study notes**
  - This file is a translation/config bridge, not algorithm math implementation.
  - Good next read: AGM/GMLib headers defining `gamutMapParams` and `gm_api_*` semantics.

---

## FILE: `sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/src/src/ToneMapGenerator.c`

- **Purpose**
  - High-level pipeline builder for tone mapping parameters and LUT generation.
  - Chooses transfer functions/primaries, caches source/destination state, and composes CSC + AGM stages.

- **Important symbols/configuration**
  - Static color containers: `BT2020Container`, `DCIP3Container`, `BT709Container`, `BT601Container` (primaries, WP, luminance defaults).
  - `ToneMapGenerator_GenerateToneMappingParameters(...)`:
    - Requires allocator setup (`memAllocSet`).
    - Fills `tmParams` (`lutOutTf`, in/out primaries, shaper TF, LUT dim, normalization factor).
    - Uses cache checks to decide source/destination update flags.
    - Calls `ToneMapGenerator_GenerateLutData(...)`.
  - Policy helpers:
    - `GetLutColorIn()` always `TMG_CP_BT2020`.
    - `GetLutColorOut(...)`: output linear => LUT out primaries forced BT2020.
    - `GetShaperTf(...)`: input PQ/Linear => `TMG_TF_NormalizedPQ`.
    - `GetLutOutTf(...)`: output Linear/PQ => LUT output TF set to PQ.
    - `GetInputNormFactor(...)`: clamps to at least `INPUT_NORMALIZATION_FACTOR`.
  - `ToneMapGenerator_GenerateLutData(...)` pipeline:
    1. Optional CSC from stream container to LUT input container.
    2. AGM tone mapping (`AGMGenerator_ApplyToneMap`).
    3. Optional CSC from LUT output container to destination container.
    - Uses `enable3DLUTMerge` to chain stages into one LUT.

- **Dependencies**
  - AGM module: `AGMGenerator_ApplyToneMap`, allocator setup wrapper.
  - CSC module: `CSCGenerator_ApplyCSC`.
  - C runtime: `memcmp`, `memcpy`, `abs`.

- **Integration role**
  - Orchestrator between container-space normalization (CSC) and core tone mapping (AGM).
  - Caching (`CacheSrcTmParams`, `CacheDstTmParams`) reduces unnecessary AGM source/destination updates across calls.

- **Risks / notable issues**
  - `ToneMapGenerator_GenerateLutData(...)` ignores return codes from `CSCGenerator_ApplyCSC` and `AGMGenerator_ApplyToneMap`; always returns `TMG_RET_OK`.
  - `ToneMapGenerator_ContentEqualsContainer(...)` appears to compare wrong fields (`bluePrimaryX` vs container `redPrimaryX`), and checks `bluePrimaryX` twice; likely a correctness bug for CSC bypass decisions.
  - No null-pointer checks on key inputs (`p_tmGenerator`, metadata, `tmParams`).
  - `GetLutOutTf(...)` has unused `outputContainerPrimaries` parameter (API smell).
  - `CacheDstTmParams(...)` duplicates assignment to `outputContainerPrimaries` (harmless redundancy).

- **Study notes**
  - Main design pattern: generate a merged LUT by conditionally prepending/appending CSC around AGM.
  - Caching and update masks are performance-sensitive control points; correctness depends on metadata equality logic.

