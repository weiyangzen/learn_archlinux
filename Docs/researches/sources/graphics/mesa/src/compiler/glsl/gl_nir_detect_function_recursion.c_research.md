# Research: sources/graphics/mesa/src/compiler/glsl/gl_nir_detect_function_recursion.c

Source group: `group-020839-771ffabd80c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/glsl/bc1.glsl`
- **Purpose:** Compute-shader BC1/DXT1 block compressor (4x4 source pixels -> two 565 endpoints + 2-bit index mask).
- **Key symbols/config:**
  - `p_numRefinements` controls iterative endpoint refinement passes.
  - `srcTex` input, `dstTexture` (`rgba16ui`) output.
  - SSBO lookup tables `c_oMatch5/c_oMatch6` (single-color endpoint matching).
  - Compile-time toggles: `BC1_DITHER`, `STB_DXT_USE_ROUNDING_BIAS`.
- **Core flow:** load 4x4 block -> detect flat color fast path -> PCA-like endpoint estimate (`OptimizeColorsBlock`) -> index assignment (`MatchColorsBlock`) -> least-squares refinement (`RefineBlock`) -> endpoint order fix + mask remap -> store packed block.
- **Dependencies/integration:** Uses cross-platform macro include (`OGRE_Load2D`, vector aliases). Fits into GPU texture compression pipeline.
- **Risks:** Heavy float/floor/trunc logic is precision-sensitive; behavior depends on compile-time flags; dithering branch in `MatchColorsBlock` appears to sample `y*4+2` twice (possible indexing bug hotspot to verify).
- **Study notes:** Closely tracks `stb_dxt` behavior (including 565<->888 conversion quirks) for compatibility.

## `sources/graphics/mesa/src/compiler/glsl/bc4.glsl`
- **Purpose:** Compute-shader BC4 encoder for one selected channel (also supports signed-normalized packing path).
- **Key symbols/config:**
  - `params.x` = `p_channelIdx` (0:x, 1:y, else:w), `params.y` = `p_useSNorm`.
  - `local_size = 4x4x4`; shared `g_minMaxValues`, `g_mask`; barriers via `__sharedOnlyBarrier`.
- **Core flow:** each thread reads 4 pixels -> local min/max -> shared reduction over 4 threads -> per-pixel 3-bit index generation -> atomic OR into shared masks -> thread 0 writes packed BC4 block.
- **Dependencies/integration:** Uses shared memory + atomics for mask assembly; writes block words into `dstTexture` (`rgba16ui`).
- **Risks:** Correctness depends on barrier/atomic ordering; channel-selection fallback to alpha (`w`) may surprise callers expecting `z`; assumes endpoint/index packing layout exactly matches downstream decoder expectations.
- **Study notes:** Implementation follows known fast BC4 index derivation method (linear scale with bias).

## `sources/graphics/mesa/src/compiler/glsl/builtin_functions.h`
- **Purpose:** Public declarations for GLSL builtin-function initialization, lookup, and selected generated 64-bit helper builtins.
- **Key symbols/config:**
  - C API: `_mesa_glsl_builtin_functions_init_or_ref`, `_mesa_glsl_builtin_functions_decref`.
  - C++ API: builtin lookup helpers and symbol-table accessors.
  - `generate_ir` namespace exposes `udiv64/idiv64/umod64/imod64/udivmod64`.
- **Dependencies/integration:** Bridges parser/linker code with builtin-function registry and generated IR helpers.
- **Risks:** Header guard typo (`BULITIN_FUNCTIONS_H`) is consistent but nonstandard; C/C++ split means include-order/type visibility matters.

## `sources/graphics/mesa/src/compiler/glsl/builtin_types.cpp`
- **Purpose:** Populates GLSL symbol table with builtin types based on language version/profile/extensions.
- **Key symbols/config:**
  - `builtin_type_versions[]` maps each builtin type to minimum desktop GL / GLES versions.
  - Legacy struct type definitions (`gl_LightSourceParameters`, `gl_FogParameters`, etc.).
  - Entry point: `_mesa_glsl_initialize_types`.
- **Dependencies/integration:** Consumes `_mesa_glsl_parse_state` feature flags and extension enables; writes into `glsl_symbol_table`.
- **Risks:** Large version/extension matrix can regress silently if flags are wrong; compatibility-profile struct exposure is subtle.
- **Study notes:** Duplicate `add_type` calls are intentionally harmless; extension blocks augment version gating.

## `sources/graphics/mesa/src/compiler/glsl/builtin_variables.cpp`
- **Purpose:** Declares builtin constants, uniforms, varyings, and stage-specific variables into GLSL IR based on stage/version/extensions.
- **Key symbols/config:**
  - Massive statevar descriptor tables (`_mesa_builtin_uniform_desc`) map builtin uniforms to driver state tokens.
  - `builtin_variable_generator` methods (`generate_constants`, `generate_uniforms`, `generate_*_special_vars`, `generate_varyings`).
  - `per_vertex_accumulator` builds `gl_PerVertex`-style interface blocks.
- **Dependencies/integration:** Central parser/IR initialization path via `_mesa_glsl_initialize_variables`; depends on `glsl_parse_state`, driver limits, stage enums, extension flags.
- **Risks:** High combinatorial complexity (profile + stage + extension); several spec-quirk workarounds (e.g., deferred `gl_WorkGroupSize`, slot `-1` sink vars) are fragile; hard-coded assumptions (sample-mask array sizing) require periodic revalidation.
- **Study notes:** This file is the canonical map of builtin variable availability and storage mode semantics across all GLSL stages.

## `sources/graphics/mesa/src/compiler/glsl/etc2_rgba_stitch.glsl`
- **Purpose:** Post-process compute shader that combines separately compressed RGB and alpha ETC2 payloads into final RGBA block stream.
- **Key symbols/config:** `srcRGB`, `srcAlpha` (`usampler2D`), `dstTexture` (`rgba32ui`), local size `8x8`.
- **Core flow:** load 64-bit RGB + 64-bit alpha pieces (`uint2` each) and store as `uint4(alpha, rgb)`.
- **Dependencies/integration:** Thin “stitch” stage in ETC2 RGBA (and RG11 combine) pipeline.
- **Risks:** Assumes both sources are aligned/dimension-matched and already correctly encoded.

## `sources/graphics/mesa/src/compiler/glsl/float32.glsl`
- **Purpose:** Software IEEE-like FP32 arithmetic/comparison/conversion primitives in GLSL bitcode form.
- **Key symbols/config:**
  - Compile-time rounding mode (`FLOAT_ROUNDING_MODE`), `RELAXED_NAN_PROPAGATION`.
  - Core helpers: packing/unpacking, jamming shifts, normalize/round/pack.
  - Ops: `__fadd32`, `__fmul32`, `__fmad32`, comparisons/min/max/sat/sign utilities.
- **Dependencies/integration:** Requires shader bit-encoding/integer-mix extensions; used in soft-float execution paths where deterministic behavior is needed.
- **Risks:** Performance/register-pressure heavy; NaN behavior intentionally relaxed; branch-avoidance patterns (`mix`) can be compiler-sensitive.
- **Study notes:** Logic is adapted from Berkeley SoftFloat and mirrors IEEE corner-case handling structure.

## `sources/graphics/mesa/src/compiler/glsl/float64.glsl`
- **Purpose:** Software FP64 arithmetic and conversions (including int64/uint64/fp32 bridges, sqrt, floor/round/fract, min/max).
- **Key symbols/config:**
  - Uses 64-bit integer and bit-encoding extensions.
  - Implements multiword arithmetic helpers (`__add64`, `__sub64`, `__mul64To128`, shift/jamming routines).
  - Main ops: `__fadd64`, `__fmul64`, `__fsqrt64`, conversion suite.
- **Dependencies/integration:** Soft-fp64 backend logic for platforms/paths needing emulation or strict control.
- **Risks:** Very high algorithmic complexity; special-value handling relies on internal conventions/sentinel NaNs; precision/correctness sensitive to compiler behavior.
- **Study notes:** Also SoftFloat-derived; many functions are structured to reduce control-flow insertion.

## `sources/graphics/mesa/src/compiler/glsl/gl_nir.h`
- **Purpose:** Public interface for GL-specific NIR lowering/link support routines.
- **Key symbols/config:** Declarations for lowering atomics/images/samplers/buffers, discard-flow lowering, interface-block lowering, packed-varying lowering.
- **Dependencies/integration:** Consumed by GLSL/NIR linker pipeline stages; ties shader program metadata to NIR transforms.
- **Risks:** API boundary file; mismatched callers/cap assumptions can cause stage/link failures.

## `sources/graphics/mesa/src/compiler/glsl/gl_nir_detect_function_recursion.c`
- **Purpose:** Link-time static recursion detection over NIR call graph.
- **Key symbols/config:**
  - Graph model: `function_state` with `callers`/`callees`.
  - Build edges in `find_recursion`.
  - Iterative pruning of nodes with no in-edges or no out-edges; remaining nodes reported as recursive.
  - Entry point: `gl_nir_detect_recursion_linked`.
- **Dependencies/integration:** Uses NIR instruction traversal, Mesa hash/list utilities, `linker_error`.
- **Risks:** Documented false-positive pattern for connector functions between multiple cycles (not SCC-precise).
- **Study notes:** Candidate for Tarjan/Kosaraju SCC replacement if precision matters.

## `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_atomics.c`
- **Purpose:** NIR-era GLSL atomic-counter linker: discovers active counters, assigns buffer resources, validates limits/overlaps.
- **Key symbols/config:**
  - Tracking structs `active_atomic_counter_uniform` / `active_atomic_buffer`.
  - Discovery via `find_active_atomic_counters` + recursive `process_atomic_variable`.
  - Assignment: `gl_nir_link_assign_atomic_counter_resources`.
  - Validation: `gl_nir_link_check_atomic_counter_resources`.
- **Dependencies/integration:** Consumes `nir_variable` metadata + `gl_constants` limits; populates `prog->data->AtomicBuffers` and per-stage indices.
- **Risks:** Arrays-of-arrays handling is conservative (`FIXME`), may over-count active references; overlap detection depends on offset+name consistency across stages.
- **Study notes:** Spec-required counting rules intentionally charge combined limits per-stage reference, not unique resource.

## `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_functions.c`
- **Purpose:** Links/merges function definitions across shader objects (same stage), resolves overloads/calls, removes unreachable functions, and reconciles global variables.
- **Key symbols/config:**
  - Overload resolution pipeline: `parameter_lists_match`, conversion ranking (`parameter_match_t`), `choose_best_inexact_overload`.
  - Reachability/call resolution: `resolve_calls_and_remove_unreachable` DFS from entrypoint `main`.
  - Cloning/remap: `clone_function`, global-variable remap table, array max-access propagation.
  - Entry point: `gl_nir_link_function_calls`.
- **Dependencies/integration:** Uses NIR clone/remap helpers, Mesa hash tables, linker diagnostics; crucial in multi-object GLSL link.
- **Risks:** Overload ambiguity and implicit-conversion feature flags are easy regression points; unresolved call errors now limited to reachable code paths by design.
- **Study notes:** Dead helper functions are intentionally pruned post-resolution to avoid spurious unresolved-reference failures from unreachable code.

