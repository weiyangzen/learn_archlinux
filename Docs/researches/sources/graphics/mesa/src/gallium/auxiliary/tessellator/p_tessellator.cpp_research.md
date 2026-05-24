# Research: sources/graphics/mesa/src/gallium/auxiliary/tessellator/p_tessellator.cpp

Source group: `group-020995-d92bf40c97e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/tessellator/p_tessellator.cpp`

- Purpose: C/C++ bridge that wraps `CHWTessellator` into Mesa-facing `p_tess_*` functions and `pipe_tessellator_data` output layout.
- Important symbols/config:
  - `pipe_tessellator_wrap::pipe_ts`: private subclass wrapper around `CHWTessellator`.
  - `pipe_ts::Init(...)`: maps Mesa spacing (`pipe_tess_spacing`) to `PIPE_TESSELLATOR_PARTITIONING`, and output mode to point/line/CW/CCW triangle.
  - `pipe_ts::Tessellate(...)`: dispatches by `mesa_prim` (`QUADS`, `TRIANGLES`, `LINES`), copies generated domain points into aligned local arrays, returns indices/domain pointers via `pipe_tessellator_data`.
  - Allocation uses `align_malloc(..., 256)` and placement new.
- Dependencies:
  - Mesa utility/memory headers: `util/u_math.h`, `util/u_memory.h`, `pipe/p_defines.h`.
  - Internal tessellation API: `p_tessellator.h`, `tessellator.hpp`.
- Integration role:
  - This is the stable Gallium-side entrypoint (`p_tess_init`, `p_tessellate`, `p_tess_destroy`) used by callers that should not depend directly on the C++ class API.
- Risks:
  - `ts_spacing` indexes a fixed 3-entry table with no local bounds guard.
  - Returned `indices` points into `CHWTessellator` internal buffer; lifetime tied to tessellator object.
  - `assert(0)` on unexpected primitive only active in debug; release behavior depends on caller validity.
- Study notes:
  - Track call sites of `p_tess_init` to confirm valid `spacing` and primitive assumptions.
  - Compare wrapper output semantics with consumers expecting barycentric W (`1-u-v`).

## `sources/graphics/mesa/src/gallium/auxiliary/tessellator/p_tessellator.h`

- Purpose: Public C header for Gallium tessellation helper API and data exchange structs.
- Important symbols/config:
  - Opaque handle: `struct pipe_tessellator`.
  - Input factors: `pipe_tessellation_factors` (`outer_tf[4]`, `inner_tf[2]`).
  - Output payload: `pipe_tessellator_data` (`num_indices`, `num_domain_points`, pointers to indices and U/V arrays).
  - API: `p_tess_init`, `p_tess_destroy`, `p_tessellate`.
- Dependencies:
  - `pipe/p_defines.h` for `mesa_prim`, `pipe_tess_spacing`, and bool/types.
- Integration role:
  - Defines the ABI contract between Gallium code and the C++ reference tessellator wrapper.
- Risks:
  - Output pointers are non-owning and mutable (`uint32_t*`, `float*`), so consumer misuse can corrupt internal state.
  - No explicit thread-safety or ownership annotations.
- Study notes:
  - Confirm whether consumers treat returned buffers as read-only and per-call transient.
  - Validate struct packing/ABI expectations across C/C++ compilation units.

## `sources/graphics/mesa/src/gallium/auxiliary/tessellator/tessellator.cpp`

- Purpose: Core Microsoft reference tessellator implementation (`CHWTessellator`) plus HLSL-style preconditioning wrapper (`CHLSLTessellator`), generating tessellated domain points and connectivity.
- Important symbols/config:
  - Float handling helpers: `tess_isNaN`, `tess_flush`, `tess_fmin`, `tess_fmax` (D3D-like behavior).
  - Fixed-point pipeline: `floatToIDotF`, `floatToFixed`, `fixedToFloat`, `FXP_*` constants, reciprocal LUT `s_fixedReciprocal`.
  - Main domain flows:
    - `TessellateQuadDomain` + `QuadProcessTessFactors` + `QuadGeneratePoints` + `QuadGenerateConnectivity`.
    - `TessellateTriDomain` + tri equivalents.
    - `TessellateIsoLineDomain` + isoline equivalents.
  - Connectivity builders: `StitchTransition`, `StitchRegular`, index patching (`PatchIndexValue`, patch contexts).
  - HLSL wrapper: `CHLSLTessellator::*HLSLProcessTessFactors`, clamping/rounding/reduction logic, last-factor tracking.
- Dependencies:
  - `tessellator.hpp` declarations/constants.
  - `util/macros.h` for `UNREACHABLE`.
  - C math (`ceil`, `<cmath>/<math.h>`).
- Integration role:
  - Algorithmic engine behind Mesa’s wrapper; transforms tess factors into mesh-like UV samples and index buffers consistent with D3D11 reference behavior.
- Risks:
  - Heavy use of type-punning like `*(int*)&float` (strict-aliasing/UB risk on some compilers/settings).
  - Global `#define min/max` macros can conflict with other headers.
  - Large, branch-dense index patching logic is correctness-sensitive and hard to modify safely.
  - Internal buffers fixed at max tessellation; correctness depends on invariant counts never exceeding `MAX_*`.
- Study notes:
  - Focus first on factor processing functions (`*ProcessTessFactors`) to understand culling/clamping/parity.
  - Then trace one full path (e.g., quad odd fractional) through point generation and stitching.
  - Add targeted tests around edge cases: NaN factors, min/max factors, odd/even transitions, isoline density/detail interactions.

## `sources/graphics/mesa/src/gallium/auxiliary/tessellator/tessellator.hpp`

- Purpose: Declarations, constants, enums, and class contracts for reference tessellation implementation.
- Important symbols/config:
  - Limits: `PIPE_TESSELLATOR_*` min/max factors, `MAX_POINT_COUNT`, `MAX_INDEX_COUNT`.
  - Public enums: partitioning, reduction mode, quad reduction axis, output primitive.
  - Data type: `DOMAIN_POINT { float u, v; }` (tri uses implicit `w=1-u-v`).
  - `CHWTessellator` API for init/tessellate/getters; private processing/stitching/index-patching machinery.
  - `CHLSLTessellator` API adds preconditioning and getters for rounded/unrounded factors.
- Dependencies:
  - Standalone header-level constants/types used by both implementation and wrappers.
- Integration role:
  - Defines the reusable reference tessellator interface consumed by `p_tessellator.cpp`.
- Risks:
  - Capacity macros are compile-time limits; changes require validating all count formulas.
  - Class design exposes raw internal pointers via getters; caller discipline is required.
- Study notes:
  - Use this header as map of algorithm phases and internal state before reading cpp details.
  - Key mental model: factor preprocessing -> per-domain point placement -> connectivity stitching with patch contexts.

