# Research: sources/graphics/mesa/src/amd/gmlib/gm/csc_api_funcs.c

Source group: `group-020735-e102e6984cac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/gmlib/gm/cs_funcs.c`
- **Purpose:** Core color-science implementation layer (gamma/EOTF/OETF, RGB↔XYZ/LMS/ITP/LAB/YUV, chromatic adaptation, CCT, gamut validity/clipping, and misc helpers).
- **Important symbols/config:** Static tables `cs_vec_gamma`, `cs_vec_color_space`, `cs_vec_white_point`, `cs_vec_cct_xy`; init path `cs_set_opts_def` → `cs_init` → `cs_init_private`; mode bit `CS_CHAD_D65`; PQ/HLG handling via `cs_gamma_pq`, `cs_gamma_hlg`, `cs_hlg_*`.
- **Dependencies:** Heavy use of `mat_funcs` (`mat_eval_3x3`, `mat_inv3x3`, `mat_pow`, `mat_log*`, interpolation/clamp helpers). Public API and structs come from `cs_funcs.h`.
- **Integration role:** Foundational transform engine used by CSC, CVD, and gamut mapping modules; all higher-level 3DLUT generators rely on this numeric core.
- **Risks:** Many divisions assume non-zero denominators (`xy`/luma ranges); numeric edge behavior depends on caller prevalidation. Multiple “normalize to 10000 nits” conventions require strict caller consistency. Typos/comments suggest maintenance risk but not runtime impact.
- **Study notes:** Trace dataflow as `opts -> s_color_space` (precomputed matrices/limits), then runtime path `nlin->lin -> space/map -> lin->nlin`. Distinguish SDR path vs PQ vs HLG early.

### `sources/graphics/mesa/src/amd/gmlib/gm/cs_funcs.h`
- **Purpose:** Public interface and constants/types for color-space math and conversions.
- **Important symbols/config:** `CS_MAX_LUMINANCE`, `CS_CHAD_D65`, enums (`cs_gamma_type`, `cs_color_space_type`, `cs_white_point_type`), structs `s_cs_opts` and `s_color_space`.
- **Dependencies:** Includes `mat_funcs.h`; consumed by CSC/CVD/GM modules.
- **Integration role:** Contract boundary for configuring color spaces and invoking conversion/gamma/CCT/LAB/HLG functions.
- **Risks:** `static MATFLOAT cs_mat_709_2020[3][3]` in header creates per-TU mutable copies (works, but duplicated state and easy accidental modification).
- **Study notes:** This header defines almost all invariants for units/ranges; read comments on normalized domains before touching call sites.

### `sources/graphics/mesa/src/amd/gmlib/gm/csc_api_funcs.c`
- **Purpose:** API convenience layer for CSC map setup and 3DLUT generation.
- **Important symbols/config:** `csc_api_set_def`, `csc_api_gen_map`, `csc_api_gen_3dlut`; defaults: 17^3 LUT, 12-bit entries, optional merge mode.
- **Dependencies:** Uses `cs_set_opts_def`, `cs_init`, `csc_init_map`, `csc_rgb_to_rgb`, `cs_short2flt_rgb`, `cs_flt2short_rgb`.
- **Integration role:** Entry point for clients that only want to feed opts + LUT buffer and receive transformed LUT.
- **Risks:** No size validation for `ptr_3dlut_rgb` capacity; assumes contiguous `3 * N^3` entries and valid bitwidth.
- **Study notes:** Merge mode repurposes existing LUT values as inputs; non-merge mode generates identity grid.

### `sources/graphics/mesa/src/amd/gmlib/gm/csc_api_funcs.h`
- **Purpose:** Declares CSC API options struct and API functions.
- **Important symbols/config:** `s_csc_api_opts` holds source/destination `s_cs_opts`, `en_chad`, LUT knobs.
- **Dependencies:** Includes `csc_funcs.h`.
- **Integration role:** Thin external-facing contract for CSC-only workflows.
- **Risks:** Raw pointer ownership/lifetime for LUT is caller-managed; no ownership semantics encoded.
- **Study notes:** Minimal layer; behavior mostly delegated to `csc_funcs` + `cs_funcs`.

### `sources/graphics/mesa/src/amd/gmlib/gm/csc_funcs.c`
- **Purpose:** Implements direct color-space conversion map application.
- **Important symbols/config:** `csc_set_def`, `csc_init_map`, `csc_rgb_to_rgb`; matrix precompute in `mat_csc`.
- **Dependencies:** Uses `cs_genmat_rgb_to_rgb`, `cs_nlin_to_lin_rgb`, `cs_lin_to_nlin_rgb`, `cs_clamp_rgb`.
- **Integration role:** Runtime pixel transform for CSC and backend for CSC 3DLUT generation.
- **Risks:** Clamp to `[0,1]` after matrix in linear domain may clip wide-gamut/intermediate values by design; confirm intended for pipeline.
- **Study notes:** Simple pipeline: degamma source -> matrix -> clamp -> regamma destination.

### `sources/graphics/mesa/src/amd/gmlib/gm/csc_funcs.h`
- **Purpose:** Defines CSC runtime map struct and function prototypes.
- **Important symbols/config:** `s_csc_map` contains source/destination `s_color_space`, `en_chad`, `mat_csc`.
- **Dependencies:** Includes `cs_funcs.h`.
- **Integration role:** Internal state carrier for CSC transforms and LUT generation.
- **Risks:** No explicit invalid-state flag if init fails; callers assume successful matrix generation.
- **Study notes:** Mostly structural; all algorithmic complexity sits in `cs_funcs`.

### `sources/graphics/mesa/src/amd/gmlib/gm/cvd_api_funcs.c`
- **Purpose:** API wrapper for Color Vision Deficiency (daltonization) map + 3DLUT generation.
- **Important symbols/config:** `cvd_api_set_def`, `cvd_api_gen_map`, `cvd_api_gen_3dlut`; default `ECM_NONE`, gains zeroed.
- **Dependencies:** Uses `cvd_set_def`, `cvd_rgb_to_rgb`, `cs_init`, and RGB int/float conversion helpers.
- **Integration role:** Client-facing setup path for generating correction LUTs from simple mode/gain controls.
- **Risks:** Same LUT buffer-size assumptions as CSC API; no validation of gain ranges in this layer.
- **Study notes:** Color-space initialization is shared with core CS layer; CVD algorithm works in that configured space.

### `sources/graphics/mesa/src/amd/gmlib/gm/cvd_api_funcs.h`
- **Purpose:** Declares CVD API opts and function entry points.
- **Important symbols/config:** `s_cvd_api_opts` (mode, `gain[3]`, `s_cs_opts`, LUT params).
- **Dependencies:** Includes `cvd_funcs.h`.
- **Integration role:** Public option surface for CVD-only users.
- **Risks:** Caller responsibility for pointer validity and LUT memory lifecycle.
- **Study notes:** API is intentionally parallel to CSC API (same LUT workflow pattern).

### `sources/graphics/mesa/src/amd/gmlib/gm/cvd_funcs.c`
- **Purpose:** Implements CVD simulation/correction (daltonization variants).
- **Important symbols/config:** Modes `ECM_DALTON_SLD3` and `ECM_DALTON_SLD1`; model matrices `cvd_mat_rgb2lms`, `cvd_mat_lms2rgb`, deficiency matrices and error-remap matrices.
- **Dependencies:** Uses CS gamma helpers (`cs_gamma_rgb`, `cs_clamp_rgb`) and matrix evaluation from `mat_funcs`.
- **Integration role:** Optional corrective stage that can be baked into LUTs.
- **Risks:** Uses hardcoded model matrices; quality depends on assumptions. `cvd_model_rgb` takes `ptr_color_space` but does not use it internally (API inconsistency).
- **Study notes:** Algorithm: linearize -> simulate deficiency -> compute error map -> add correction by mode/gain -> clamp -> re-encode gamma.

### `sources/graphics/mesa/src/amd/gmlib/gm/cvd_funcs.h`
- **Purpose:** Defines CVD enums/state and function prototypes.
- **Important symbols/config:** `enum cvd_mode`, `enum cvd_type`, `struct s_cvd_map`.
- **Dependencies:** Includes `cs_funcs.h`.
- **Integration role:** Internal/public contract for CVD pipeline.
- **Risks:** Gain constraints only documented, not enforced here.
- **Study notes:** Keep mode semantics clear: 3 independent sliders vs single blended slider.

### `sources/graphics/mesa/src/amd/gmlib/gm/gm_api_funcs.c`
- **Purpose:** API surface for full gamut-mapping engine and LUT generation.
- **Important symbols/config:** `gm_api_set_def`, `gm_api_init`, `gm_api_gen_map`, `gm_api_gen_3dlut`; update-mask workflow (`GM_UPDATE_SRC`, `GM_UPDATE_DST`).
- **Dependencies:** Delegates to `gm_*` core and `cs_set_opts_def`; allocator wrappers call `dm_alloc/dm_free` or `malloc/free` depending build flags.
- **Integration role:** Main orchestration layer clients use for session setup, incremental map regeneration, and LUT emission.
- **Risks:** `LINUX_DM` branch in alloc/free is marked `TBD` (potential null/undefined behavior if compiled in that path). `update_msk` reset to 0 after gen_map means caller must re-set every update.
- **Study notes:** The large comment block documents intended lifecycle and is key for correct integration.

### `sources/graphics/mesa/src/amd/gmlib/gm/gm_api_funcs.h`
- **Purpose:** Declares high-level gamut-mapping options and API.
- **Important symbols/config:** `s_gm_opts` exposes mapping mode, hue-rotation mode, origin factors, sampling resolution, debug flags, color-space opts, update mask, LUT params.
- **Dependencies:** Includes `gm_funcs.h`.
- **Integration role:** Single config object for tuning algorithmic behavior and performance/quality tradeoffs.
- **Risks:** Many interdependent knobs with no validation in header/API boundary; invalid combos may degrade map quality or stability.
- **Study notes:** Treat `update_msk` and resolution knobs (`num_hue_pnts`, `num_edge_pnts`, `step_samp`) as primary cost/quality controls.

### `sources/graphics/mesa/src/amd/gmlib/gm/gm_funcs.c`
- **Purpose:** Core gamut-mapping algorithms: tone mapping, hue rotation/chroma compression, gamut boundary generation, zone-based mapping, LUT acceleration, and 3DLUT synthesis.
- **Important symbols/config:** Constructor alloc hooks; PQ LUT tables `gm_lin2pq/gm_pq2lin`; map modes (`EGMM_TM*`), map types (`EMT_SEG/RAD/SEGRAD`), flags (`GM_PQTAB_*`, `GM_ZONE1_FLEX`, `GM_CUSP_ADJUST`).
- **Dependencies:** Built atop `cs_funcs` (ITP conversions, gamma, validity checks) and `mat_funcs` (geometry/interpolation/math).
- **Integration role:** Computational heart behind `gm_api_*`; also offers per-pixel `gm_rgb_to_rgb` and bulk `gm_gen_3dlut`.
- **Risks:** Significant dynamic memory churn tied to update masks; correctness depends on caller-provided alloc/free. Parallel sections under `GM_SIM` require thread-safe alloc/free and no shared-buffer aliasing mistakes. Geometric intersection/radial sampling paths are sensitive to numeric precision.
- **Study notes:** Understand the pipeline in phases: init gamuts -> precompute cusp/origin/edge descriptors -> map ITP per zone -> convert back. Zone logic (`gm_get_zone` + `gm_map_zone*`) is central.

### `sources/graphics/mesa/src/amd/gmlib/gm/gm_funcs.h`
- **Purpose:** Declares gamut-mapping model, constants, flags, enums, and all core APIs.
- **Important symbols/config:** `s_gamut_map` runtime state (color spaces, precomputed grids, alloc hooks); defaults (`GM_NUM_HUE`, `GM_NUM_EDGE`, `GM_STEP_SAMP`), update flags, mode bitmasks.
- **Dependencies:** Includes `mat_funcs.h` and `cs_funcs.h`.
- **Integration role:** Structural backbone that all GM API/core functions mutate/read.
- **Risks:** Bitmask overlap (`GM_PQTAB_3DLUT` and `GM_SCALE_LUMA` both `0x04`) is context-dependent and easy to misuse if flags are mixed carelessly.
- **Study notes:** Static defaults `gm_vec_org13_factor_def` and `gm_vec_cusp_rgb` define baseline behavior and are worth validating against target quality goals.

### `sources/graphics/mesa/src/amd/gmlib/gm/mat_funcs.c`
- **Purpose:** Low-level math/matrix/interpolation utilities used across CS/CSC/CVD/GM.
- **Important symbols/config:** 3x3 ops (`mat_eval_3x3`, `mat_mul3x3`, `mat_inv3x3`), normalization/indexing/interpolation helpers, fast math fallback (`mat_fast_rsqrt/log/exp`) when `GM_MAT_MATH` not defined.
- **Dependencies:** Standard `<math.h>` plus local macros/types from `mat_funcs.h`.
- **Integration role:** Shared numeric substrate; precision and stability here affect all color pipelines.
- **Risks:** `mat_gain_vec` ignores `size` and loops fixed `3` (API-contract mismatch). `mat_inv3x3` returns `0` on singular/near-singular and callers must check. Macro vs function rounding behavior differs for negatives.
- **Study notes:** If debugging artifacts, verify whether build uses standard math (`GM_MAT_MATH`) or fast approximations first.

### `sources/graphics/mesa/src/amd/gmlib/gm/mat_funcs.h`
- **Purpose:** Math utility declarations, numeric macros, and common type definition.
- **Important symbols/config:** `MATFLOAT` as `double`, clamp/min/max/round macros, precision threshold `PRECISION_LIMIT`, interpolation and LUT-index helpers, 3DLUT order enum.
- **Dependencies:** Base header for all GM/CS family code.
- **Integration role:** Defines shared numeric conventions and utility API used everywhere else.
- **Risks:** Macro `MAT_ROUND(a)` is simplistic (`a+0.5`) and not symmetric for negatives; code often prefers `mat_round`. `MAT_SWAP` XOR macro is type-restrictive and unsafe for non-integer uses.
- **Study notes:** This header is the best place to audit global numerical policy changes before touching higher-level algorithms.

