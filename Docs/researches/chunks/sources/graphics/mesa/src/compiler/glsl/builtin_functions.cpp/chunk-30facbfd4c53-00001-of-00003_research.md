## CHUNK: `sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp` (bytes 0–262144)

### Purpose
This chunk defines the front half of Mesa GLSL built-in registration:  
- feature/version/extension **availability predicates**  
- `builtin_builder` core lifecycle and lookup (`initialize`, `release`, `find`)  
- bulk construction of intrinsic and GLSL built-in function signatures (especially numeric + texture families).

### Important symbols and configuration
- Global lock: `builtins_lock` (`simple_mtx_t`) protects singleton lifecycle work.
- MinGW guard:
  - `#if defined(__MINGW32__) && (DETECT_CC_GCC_VERSION < 703)` with `#pragma GCC optimize("O1")` to avoid known compiler miscompile crashes.
- Availability predicates (many `static bool ...`):
  - version gates (`v110`, `v130`, `v460_desktop`, etc.)
  - stage gates (`derivatives_only`, `gs_only`, compute/mesh/task checks)
  - extension gates (`ARB_*`, `EXT_*`, `OES_*`, `KHR_*`, vendor-specific)
  - composed gates for texture/image/subgroup/atomic variants.
- `builtin_builder`:
  - owns `symbols`, `mem_ctx`, `linalloc`
  - creates symbol table and all signatures via `create_intrinsics()` + `create_builtins()`.
- Signature-generation macros (`FHF`, `FDHF`, `FIUDHF2_MIXED`, etc.) expand overload matrices across scalar/vector + float/double/int/int64/half types.
- Texture helper flags: `TEX_PROJECT`, `TEX_OFFSET`, `TEX_COMPONENT`, `TEX_OFFSET_NONCONST`, `TEX_OFFSET_ARRAY`, `TEX_SPARSE`, `TEX_CLAMP`.

### Dependencies
- Parser/compiler state: `_mesa_glsl_parse_state` (version, stage, enabled extensions).
- Type system: `glsl_type_builtin_*` singletons.
- IR construction: `ir_builder`, `ir_function`, `ir_function_signature`, intrinsic IDs/opcodes.
- Memory/context infra: `ralloc`, `linear_context`.
- GL/Mesa capability metadata from `main/*`, `program/*`, and extension structs.

### Integration role
This file is the canonical mapping layer from GLSL surface API names to Mesa IR signatures/intrinsics. During parsing/type-checking, `find()` resolves overloads against actual arguments and active feature gates, ensuring only legal built-ins are visible for the current shader language/stage/extensions.

### Risks and maintenance hotspots
- Very high combinatorial complexity in overload lists; easy to introduce omissions/inconsistencies across type/stage/extension matrices.
- Predicate drift risk: spec/extension updates require synchronized changes in many composed gate functions.
- Legacy/deprecated texture paths coexist with modern APIs; regression risk around compatibility profile behavior.
- Macro-heavy generation improves coverage but reduces readability and makes debugging mismatched signatures harder.
- Chunk ends mid-function list, so full coverage of later built-ins/implementations is not visible here.

### Study notes
- Read in this order: availability predicates → `builtin_builder::find` → `create_intrinsics` → `create_builtins` macro blocks.
- For debugging a missing built-in: identify predicate gate first, then verify overload registration (`add_function`) and type variants.
- Texture built-ins are best understood by grouping on opcode (`ir_tex`, `ir_txl`, `ir_txd`, `ir_txb`) and flags (`TEX_*`) rather than by API name alone.
