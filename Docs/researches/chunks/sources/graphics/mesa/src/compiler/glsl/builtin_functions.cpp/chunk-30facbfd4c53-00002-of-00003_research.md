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
