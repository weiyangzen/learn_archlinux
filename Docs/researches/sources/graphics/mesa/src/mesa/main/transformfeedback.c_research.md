# Research: sources/graphics/mesa/src/mesa/main/transformfeedback.c

Source group: `group-021623-437fdc9c72f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/main/texstorage.c`
- **Purpose**: Implements immutable texture allocation entrypoints (`glTexStorage*`, `glTextureStorage*`, `EXT TexStorageAttribs*`, and memory-object-backed storage), including validation, image-field initialization, and driver storage allocation.
- **Important symbols/config**
  - `_mesa_is_legal_tex_storage_target`, `_mesa_is_legal_tex_storage_format`: API legality gates (target/format).
  - `tex_storage_error_check`: core semantic checks (dims, levels, immutable state, sparse/protected constraints).
  - `_mesa_sparse_texture_error_check`: sparse page size/alignment/max-size rules (`ARB_sparse_texture*`).
  - `texture_storage(...)`: central worker for error/no-error + proxy/non-proxy + attrib parsing + alloc path.
  - `parse_attribs`: currently handles `GL_SURFACE_COMPRESSION_EXT`.
  - `_mesa_set_texture_view_state` call after successful allocation marks immutable/view metadata.
- **Dependencies**
  - Mesa core helpers (`teximage`, `mipmap`, `glformats`, error/reporting helpers).
  - State tracker callbacks: `st_TestProxyTexImage`, `st_AllocTextureStorage`, `st_SetTextureStorageForMemoryObject`, `st_GetSparseTextureVirtualPageSize`.
- **Integration role**: Bridge between GL API validation and Gallium/state-tracker allocation; ensures texture object metadata is coherent before/after backend allocation and updates FBO attachments.
- **Risks / edge cases**
  - Large responsibility concentration in `texture_storage` increases regression risk when adding new extensions.
  - No-error entrypoints rely on caller contracts; malformed state can bypass diagnostics.
  - Sparse rules are extension-conditional and easy to break with new target/format additions.
- **Study notes**
  - Follow the two-phase pattern: validate → initialize `gl_texture_image` fields → backend alloc → view state/FBO update.
  - Track `suffix/suffix2` string construction; many error paths depend on consistent API name formatting.

---

### `sources/graphics/mesa/src/mesa/main/texstorage.h`
- **Purpose**: Public internal interface for texstorage validation/allocation helpers.
- **Important symbols/config**
  - `_mesa_valid_tex_storage_dim` inline: shared width/height/depth >= 1 rule.
  - Decls for target/format legality and memory-object storage helper.
- **Dependencies**: `gl_context`, texture/memory object types via forward declarations and included headers.
- **Integration role**: Lightweight contract used by texstorage and related multisample/texture-view paths.
- **Risks / edge cases**
  - Inline validation only checks positivity; callers must still enforce per-target/per-level limits.
- **Study notes**
  - Keep this header in sync with texstorage callers to avoid duplicated dimension checks drifting.

---

### `sources/graphics/mesa/src/mesa/main/texstore.c`
- **Purpose**: Generic CPU-side texel upload/conversion pipeline used by fallback texture image/subimage paths.
- **Important symbols/config**
  - `_mesa_texstore`: main dispatcher (fast memcpy, depth/stencil specialized, compressed, generic RGBA conversion).
  - `_mesa_memcpy_texture`, `_mesa_texstore_can_use_memcpy`, `_mesa_texstore_needs_transfer_ops`: fast-path gating.
  - Specialized depth/stencil writers (`_mesa_texstore_z24_s8`, `_mesa_texstore_s8_z24`, `_mesa_texstore_z32f_x24s8`, etc.).
  - `texstore_compressed` static table maps Mesa compressed formats to codec handlers (S3TC/RGTC/ETC/BPTC/FXT1).
  - `store_texsubimage` + `_mesa_store_texsubimage`: map/unmap destination and route through `_mesa_texstore`.
  - `_mesa_compute_compressed_pixelstore` + `_mesa_store_compressed_texsubimage`: compressed block packing/copy logic.
- **Dependencies**
  - Pixel unpack/transfer utilities (`image`, `pack`, `pixeltransfer`, PBO validation).
  - Format conversion/packing (`format_pack`, `format_utils`, `_mesa_format_convert`).
  - State tracker mapping (`st_MapTextureImage` / `st_UnmapTextureImage`).
- **Integration role**: Core software upload fallback behind many drivers; normalizes user-format/type/pixelstore into hardware texture layout.
- **Risks / edge cases**
  - Many per-format manual paths (depth/stencil, YCbCr, swap-bytes) are bug-prone for rare format/type combos.
  - Temporary allocations in conversion paths can fail; callers must handle `GL_FALSE`.
  - Static initialization tables are lazily built; thread-safety assumptions depend on Mesa’s broader init model.
- **Study notes**
  - Understand upload flow ordering: PBO validate → per-slice map → `_mesa_texstore` conversion → unmap.
  - Depth/stencil “preserve other component” behavior is spec-sensitive and intentionally asymmetric.

---

### `sources/graphics/mesa/src/mesa/main/texstore.h`
- **Purpose**: Declares texstore API and the common `TEXSTORE_PARAMS` signature used across format-specific routines.
- **Important symbols/config**
  - `TEXSTORE_PARAMS` / `UNUSED_TEXSTORE_PARAMS` macros standardize function signatures.
  - Exposes upload helpers (`_mesa_texstore`, memcpy checks, subimage/compressed subimage stores).
  - `compressed_pixelstore` struct documents block-copy bookkeeping.
- **Dependencies**: format types, GL headers, texture image/pixelstore structures.
- **Integration role**: Shared ABI-like header across texstore implementation files and compression helpers.
- **Risks / edge cases**
  - Macro signature drift (`TEXSTORE_PARAMS` vs users) can silently break many call sites.
- **Study notes**
  - When adding new texstore helper functions, always keep `UNUSED_TEXSTORE_PARAMS` synchronized.

---

### `sources/graphics/mesa/src/mesa/main/texturebindless.c`
- **Purpose**: Implements ARB bindless texture/image handle creation, residency management, validation, and object lifetime coupling.
- **Important symbols/config**
  - Handle lookup/delete helpers over shared hash tables (`TextureHandles`, `ImageHandles`) guarded by `HandlesMutex`.
  - `get_texture_handle` / `get_image_handle`: uniqueness, creation via pipe callbacks, object immutability flagging.
  - `make_*_handle_resident`: per-context residency tables + backend residency calls + refcount pinning.
  - API entrypoints for `Get*Handle`, `Make*Resident`, `Is*Resident` (error and no_error variants).
  - Border-color validation (`is_sampler_border_color_valid`) enforces strict ARB allowed set.
- **Dependencies**
  - Shared/context hash tables and dynarrays.
  - Gallium pipe hooks (`create_*_handle`, `make_*_resident`, `delete_*_handle`).
  - Sampler/texture completeness and shader image format helpers.
- **Integration role**: Connects high-level bindless API semantics to backend handle objects while preserving cross-context/shared-object lifetime rules.
- **Risks / edge cases**
  - Concurrency correctness depends on consistent `HandlesMutex` coverage and per-context residency table usage.
  - Lifetime coupling is subtle: resident handles intentionally hold references to prevent premature deletion.
  - No-error variants skip validation and assume valid handles/objects.
- **Study notes**
  - Trace data ownership in three places: texture/sampler dynarrays, shared hash maps, context resident maps.

---

### `sources/graphics/mesa/src/mesa/main/texturebindless.h`
- **Purpose**: Internal lifecycle API for bindless handle infrastructure.
- **Important symbols/config**
  - Init/free for context resident maps and shared global maps.
  - Per-texture and per-sampler handle container init/delete APIs.
  - Helper to force non-residency before texture teardown.
- **Dependencies**: `gl_context`, shared state, texture/sampler object declarations.
- **Integration role**: Called from object/context creation/destruction paths to keep bindless bookkeeping consistent.
- **Risks / edge cases**
  - Missing init/free hookups in lifecycle paths would leak handles or leave stale residency.
- **Study notes**
  - Pairing discipline matters: every init call must have matching free/delete in teardown paths.

---

### `sources/graphics/mesa/src/mesa/main/textureview.c`
- **Purpose**: Implements ARB_texture_view object creation, compatibility checks, and immutable-view state setup.
- **Important symbols/config**
  - Large compatibility-class tables (`compatible_internal_formats` + conditional S3TC/ETC2/ASTC tables).
  - `_mesa_texture_view_lookup_view_class`, `_mesa_texture_view_compatible_format`.
  - `target_valid`: enforces allowed original-target → view-target mapping matrix.
  - `texture_view(...)`: core path validating level/layer ranges, dimensions, cube rules, then initializing view images and invoking `st_TextureView`.
  - `_mesa_set_texture_view_state`: shared helper also used by texstorage/multisample immutable creation.
- **Dependencies**
  - Texture format chooser, image/target helpers, dimension checks.
  - State tracker proxy test and `st_TextureView` backend hook.
- **Integration role**: Enables aliased reinterpretation of immutable storage across targets/formats while enforcing spec constraints.
- **Risks / edge cases**
  - Compatibility tables are easy to desync with evolving extension format sets.
  - Cube/cube-array layer semantics and clamping rules are complex and regression-prone.
  - View inherits storage assumptions; errors here can manifest as subtle sampling/render mismatches.
- **Study notes**
  - Separate “view-parameter clamping” from “user input validity” logic; both are used in checks.
  - Pay attention to how `MinLevel/MinLayer` are rebased relative to original texture view window.

---

### `sources/graphics/mesa/src/mesa/main/textureview.h`
- **Purpose**: Declares texture-view compatibility and immutable-state helper interfaces.
- **Important symbols/config**
  - `_mesa_texture_view_compatible_format`
  - `_mesa_texture_view_lookup_view_class`
  - `_mesa_set_texture_view_state`
- **Dependencies**: texture object/context types and GL enums.
- **Integration role**: Shared contract between texture-view code and immutable-storage creators.
- **Risks / edge cases**
  - If callers bypass these helpers, view/immutable metadata can diverge from spec.
- **Study notes**
  - This header is the minimal API surface for view-class and immutable bookkeeping reuse.

---

### `sources/graphics/mesa/src/mesa/main/transformfeedback.c`
- **Purpose**: Implements transform feedback object lifecycle, buffer binding, begin/end/pause/resume control, varying specification, and query APIs.
- **Important symbols/config**
  - Object lifecycle: `new_transform_feedback`, `delete_transform_feedback`, reference counting helper.
  - Context init/free: default object creation, hash-table management.
  - `_mesa_transform_feedback_is_using_program`: safety check for program-object usage by active XFB objects.
  - `begin_transform_feedback` / `end_transform_feedback`: mode validation, source program selection, target creation, CSO stream-output state wiring.
  - Buffer bind/validation helpers (`_mesa_validate_buffer_range_xfb`, `_mesa_bind_buffer_base_transform_feedback`, DSA variants).
  - `_mesa_compute_max_transform_feedback_vertices`: GLES overflow guard calculation.
  - `transform_feedback_varyings` + API wrappers: stores capture varying list for link-time use.
- **Dependencies**
  - Program/shader linkage metadata (`LinkedTransformFeedback`).
  - Buffer object refs and usage tracking.
  - Gallium CSO/pipe stream output targets.
- **Integration role**: Central state machine connecting GL transform feedback API semantics to Gallium stream-output resources and draw validation.
- **Risks / edge cases**
  - Active/paused state transitions are strict; missing checks can corrupt SO state.
  - Buffer size recomputation handles mutable buffer resizing; mistakes could allow overflow or premature clipping.
  - Program/source-stage coupling (VS/GS selection) impacts correctness for resume and active-object checks.
- **Study notes**
  - Follow state flags (`Active`, `Paused`, `EndedAnytime`) through all transitions.
  - Understand dual binding model: global binding point and indexed per-buffer bindings.

---

### `sources/graphics/mesa/src/mesa/main/transformfeedback.h`
- **Purpose**: Declares transform feedback APIs and inline helpers for binding/state checks.
- **Important symbols/config**
  - `_mesa_is_xfb_active_and_unpaused` inline guard used across API validation.
  - `_mesa_set_transform_feedback_binding` inline updates buffer refs, names, offsets, requested sizes, and usage history.
  - `_mesa_bind_buffer_range_xfb` inline convenience for generic + indexed binding update.
  - Public declarations for init/free, buffer-range validation, max-vertex calculation, object lookup/program-usage checks.
- **Dependencies**: buffer objects, `mtypes`, context state.
- **Integration role**: Common utility layer shared by transform feedback API implementation and other callers needing xfb binding primitives.
- **Risks / edge cases**
  - Inline helper changes affect many call paths; wrong updates can desync `BufferNames` vs referenced objects.
- **Study notes**
  - `RequestedSize == 0` has special semantics (“BindBufferBase-style full remaining range”); track this through queries and size computation.

