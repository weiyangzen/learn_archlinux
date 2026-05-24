# Research: sources/graphics/mesa/src/mesa/main/texparam.c

Source group: `group-021622-ff191dbc9063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/teximage.h`

**Purpose**
- Core texture-image utility/contract header for Mesa main layer.
- Defines small inline target/face helpers and declares texture-image lifecycle, validation, format-selection, storage, and upload APIs used across texture object/state code.

**Important symbols / configuration**
- Inline target helpers: `_mesa_is_cube_face`, `_mesa_num_tex_faces`, `_mesa_cube_face_target`, `_mesa_tex_target_to_face`.
- Image sanity helpers: `_mesa_is_zero_size_texture`, `_mesa_base_tex_image`.
- Key APIs:
  - Allocation/init/cleanup: `_mesa_get_tex_image`, `_mesa_delete_texture_image`, `_mesa_init_teximage_fields(_ms)`, `_mesa_clear_texture_image`.
  - Format and swizzle: `_mesa_choose_texture_format`, `_mesa_update_teximage_format_swizzle`, `_mesa_validate_texbuffer_format`.
  - Dimension/level checks: `_mesa_max_texture_levels`, `_mesa_legal_texture_dimensions`, `_mesa_get_tex_max_num_levels`, `_mesa_test_proxy_teximage`.
  - Advanced features: sparse checks (`_mesa_sparse_texture_error_check`), external memory multisample storage (`_mesa_texture_storage_ms_memory`), compression eligibility (`_mesa_target_can_be_compressed`).

**Dependencies**
- Types and enums from `mtypes.h` and `formats.h`.
- Used heavily by `texobj.c`, `texparam.c`, and state tracker paths for image creation/validation.

**Integration role**
- Serves as shared glue between GL API entrypoints and lower state-tracker/driver texture resource ops.

**Risks**
- Many target-specific rules are centralized; mistakes in helper use (cube faces, layers, base image assumptions) can propagate widely.
- `_mesa_base_tex_image` clamps base level; callers may silently get clamped level rather than failing.

**Study notes**
- Understand this header first to map where texture object code delegates image work.
- Track call chains from `_mesa_get_tex_image` / `_mesa_init_teximage_fields` into driver-specific upload paths.

---

## `sources/graphics/mesa/src/mesa/main/texobj.c`

**Purpose**
- Implements texture object lifetime, lookup, binding, completeness checks, fallback textures, and several texture-related API entrypoints (`Gen/Create/Bind/Delete`, invalidate, sparse page commitment).

**Important symbols / configuration**
- Object lookup/creation: `_mesa_lookup_texture*`, `_mesa_lookup_or_create_texture`, `_mesa_new_texture_object`.
- Target routing: `_mesa_get_current_tex_object`, `_mesa_tex_target_to_index`.
- Completeness logic: `_mesa_test_texobj_completeness`, `_mesa_cube_level_complete`, `_mesa_cube_complete`.
- Binding/unbinding internals:
  - `bind_texture_object`, `bind_textures`, `bind_texture_unit`.
  - `unbind_texobj_from_fbo`, `unbind_texobj_from_texunits`, `unbind_texobj_from_image_units`.
- Refcount/lifetime: `_mesa_reference_texobj_`, `_mesa_delete_texture_object`.
- Fallback handling: `_mesa_get_fallback_texture` (creates 1x1 fallback, including depth fallback behavior and sync via `st_glFinish`).
- Sparse support: `texture_page_commitment`, `_mesa_TexPageCommitmentARB`, `_mesa_TexturePageCommitmentEXT`.

**Dependencies**
- Mesa core state (`context.h`, `mtypes.h`), hash table/object sharing, framebuffer/image units.
- State tracker interfaces (`st_cb_texture.h`, `st_texture.h`, `st_sampler_view.h`, `st_cb_flush.h`) for actual resource/sampler-view management.
- Bindless texture handling (`texturebindless.h`).

**Integration role**
- This is the central texture-object state machine bridging API semantics and backend resource management.
- Supplies invariants consumed by `texstate.c` and `texparam.c` (e.g., completeness flags, `_Current` binding state).

**Risks**
- Concurrency/lifetime: hash locking + refcounting + delayed deletion are subtle; misuse can cause UAF/leaks.
- Completeness logic is spec-heavy and target-dependent; regressions here affect shader sampling correctness globally.
- Multi-bind partial-error semantics intentionally allow partial success; easy source of behavior mismatch in refactors.
- Sparse commitment alignment/page checks are strict and extension-dependent.

**Study notes**
- Read in order: creation/bind path → completeness checker → delete/unbind path.
- Pay attention to `Target==0` transitional objects (generated-but-never-bound) and DSA/EXT DSA behavior differences.

---

## `sources/graphics/mesa/src/mesa/main/texobj.h`

**Purpose**
- Public internal interface for texture object management and completeness checks.

**Important symbols / configuration**
- Lookup/bind helpers: `_mesa_lookup_texture*`, `_mesa_get_current_tex_object`, `_mesa_get_texobj_by_target_and_texunit`.
- Lifetime API: `_mesa_new_texture_object`, `_mesa_delete_texture_object`, `_mesa_clear_texture_object`, `_mesa_reference_texobj`.
- Locking helpers: `_mesa_lock_texture`, `_mesa_unlock_texture`, `_mesa_lock_context_textures`.
- Completeness interface: `_mesa_is_texture_complete` inline logic (integer/stencil filtering restrictions, mipmap requirement handling).

**Dependencies**
- Includes `samplerobj.h` and `teximage.h`; relies on `gl_texture_object`, `gl_sampler_object`, and completeness flags set in `texobj.c`.

**Integration role**
- Shared contract for callers in `texparam.c`, `texstate.c`, and other main/state-tracker code.

**Risks**
- `_mesa_is_texture_complete` embeds nuanced spec policy (integer textures + weighted-average reduction + filter constraints); changes can have broad shader-visible effects.
- Inline lock helpers increment shared texture state stamps; skipping them can break cross-context synchronization.

**Study notes**
- Treat this file as the “allowed operations and invariants” map for texture objects.
- Cross-reference inline completeness logic with `_mesa_test_texobj_completeness`.

---

## `sources/graphics/mesa/src/mesa/main/texparam.c`

**Purpose**
- Implements texture parameter set/get APIs (legacy bind-to-edit, ARB DSA, EXT DSA, MultiTex variants), including validation, conversions, state invalidation, and texture level parameter queries.

**Important symbols / configuration**
- Validation helpers:
  - `validate_texture_wrap_mode`, `is_texparameteri_target_valid`,
  - `_mesa_legal_get_tex_level_parameter_target`,
  - `_mesa_target_allows_setting_sampler_parameters`.
- Setters:
  - `set_tex_parameteri`, `set_tex_parameterf`,
  - wrappers `_mesa_texture_parameter{f,fv,i,iv,Iiv,Iuiv}`.
- State impact helpers:
  - `flush`, `incomplete` (marks texobj incomplete + state dirty),
  - `texparam_invalidates_sampler_views`,
  - `_mesa_texture_parameter_invalidate` (drops sampler views via state tracker).
- Query paths:
  - `get_tex_level_parameter_image`, `get_tex_level_parameter_buffer`,
  - `get_tex_parameterfv/iv/Iiv`.
- Extension-heavy pnames handled: sparse texture, tiling/protected textures, ASTC decode precision, reduction mode, sRGB decode, texture view fields, etc.

**Dependencies**
- Core texture object/state code (`texobj.h`, `teximage.h`, `texstate.h`).
- Format/introspection helpers (`formats.h`, `glformats.h`).
- State tracker sampler-view release (`st_sampler_view.h`).

**Integration role**
- Main API surface for texture parameter mutation and queries.
- Ensures updates are propagated to derived state and backend views/resources.

**Risks**
- Large switch-based policy matrix across GL versions/extensions; easy to introduce wrong error enum (`INVALID_ENUM` vs `INVALID_OPERATION` vs `INVALID_VALUE`).
- DSA vs non-DSA semantics differ in multiple branches.
- Some changes trigger view invalidation; missing invalidation can yield stale sampling behavior.

**Study notes**
- Best read by workflow:
  1. Setter validation and mutation,
  2. Invalidation behavior,
  3. Query semantics for image vs buffer textures.
- Pay attention to extension gates and profile gates (desktop compat/core vs GLES).

---

## `sources/graphics/mesa/src/mesa/main/texparam.h`

**Purpose**
- Declares internal texture parameter APIs and shared validation helpers.

**Important symbols / configuration**
- Mutation entry points: `_mesa_texture_parameter{f,fv,i,iv,Iiv,Iuiv}`.
- Query-target legality helper: `_mesa_legal_get_tex_level_parameter_target`.
- Sampler-parameter applicability helper: `_mesa_target_allows_setting_sampler_parameters`.

**Dependencies**
- `util/glheader.h` for GL types.

**Integration role**
- Interface consumed by GL API dispatch and other main-layer components needing parameter operations.

**Risks**
- Thin header, but function signatures include `bool dsa`; callers must pass correct mode or error behavior diverges.

**Study notes**
- Use as quick map of canonical internal parameter APIs before diving into `texparam.c`.

---

## `sources/graphics/mesa/src/mesa/main/texstate.c`

**Purpose**
- Maintains derived texture state for rendering: active units, fixed-function combine/texgen, program-driven texture selection, completeness fallback, texture matrices, and context init/free/copy routines.

**Important symbols / configuration**
- State update core:
  - `_mesa_update_texture_state`,
  - `_mesa_update_texture_matrices`.
- Program/fixed-function selection:
  - `update_program_texture_state`,
  - `update_ff_texture_state`,
  - `update_single_program_texture` (uses fallback texture when incomplete).
- Fixed-function combine logic:
  - `calculate_derived_texenv`,
  - `update_tex_combine`,
  - `pack_tex_combine`.
- API entrypoints:
  - `_mesa_ActiveTexture(_no_error)`,
  - `_mesa_ClientActiveTexture`.
- Init/lifecycle:
  - `_mesa_init_texture`, `alloc_proxy_textures`,
  - `_mesa_free_texture_data`,
  - `_mesa_copy_texture_state`,
  - `_mesa_update_default_objects_texture`.

**Dependencies**
- Depends on texture object APIs (`texobj.h`, `teximage.h`) and shader program metadata (`prog->SamplersUsed`, `TexturesUsed`, `ShadowSamplers`).
- Uses state tracker texture callbacks for fallback and sampler-view interactions indirectly.

**Integration role**
- Converts raw object bindings + shader/fixed-function needs into final per-unit `_Current` textures used by draw execution.

**Risks**
- Complex interaction between shader samplers, fixed-function fallback rules, and completeness checks.
- Bitset/bitfield bookkeeping (`_EnabledCoordUnits`, `_TexGenEnabled`, `_TexMatEnabled`) is easy to desync if modified incorrectly.
- Behavior intentionally mirrors legacy GL ordering/priorities; refactors can break old app compatibility.

**Study notes**
- Start from `_mesa_update_texture_state`; trace both “program path” and “fixed-function path.”
- Legacy compatibility logic (texenv precedence, fixed-function enable order) is still active and important.

---

## `sources/graphics/mesa/src/mesa/main/texstate.h`

**Purpose**
- Header for texture state management utilities and update/init entrypoints.

**Important symbols / configuration**
- Inline unit accessors: `_mesa_get_tex_unit`, `_mesa_get_current_tex_unit`, `_mesa_get_fixedfunc_tex_unit`, `_mesa_max_tex_unit`.
- Exported state functions: `_mesa_update_texture_matrices`, `_mesa_update_texture_state`, `_mesa_init_texture`, `_mesa_free_texture_data`, `_mesa_copy_texture_state`, `_mesa_update_default_objects_texture`.

**Dependencies**
- `mtypes.h`, `macros.h`, `enums.h` for context structure and constants.

**Integration role**
- Small but central API boundary for texture state consumers throughout Mesa main layer.

**Risks**
- `_mesa_max_tex_unit` uses max of combined-image-units and coord-units; callers must understand this differs from some APIs that use only one limit.

**Study notes**
- Useful as a roadmap before reading `texstate.c`; inline helpers are heavily used across texture code paths.

