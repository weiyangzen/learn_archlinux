# Research: sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_lower_uniform_to_scalar.c

Source group: `group-021059-39010ff8ac07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_ir.h`
- **Purpose:** Central IR/NIR interface header for Lima Gallium driver; exposes GP/PP compile entry points and custom NIR lowering/optimization passes.
- **Important symbols/configuration:**
  - Debug/error macros: `gpir_debug`, `gpir_error`, `ppir_debug`, `ppir_error` gated by `lima_debug` with `LIMA_DEBUG_GP/PP`.
  - Compile APIs: `gpir_compile_nir(...)` (vertex/GP), `ppir_compile_nir(...)` (fragment/PP), `ppir_regalloc_init(...)`.
  - Pass APIs: uniform scalarization, trig scaling, `ftrunc`/`fdot` lowering, load splitting/duplication, TXP/framebuffer lowering, late PP algebraic pass.
- **Dependencies:** `lima_screen.h` (debug flags/types), `nir.h`, `pipe_format` usage via framebuffer lowering signature.
- **Integration role:** Contract surface between frontend NIR pipeline and backend GPIR/PPIR compilers plus Lima-specific NIR transforms.
- **Risks:** Header/API drift if generated/implemented passes change names or signatures; debug macros rely on global state and `printf`/`fprintf` side effects.
- **Study notes:** Treat this as the pass inventory and pipeline map; cross-check each declared pass with implementation + call sites in shader compile flow.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_algebraic.py`
- **Purpose:** Generates C algebraic-lowering passes for Lima from pattern rules (`nir_algebraic` generator).
- **Important symbols/configuration:**
  - `scale_trig`: rewrites `fsin/fcos(a)` to use `a * 1/(2π)` (Utgard convention).
  - `lower_ftrunc`: custom lowering using `fsign` + `ffloor(fmax(a, -a))`.
  - `lower_fdot`: lowers `fdot{2,3,4}` to multiply + `fsum`; `fsum2` to `fadd`.
  - `ppir_algebraic_late`: `fmax(a, 0.0)` -> `fclamp_pos(a)` for PP.
  - `-p/--import-path` required to import Mesa’s `nir_algebraic`.
- **Dependencies:** Python stdlib (`argparse`, `sys`, `math.pi`), Mesa `nir_algebraic` module at build time.
- **Integration role:** Build-time codegen source for functions declared in `lima_ir.h` (`lima_nir_scale_trig`, `...lower_ftrunc`, etc.).
- **Risks:** Pass ordering sensitivity (comment says trig scaling must run once, late); generator/import-path misconfiguration breaks build; algebraic rewrites can affect precision/NaN behavior.
- **Study notes:** Verify generated C artifact in build tree and where each generated pass is scheduled in Lima compile pipeline.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_duplicate.c`
- **Purpose:** Duplicates selected defs (loads/modifiers/constants) per use-site to reduce register pressure and exploit load slots on Lima hardware.
- **Important symbols/configuration:**
  - Core helper: `duplicate_def_at_use(...)` clones defining instruction near each use (or shared within same parent instruction), rewrites uses, removes original.
  - `pass_flags` marks cloned instructions to avoid re-duplication loops.
  - Passes:
    - `lima_nir_duplicate_modifiers`: duplicates `fneg/fabs` when source is `load_input`/`load_uniform`.
    - `lima_nir_duplicate_load_uniforms`, `..._load_inputs`: intrinsic-based duplication.
    - `lima_nir_duplicate_load_consts`: duplicates all consts, with special FFMA handling (`duplicate_for_ffma=true`).
- **Dependencies:** NIR builder/pass helpers; ALU classification (`nir_alu_instr_is_mul_add`).
- **Integration role:** Late/mid optimization pass before backend lowering/allocation to trade instruction count for lower live ranges.
- **Risks:** Code-size increase; incorrect cursor placement could violate dominance if mishandled; FFMA heuristic is backend-specific and may over-duplicate until later PPIR cleanup.
- **Study notes:** Compare with older `lima_nir_split_loads` strategy; inspect pass order relative to CSE and register allocation for net win.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_lower_framebuffer.c`
- **Purpose:** Lowers fragment color output from linear to sRGB when render target format is sRGB.
- **Important symbols/configuration:**
  - `linear_to_srgb(...)`: converts RGB channels with `nir_format_linear_to_srgb`, preserves alpha from original vec4.
  - `lima_nir_lower_framebuffer_impl(...)`: targets only `nir_intrinsic_store_output` at `FRAG_RESULT_COLOR`; gated by `util_format_is_srgb(color_format)`.
  - Public pass: `lima_nir_lower_framebuffer(shader, color_format)`.
- **Dependencies:** NIR builder; `nir_format_convert` helper; Gallium `pipe_format` + util format checks.
- **Integration role:** Ensures correct color-space conversion if hardware/blend path expects explicit shader-side conversion.
- **Risks:** Only handles `FRAG_RESULT_COLOR` (not clearly MRT locations in this file); assumes source has alpha in component 3; potential double-conversion if another stage already performs sRGB conversion.
- **Study notes:** Confirm compile path passes actual RT format and whether hardware fixed-function sRGB conversion is disabled/enabled concurrently.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_lower_txp.c`
- **Purpose:** Lowers projected texture ops by repacking coord/projector sources into backend-specific texture source (`nir_tex_src_backend1`).
- **Important symbols/configuration:**
  - `get_proj_index(...)`: pattern-matches coord/projector as `mov` from same `load_input` vec4 and extracts projector swizzle index.
  - `lima_nir_lower_txp_instr(...)`:
    - Works only for `nir_instr_type_tex` with projector source and sampler dims `RECT/1D/2D/3D`.
    - Reconstructs combined coord vec3/vec4 depending on pattern and coord arity.
    - Handles 1D special case by duplicating x to satisfy vec3 requirement.
    - Removes original `coord` and `projector` srcs, adds `backend1`.
- **Dependencies:** NIR texture instruction APIs and builder utilities.
- **Integration role:** Backend-adaptation pass translating generic NIR TXP representation into Lima backend encoding expectations.
- **Risks:** Pattern matching is strict (mov/load_input assumptions); unsupported sampler dims skip lowering; semantics fragile if upstream NIR patterns change.
- **Study notes:** Validate backend consumer of `nir_tex_src_backend1` and ensure this pass runs before texture lowering stages that might obscure the matched structure.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_lower_uniform_to_scalar.c`
- **Purpose:** Splits vector `load_uniform` into per-component scalar loads.
- **Important symbols/configuration:**
  - `lower_load_uniform_to_scalar(...)`:
    - For each component, creates 1-component `load_uniform`.
    - Base/range multiplied by 4 (byte-addressing adaptation); index source multiplied by 4.
    - Rebuilds original vector via `nir_vec` and replaces old def.
  - Public entry: `lima_nir_lower_uniform_to_scalar(...)`.
- **Dependencies:** NIR intrinsic construction/manipulation and builder math ops.
- **Integration role:** Normalizes uniform access for Lima backend constraints/preferred scalar handling.
- **Risks:** Addressing assumptions (`*4`) must match uniform layout model; increases instruction count; may interact with later duplication/CSE passes.
- **Study notes:** Check how uniform base/range units are defined in this pipeline to confirm the byte-scaling is correct in all stages.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_split_load_input.c`
- **Purpose:** Replaces `mov(load_input(...).swizzle)` patterns with narrower direct `load_input` instructions.
- **Important symbols/configuration:**
  - Matches ALU `mov` whose source is `load_input`.
  - Requires contiguous swizzle sequence.
  - Hardware guards:
    - Reject unaligned vec3 (`num_components==3 && swizzle>0`).
    - Reject unaligned vec2 (`num_components==2 && swizzle!=0 && swizzle!=2`).
  - Builds new intrinsic with adjusted `component`, same base/type/offset; replaces ALU def.
- **Dependencies:** NIR ALU/intrinsic inspection + builder insertion.
- **Integration role:** Reduces extra move chains and aligns input load shapes with Mali4xx access constraints.
- **Risks:** Narrow pattern coverage (only simple mov/contiguous swizzles); relies on explicit hardware alignment assumptions.
- **Study notes:** Useful to inspect alongside varying packing logic and any upstream vectorization that might produce non-contiguous swizzles.

## `sources/graphics/mesa/src/gallium/drivers/lima/ir/lima_nir_split_loads.c`
- **Purpose:** Aggressively clones `load_input`, `load_uniform`, and `load_const` per use/instruction site to avoid cross-block live ranges and exploit cheap input loads.
- **Important symbols/configuration:**
  - `clone_intrinsic(...)`: deep clone of intrinsic instruction.
  - `replace_intrinsic(...)`:
    - Targets non-constant-offset `load_input/load_uniform`.
    - Uses per-use-instruction hash table to reuse one clone per instruction (except phi special handling).
    - Also handles `if` condition uses.
  - `replace_load_const(...)`: analogous cloning for constants via `nir_build_imm`.
  - `lima_nir_split_loads(...)`: reverse block/instruction walk, applies replacements, updates metadata with `nir_progress`.
- **Dependencies:** NIR core APIs plus Mesa hash table helpers (`_mesa_pointer_hash_table_create`, etc.).
- **Integration role:** Earlier/alternative load-splitting strategy focused on scheduler/register-pressure tradeoff; complements backend bundling model.
- **Risks:** IR growth and compile-time cost; potential overlap/redundancy with newer dedicated duplication passes (`lima_nir_duplicate_*`); skip on const index intrinsics may leave mixed behavior.
- **Study notes:** Compare actual pipeline usage between this pass and 2025 duplicate passes to understand whether this is legacy, complementary, or selectively enabled.

