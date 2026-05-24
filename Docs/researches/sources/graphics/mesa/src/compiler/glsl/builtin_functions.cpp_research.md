# Research: sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp/chunk-30facbfd4c53-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp/chunk-30facbfd4c53-00002-of-00003_research.md` |
| 3 | 524288-525131 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp/chunk-30facbfd4c53-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-30facbfd4c53-00001-of-00003`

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

### Chunk 2: `chunk-30facbfd4c53-00002-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp` (bytes 262144–524288)

### Purpose
- This chunk is the core built-in registry and constructor logic for Mesa GLSL built-ins, especially:
  - Texture/gather/sparse/clamp/offset variants.
  - Image load/store + image atomics.
  - Atomics, barriers, ballot/vote/subgroup/mesh intrinsics.
  - Math/vector/matrix helpers and bit/packing functions.
- It maps GLSL-visible function names to either:
  - IR stubs that call `__intrinsic_*` symbols, or
  - Direct intrinsic signatures (`sig->intrinsic_id`), depending on mode/flags.

### Important symbols and configuration
- Registration front door: `add_function(...)`, `add_image_function(...)`, `add_image_functions(bool glsl)`.
- Signature builders/macros:
  - `MAKE_SIG`, `MAKE_INTRINSIC`, `UNOPA`, `BINOP`, `SUBGROUP_ARITH`.
- Texture constructor family:
  - `_texture(...)`, `_textureCubeArrayShadow(...)`, `_texelFetch(...)`, `_textureSize(...)`, `_textureQuery*`.
  - Flag system: `TEX_PROJECT`, `TEX_COMPONENT`, `TEX_OFFSET`, `TEX_OFFSET_NONCONST`, `TEX_OFFSET_ARRAY`, `TEX_SPARSE`, `TEX_CLAMP`.
- Image constructor family:
  - `_image_prototype`, `_image_size_prototype`, `_image_samples_prototype`, `_image(...)`.
  - Image capability flags: `IMAGE_FUNCTION_*` (read/write qualifiers, atomic availability, sparse, MS-only, emit-stub, etc.).
- Availability gating is pervasive via predicates such as:
  - `gpu_shader5_or_es31`, `shader_image_load_store`, `sparse_enabled`, `subgroup_*`, `mesh_shader`, `v460_desktop`, etc.
- Lifecycle/thread-safety:
  - Global singleton `static builtin_builder builtins;`
  - Refcounted init/release under `builtins_lock`:
    - `_mesa_glsl_builtin_functions_init_or_ref()`
    - `_mesa_glsl_builtin_functions_decref()`

### Dependencies
- Depends on Mesa IR classes and builders:
  - `ir_function`, `ir_function_signature`, `ir_texture`, `ir_variable`, `ir_factory`, expression opcodes/intrinsics.
- Depends on GLSL type system globals:
  - `glsl_type_builtin_*`, sampler/image metadata helpers, vector/matrix type builders.
- Depends on symbol table + intrinsic symbols:
  - `symbols->get_function("__intrinsic_*")`, `exact_matching_signature(...)`.
- Depends on parser state for availability checks:
  - `_mesa_glsl_find_builtin_function`, `_mesa_glsl_has_builtin_function`.

### Integration role
- This is the translation hub between GLSL built-in syntax and Mesa’s IR/intrinsic backend contract.
- Frontend semantic checks and overload resolution rely on these generated signatures.
- Backend lowering is stabilized by consistent intrinsic naming and typed signature construction.

### Risks and sharp edges
- High combinatorial complexity in texture/sparse/clamp/offset overloads; easy to miss a legal variant or gate incorrectly.
- Flag-driven argument ordering is nontrivial (`bias` ordering note, sparse out-param handling, gather `component/refz` placement).
- Precision qualifiers are intentionally set in select paths; regressions can be subtle for GLES/FP16 behavior.
- Image function qualifier masks (`read_only`, `write_only`, `coherent`, etc.) are correctness-critical for validation.
- Subgroup/ballot/vote have parallel stub and intrinsic paths; mismatch risk if one side changes.
- Matrix inverse/determinant implementations are hand-expanded and lengthy, increasing maintenance/error surface.

### Study notes
- Best entry points for understanding call plumbing:
  - `add_function` → `_texture` / `_image` / `_atomic_*` builder methods.
- For texture overload behavior, trace `flags` handling in `_texture(...)` end-to-end.
- For image behavior, compare prototype generation vs stub emission in `_image(...)` (especially sparse return adaptation).
- For API exposure and lifecycle, review the bottom `extern "C"` block and lock/refcount behavior.

### Chunk 3: `chunk-30facbfd4c53-00003-of-00003`

## `sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp` (CHUNK `30facbfd4c53-00003-of-00003`)

### Purpose
This snippet provides `_mesa_get_main_function_signature`, which retrieves the concrete `void main()` function signature from a shader symbol table and returns it only if it is actually defined.

### Important symbols / configuration
- `ir_function_signature *_mesa_get_main_function_signature(glsl_symbol_table *symbol_table)`
  - Public helper to locate shader entry point signature.
- `symbol_table->get_function("main")`
  - Looks up the `main` function symbol.
- `ir_exec_list void_parameters`
  - Empty parameter list used to match `main` as `void main()`.
- `f->matching_signature(NULL, &void_parameters, false, false, false)`
  - Requests exact signature match for `main` with no return type constraint (`NULL`) and no special matching relaxations.
- `sig->is_defined`
  - Guards against prototype-only declarations; requires an implementation body.

### Dependencies
- GLSL IR types: `ir_function`, `ir_function_signature`, `ir_exec_list`.
- `glsl_symbol_table` API (`get_function`).
- Function-signature matching logic (`matching_signature`).

### Integration role
This is a validation/accessor utility in shader compilation/linking flow: downstream stages can safely use the returned signature as the shader entry point, knowing it is a real `void main()` definition and not just a declaration.

### Risks / edge cases
- Returns `NULL` if `main` is missing, mismatched, or only prototyped, so callers must null-check.
- Strictly targets `void main()`; nonstandard signatures are intentionally rejected.
- Correctness depends on prior pipeline steps having already handled duplicate-definition errors (as comment states).

### Study notes
- The comment clarifies a subtle linker-safety intent: prevent accidental selection of shaders that only declare `main`.
- Good example of defensive IR querying: symbol lookup + exact signature match + definition check.
