# Research: sources/graphics/mesa/src/mesa/main/glthread_draw_unroll.c

Source group: `group-021613-bb46d36b775f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/main/glthread.h`
- **Purpose:** Central GLThread ABI/state header: queue sizing constants, tracked client/VAO/matrix/pixelstore state, and cross-file function declarations.
- **Important symbols/config:** `MARSHAL_MAX_CMD_BUFFER_SIZE` (8 KiB), `MARSHAL_MAX_CMD_SIZE`, `MARSHAL_MAX_BATCHES` (8), `glthread_state`, `glthread_batch`, `glthread_vao`, `union gl_vertex_format_user`, `MESA_PACK_VFORMAT`.
- **Dependencies:** `util/u_queue.h`, `shader_enums.h`, `main/hash.h`, `main/config.h`, `util/glheader.h`; many marshal/unmarshal C files consume these structures.
- **Integration role:** Defines the in-memory contract between marshal-side wrappers and worker-thread unmarshal execution; also hosts glthread-side shadow state used to avoid syncs for selected queries/calls.
- **Risks:** Tight packed fields (`GLenum16`, bitfields) rely on clamping/encoding discipline; stale shadow state can cause wrong fast-path behavior; queue sizes are performance-sensitive.
- **Study notes:** Start from `glthread_state` fields and map each to updater functions in `glthread_marshal.h`/`glthread_varray.c`/`glthread_bufferobj.c`.

### `sources/graphics/mesa/src/mesa/main/glthread_bufferobj.c`
- **Purpose:** GLThread marshalling for buffer object operations plus upload-buffer management for async data staging.
- **Important symbols/config:** `new_upload_buffer`, `_mesa_glthread_upload`, `_mesa_glthread_release_upload_buffer`, merged marshallers for `BufferData`/`BufferSubData`, `AllowGLThreadBufferSubDataOpt`.
- **Dependencies:** `main/bufferobj.h`, `dispatch.h`, `glthread_marshal.h`; uses internal commands like `InternalBufferSubDataCopyMESA`.
- **Integration role:** Supplies shared upload path used by draw marshalling and optimized BufferSubData; keeps shadow bindings (`CurrentArrayBufferName`, etc.) coherent via `_mesa_glthread_BindBuffer`.
- **Risks:** Manual refcount pre-increment optimization is delicate; async release path assumes deferred safe destruction; command-size limits force sync fallback for large payloads.
- **Study notes:** Follow `_mesa_glthread_upload` callers in draw/pixels paths to understand lifetime and error propagation (`GL_OUT_OF_MEMORY` marshal-side).

### `sources/graphics/mesa/src/mesa/main/glthread_draw.c`
- **Purpose:** Main draw-call marshalling layer; uploads user vertex/index data so draws can execute asynchronously on worker thread.
- **Important symbols/config:** `draw_arrays`, `draw_elements`, `upload_vertices`, `upload_indices`, packed commands (`DrawElementsPacked`, `DrawElementsUserBufPacked`), indirect-lowering helpers, `should_convert_to_begin_end`.
- **Dependencies:** `varray.h`, `api_exec_decl.h`, `glthread_marshal.h`, `dispatch.h`; uses VBO min/max helpers and GLThread VAO shadow state.
- **Integration role:** Core throughput path for GLThread in compat contexts; decides among pure async enqueue, async-with-upload, lowering to direct draws, or immediate sync fallback.
- **Risks:** Many fast/error branches; pointer/count truncation in packed variants must stay guarded; index-bound calculation can force sync; user-pointer/VBO tracking correctness is critical.
- **Study notes:** Trace one path end-to-end: `_mesa_marshal_DrawElements` -> `draw_elements` branch selection -> command struct -> `_mesa_unmarshal_*`.

### `sources/graphics/mesa/src/mesa/main/glthread_draw_unroll.c`
- **Purpose:** Pathological-case fallback that lowers indexed draws into `glBegin/glEnd` plus per-vertex attribute marshalling.
- **Important symbols/config:** Large `VertexAttrib*` wrapper tables (`legacy_*`, `generic_*`), `get_legacy_func`, `get_generic_func`, `_mesa_glthread_UnrollDrawElements`.
- **Dependencies:** `glthread_marshal.h`, `vbo/vbo_util.h`, `util/half_float.h`, current VAO shadow format metadata.
- **Integration role:** Invoked from draw marshalling when index range is huge relative to useful vertices and pure upload would be too expensive.
- **Risks:** Heavy macro-generated surface area; table indexing by packed type bits can fail if format packing assumptions drift; only valid under strict preconditions (no VBOs/instancing/restart).
- **Study notes:** Verify format-to-function mapping against `MESA_PACK_VFORMAT` semantics in `glthread.h`.

### `sources/graphics/mesa/src/mesa/main/glthread_get.c`
- **Purpose:** Non-sync fast path for selected `glGetIntegerv` pnames using GLThread shadow state.
- **Important symbols/config:** `_mesa_marshal_GetIntegerv` switch table for bindings, matrix stack depth, array enables, current program/framebuffers.
- **Dependencies:** `glthread_marshal.h`, `dispatch.h`, `ctx->GLThread` tracked fields.
- **Integration role:** Avoids queue flush for common integer queries when shadow state is authoritative.
- **Risks:** Coverage is partial; unknown pnames or begin/end state force sync; correctness depends on every relevant state mutation being mirrored in GLThread trackers.
- **Study notes:** Compare this switch with updater helpers in `glthread_marshal.h` and `glthread_varray.c`.

### `sources/graphics/mesa/src/mesa/main/glthread_list.c`
- **Purpose:** Display-list call marshalling with command coalescing.
- **Important symbols/config:** `marshal_cmd_CallList` variable-size payload, `_mesa_marshal_CallList` appends multiple lists into one command when contiguous.
- **Dependencies:** `glthread_marshal.h`, `dispatch.h`; interacts with `LastCallList` in `glthread_state`.
- **Integration role:** Reduces command overhead for frequent sequential `glCallList` usage.
- **Risks:** In-place growth logic depends on precise queue-tail checks and slot accounting.
- **Study notes:** Pair with `_mesa_glthread_CallList/CallLists` inline execution helpers in `glthread_marshal.h`.

### `sources/graphics/mesa/src/mesa/main/glthread_marshal.h`
- **Purpose:** Shared marshalling infrastructure: command base/types, allocation helper, decode helpers, and many inline shadow-state updaters.
- **Important symbols/config:** `GLpacked16i`, `GLclamped16i`, `_mesa_glthread_allocate_command`, `_mesa_glthread_call_is_last`, fence helpers (`_fence_call/_wait_for_call`), inline state mutators (`Enable/Disable`, matrix, list, framebuffer).
- **Dependencies:** `glthread.h`, `context.h`, generated `marshal_generated.h`, matrix/constants headers.
- **Integration role:** Glue between generated marshal code and handwritten GLThread logic; central place where “can avoid sync” state tracking is maintained.
- **Risks:** Inline state emulation must stay behaviorally aligned with real GL execution; many enum-to-count helpers are hard-coded and extension-sensitive.
- **Study notes:** Treat this as the “policy” header for when GLThread can stay async vs must flush/wait.

### `sources/graphics/mesa/src/mesa/main/glthread_pixels.c`
- **Purpose:** GLThread marshalling for legacy pixel ops (`Bitmap`, `DrawPixels`) with small-data copy optimization.
- **Important symbols/config:** `MAX_BITMAP_BYTE_SIZE`/`MAX_DRAWPIX_BYTE_SIZE` (4096), use of `_mesa_image_row_stride` with `ctx->GLThread.Unpack`.
- **Dependencies:** `glthread_marshal.h`, `dispatch.h`, `main/image.h`.
- **Integration role:** Enables async pixel commands when using PBOs or small client-memory payloads; otherwise synchronizes and calls driver directly.
- **Risks:** Size/stride calculations must match unpack state exactly; negative stride (`Unpack.Invert`) path intentionally falls back to sync for `DrawPixels`.
- **Study notes:** Cross-check with `image.c` row-stride/offset behavior for packing correctness.

### `sources/graphics/mesa/src/mesa/main/glthread_shaderobj.c`
- **Purpose:** Synchronization strategy for shader-program queries that can otherwise be thread-safe.
- **Important symbols/config:** `_mesa_glthread_ProgramChanged`, `LastProgramChangeBatch` fencing, `wait_for_glLinkProgram`, async-safe `GetActiveUniform`/`GetUniformLocation` impl calls.
- **Dependencies:** `dispatch.h`, `uniforms.h`, `api_exec_decl.h`, glthread fence helpers from `glthread_marshal.h`.
- **Integration role:** Avoids full queue flush for uniform queries by waiting only on relevant program-mutating calls.
- **Risks:** Correctness hinges on accurately fencing all relevant program changes (`Link/Delete` paths).
- **Study notes:** Follow where `_mesa_glthread_ProgramChanged` is invoked in program-object command handlers.

### `sources/graphics/mesa/src/mesa/main/glthread_varray.c`
- **Purpose:** GLThread-local VAO/client-array shadow implementation (minimal subset needed for async draw marshalling).
- **Important symbols/config:** `_mesa_glthread_reset_vao`, `ClientState`, `AttribPointer/Format/Binding`, `VertexBuffer*`, divisor tracking, `UserPointerMask/BufferEnabled/BufferInterleaved/NonZeroDivisorMask`.
- **Dependencies:** `main/hash.h` for VAO map, `varray.h`, `glformats.h`, `context.h`.
- **Integration role:** Provides authoritative marshal-side view of array bindings so draw code can decide what user memory to upload.
- **Risks:** Alias rule (`GENERIC0` supersedes `POS`) and interleaved binding accounting are easy regression points; push/pop client attrib restore logic must handle deleted VAOs.
- **Study notes:** Study `enable_buffer/disable_buffer` plus mask derivation consumed by `get_user_buffer_mask` in `glthread_draw.c`.

### `sources/graphics/mesa/src/mesa/main/hash.c`
- **Purpose:** Mesa object-ID table backend (sparse array + ID allocator), replacing traditional hash buckets.
- **Important symbols/config:** `_mesa_InitHashTable`, `_mesa_HashInsert/Remove/Walk`, `*_Locked` variants, `_mesa_HashFindFreeKeyBlock/Keys`.
- **Dependencies:** `util/sparse_array`, `util/u_idalloc`, `simple_mtx`; used widely including GLThread VAO tracking.
- **Integration role:** Thread-safe core container for GL object namespaces with O(1)-style sparse-array lookup semantics.
- **Risks:** Caller-managed object lifetime (table stores raw pointers); key `0` reserved invariant must hold.
- **Study notes:** Locking API is explicit; audit callers for correct locked/unlocked variant usage.

### `sources/graphics/mesa/src/mesa/main/hash.h`
- **Purpose:** Public interface and inline helpers for Mesa hash/id table abstraction.
- **Important symbols/config:** `_mesa_HashTable` struct, mutex helpers, lookup helpers (`_Lookup`, `_LookupLocked`, `_LookupMaybeLocked`).
- **Dependencies:** `simple_mtx`, `sparse_array`, `u_idalloc`, GL typedefs.
- **Integration role:** Defines concurrency contract used by `hash.c` and all object managers.
- **Risks:** Misuse of locked APIs can race; inline `assert(key)` enforces nonzero keys only in debug-style builds.
- **Study notes:** Pair each inline helper with its non-inline implementation in `hash.c` to understand expected lock ownership.

### `sources/graphics/mesa/src/mesa/main/hint.c`
- **Purpose:** Implements `glHint` state validation/update and `glMaxShaderCompilerThreadsKHR`.
- **Important symbols/config:** `_mesa_Hint` target/profile checks, `FLUSH_VERTICES(..._NEW_HINT...)`, `ctx->Hint.*` fields, pipe-screen callback for compiler threads.
- **Dependencies:** context/enums/mtypes, `api_exec_decl.h`, Gallium `pipe/p_screen.h`.
- **Integration role:** Standard core state management, not GLThread-specific; participates in dirty-state propagation via flush flags.
- **Risks:** Target availability differs by profile/extension; incorrect gating would create spec mismatches.
- **Study notes:** Compare target checks with profile helpers (`_mesa_is_desktop_gl*`, `_mesa_is_gles1`).

### `sources/graphics/mesa/src/mesa/main/hint.h`
- **Purpose:** Minimal header for hint-state initialization.
- **Important symbols/config:** `_mesa_init_hint(struct gl_context *ctx)`.
- **Dependencies:** `util/glheader.h`, forward `gl_context`.
- **Integration role:** Init hook used during context setup.
- **Risks:** None substantial; tiny API surface.
- **Study notes:** Read alongside `_mesa_init_hint` defaults in `hint.c`.

### `sources/graphics/mesa/src/mesa/main/image.c`
- **Purpose:** Core pixel/image utility routines: address/offset computation, row/image stride, clipping helpers, byte swapping, bitmap expansion.
- **Important symbols/config:** `_mesa_image_offset/address*`, `_mesa_image_row_stride`, `_mesa_clip_*` family, `_mesa_swap_bytes_2d_image`, handling of `gl_pixelstore_attrib` fields (`Alignment`, `RowLength`, `Skip*`, `Invert`, `LsbFirst`).
- **Dependencies:** `glformats.h`, `mtypes.h`, `macros.h`, framebuffer/renderbuffer context data.
- **Integration role:** Shared substrate for many pixel-transfer paths; directly used by GLThread pixel marshalling size/stride decisions.
- **Risks:** Subtle math around negative stride/invert and clipping transformations; correctness is sensitive to packing rules and type/format validation done upstream.
- **Study notes:** For GLThread focus, prioritize `_mesa_image_row_stride` and bitmap address logic since they gate async copy eligibility.

