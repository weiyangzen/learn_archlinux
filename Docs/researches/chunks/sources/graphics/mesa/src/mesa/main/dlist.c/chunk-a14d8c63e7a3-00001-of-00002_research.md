## `sources/graphics/mesa/src/mesa/main/dlist.c` (chunk 1/2)

### Purpose
This chunk implements the **display-list compile path** in Mesa: most `save_*` entrypoints record GL commands into a compact instruction stream (`Node` array), and optionally execute immediately when `ctx->ExecuteFlag` is set (compile-and-execute mode).

### Important symbols and configuration
- `OpCode` enum: very large opcode table covering fixed-function, extensions, modern program/uniform APIs, DSA, transform feedback, compute, sync, etc.
- `Node` storage model:
  - `sizeof(Node) == 4` design keeps list memory compact.
  - Pointer/value packing helpers:
    - `save_pointer` / `get_pointer`
    - `ASSIGN_DOUBLE_TO_NODES`, `ASSIGN_UINT64_TO_NODES`, `ASSIGN_INT64_TO_NODES`
- Allocation and chaining:
  - `BLOCK_SIZE` (256 nodes) chunk allocator.
  - `dlist_alloc` emits `OPCODE_CONTINUE` when a block fills.
- Compile-time validity/flush control:
  - `ASSERT_OUTSIDE_SAVE_BEGIN_END*` macros
  - `SAVE_FLUSH_VERTICES(ctx)` guarding VBO save flushing.
- Lifecycle:
  - `make_list`, `_mesa_lookup_list`, `destroy_list`, `_mesa_delete_list`
  - `_mesa_delete_list` is opcode-aware and frees per-opcode heap payloads/resources.
- State caching optimization:
  - `invalidate_saved_current_state`
  - selective no-op elimination (`save_ShadeModel`, `save_Materialfv`).
- Data capture helpers:
  - `unpack_image` (handles PBO mapping/validation),
  - `memdup`, `copy_data`.

### Dependencies
- Mesa core/context/dispatch: `api_save.h`, `dispatch.h`, `api_exec_decl.h`, `enums.h`, `hash.h`, etc.
- VBO save path: `vbo/vbo_save.h`, `vbo_attrib_tmp.h`, `draw_validate.h`.
- State tracker / Gallium interactions: `st_cb_texture.h`, `st_cb_bitmap.h`, `st_sampler_view.h`, `pipe_resource_reference`.
- Buffer/PBO/image utilities: `pbo.h`, `pack.h`, `image.h`, `u_memory.h`.

### Integration role
- This file sits between GL API entrypoints and execution:
  - Records commands for later replay (`glCallList` path, likely in chunk 2).
  - Preserves immediate behavior when needed (`ctx->ExecuteFlag`).
  - Bridges legacy fixed-function and modern extensions in one display-list IR.
- It is tightly coupled with replay and delete logic: every opcode payload layout must match execution and cleanup code.

### Risks and notable observations
- **High maintenance coupling**: opcode definition, save layout, replay path, and delete free logic must stay perfectly synchronized.
- **Potential copy-size defects visible in this chunk** (worth validating in full file/tests):
  - `save_Uniform4iv` uses `count * 4 * sizeof(GLfloat)` for `GLint` data.
  - Several `save_ProgramUniform{2,3,4}{i64,ui64}vARB` copies use `count * 1 * sizeof(...)` despite vector widths >1.
  - `save_UniformSubroutinesuiv` copies `sizeof(GLuint) * 4 * count` (may be over-copy vs expected `count`).
- **Precision truncation by design** in many legacy save paths (`GLdouble -> GLfloat`).
- **Resource ownership complexity**: texture/bitmap/PBO/program-string payloads require exact free behavior in `_mesa_delete_list`.
- **Behavior gaps/quirks**:
  - Some execute calls are commented out or routed indirectly (`save_ColorMaski`, `save_ProvokingVertex`).

### Study notes
- Treat this module as a **bytecode compiler** for GL commands.
- When auditing bugs, inspect three places together per opcode:
  1. `save_*` encoder layout,
  2. replay decoder (likely in chunk 2),
  3. `_mesa_delete_list` cleanup case.
- The chunk ends mid-function (`save_MultiTexParameterfvEXT`), so DSA/multitexture coverage continues in chunk 2.
