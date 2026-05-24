# Research: sources/graphics/mesa/src/gallium/include/pipe/p_shader_tokens.h

Source group: `group-021216-3d61acd34ef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/include/pipe/p_context.h`

- **Purpose:** Defines `struct pipe_context`, the core per-context Gallium driver vtable for draw, state binding, resource transfer, synchronization, query, compute, video, and ML execution.
- **Important symbols/config:** `pipe_draw_func`, `draw_vbo`, `draw_vertex_state`, query APIs (`create_query`, `get_query_result*`), state object lifecycle callbacks (`create_*`/`bind_*`/`delete_*`), transfer/map APIs (`buffer_map`, `texture_map`), sync (`flush`, fence import/signal/sync), compute (`launch_grid`, `draw_mesh_tasks`), ML hooks (`ml_subgraph_*`), context flags/params via `set_context_param`.
- **Dependencies:** Pulls in `p_defines.h`, `p_video_enums.h`, format/debug/compiler utilities, and many forward-declared state/resource structs from `p_state.h`-adjacent interfaces.
- **Integration role:** This is the runtime contract that state trackers/frontends call; each Gallium driver fills this vtable at context creation (`pipe_screen::context_create`).
- **Risks:** Large optional interface surface (many nullable callbacks), strict call-order assumptions (e.g., `bind_vertex_elements_state` then `set_vertex_buffers`), synchronization hazards around map/barrier/flush usage, and ownership subtleties (`*_release` vs `*_destroy`).
- **Study notes:** Treat as the execution API layer; pair each callback with related capability gates in `pipe_caps` and flag enums in `p_defines.h`.

## `sources/graphics/mesa/src/gallium/include/pipe/p_defines.h`

- **Purpose:** Central enum/flag/capability definitions shared across Gallium (errors, resource binds/flags, barriers, context creation flags, query types, feature caps, limits).
- **Important symbols/config:** `enum pipe_map_flags`, `enum pipe_flush_flags`, `PIPE_CONTEXT_*`, `PIPE_BARRIER_*`, `PIPE_BIND_*`, `PIPE_RESOURCE_FLAG_*`, `enum pipe_query_type`, `union pipe_query_result`, `struct pipe_caps`, `struct pipe_shader_caps`, `struct pipe_compute_caps`, `struct pipe_mesh_caps`.
- **Dependencies:** Includes blend, compiler, shader enums, timing helpers; consumed by almost every Gallium header (`p_context.h`, `p_state.h`, `p_screen.h`).
- **Integration role:** Compile-time and runtime feature negotiation contract between frontends/state trackers and drivers.
- **Risks:** Flag misuse can cause subtle correctness/perf bugs (persistent/coherent mapping, barriers, context modes), and some numeric enums are effectively ABI-sensitive (explicit note around query types/virgl).
- **Study notes:** Read alongside `pipe_screen.caps` population and `pipe_context` callback semantics to understand which flags are hints vs hard requirements.

## `sources/graphics/mesa/src/gallium/include/pipe/p_screen.h`

- **Purpose:** Defines `struct pipe_screen`, the context-independent GPU/screen interface: capability exposure, context creation, resource allocation/import/export, fence/semaphore ops, and shader/compiler services.
- **Important symbols/config:** `context_create`, `is_format_supported`, `resource_create*`, `resource_from_handle`/`resource_get_handle`, `query_dmabuf_modifiers`, fence APIs (`fence_finish`, `fence_get_fd`), shader hooks (`finalize_nir`, shader compiler thread controls), separated memory/backing APIs (`resource_create_unbacked`, `allocate_memory`, `resource_bind_backing`).
- **Dependencies:** Uses `p_defines.h`, `p_video_enums.h`, format utilities, and many shared Gallium object types.
- **Integration role:** Factory/ownership boundary for contexts and resources; frontends query capabilities here first, then route work through `pipe_context`.
- **Risks:** External-handle ownership rules vary by function (FD retained vs transferred), export/import coherence requires correct flush behavior, and many callbacks are optional/null depending on driver backend.
- **Study notes:** Track lifecycle pairs (`create/destroy`, `allocate/free`, `map/unmap`) and cross-check with capability bits before use.

## `sources/graphics/mesa/src/gallium/include/pipe/p_shader_tokens.h`

- **Purpose:** Defines TGSI token binary format: token headers, declarations, operands, properties, and opcode enumeration.
- **Important symbols/config:** `struct tgsi_token`, `struct tgsi_declaration`, `struct tgsi_instruction`, `enum tgsi_opcode`, file/semantic enums (`TGSI_FILE_*`, `TGSI_SEMANTIC_*`), memory qualifiers and membar flags.
- **Dependencies:** Mostly self-contained token schema; referenced by `pipe_shader_state.tokens` in `p_state.h`.
- **Integration role:** Legacy/intermediate shader IR path used by TGSI-based drivers/tools and compatibility codepaths.
- **Risks:** Bitfield layout and enum numeric stability are critical for binary token parsing; parser/emitter must honor documented token ordering and optional trailing records.
- **Study notes:** Use the instruction layout comments as the parsing ground truth; compare with `PIPE_SHADER_IR_TGSI` handling in shader state creation.

## `sources/graphics/mesa/src/gallium/include/pipe/p_state.h`

- **Purpose:** Defines Gallium pipeline/resource state structs: rasterizer/depth/blend/sampler state, resources/views, draw/blit/compute descriptors, and ML graph/tensor operation types.
- **Important symbols/config:** limits (`PIPE_MAX_*`), `struct pipe_shader_state`, `pipe_resource`, `pipe_sampler_view`, `pipe_image_view`, `pipe_draw_info`, `pipe_blit_info`, `pipe_grid_info`, plus ML types (`pipe_tensor`, `pipe_ml_operation`, `pipe_ml_device`).
- **Dependencies:** Builds on `p_defines.h` enums/flags, format and box utilities, TGSI/NIR shader representations.
- **Integration role:** Data model passed into `pipe_context`/`pipe_screen` callbacks; effectively the payload types for all Gallium operations.
- **Risks:** Packing/bitfield assumptions (including explicit 1-byte primitive mode expectations for draw merging), ownership/refcount subtleties, and cross-API semantic mismatches (sample counts, layer ranges, access flags).
- **Study notes:** Follow comments on ownership transfer (notably NIR in `pipe_shader_state`) and immutable assumptions for `pipe_vertex_state` fast paths.

## `sources/graphics/mesa/src/gallium/include/pipe/p_video_codec.h`

- **Purpose:** Defines Gallium video codec and video buffer interfaces for decode, encode, post-process, feedback, and fence-based async coordination.
- **Important symbols/config:** `struct pipe_video_codec` methods (`begin_frame`, `decode_bitstream`, `encode_bitstream`, `encode_bitstream_sliced`, `get_feedback`, `fence_wait`), and `struct pipe_video_buffer` plane/resource/view accessors.
- **Dependencies:** Includes `p_video_state.h`; relies on shared Gallium resource/fence/context types.
- **Integration role:** Video frontends create codec/buffer objects via `pipe_context` and drive per-frame decode/encode through this vtable.
- **Risks:** Async sliced encode path is complex (multiple fences + metadata timing), flush requirements before frontend reuse are explicit, and feedback object lifetime coupling must be handled carefully.
- **Study notes:** Distinguish full-frame completion (`out_fence`) from slice completion fences; verify capability support before using sliced notifications or metadata variants.

## `sources/graphics/mesa/src/gallium/include/pipe/p_video_enums.h`

- **Purpose:** Enumerates video formats/profiles/entrypoints, codec capabilities, and encode/VPP-related feature bitmasks.
- **Important symbols/config:** `enum pipe_video_profile`, `enum pipe_video_cap`, `enum pipe_video_entrypoint`, slice/intra-refresh enums, feedback metadata flags/types, AV1-specific encode feature enums, VPP color/orientation enums.
- **Dependencies:** Shared by video screen/query APIs and codec descriptors.
- **Integration role:** Capability negotiation vocabulary for `get_video_param` and codec configuration paths.
- **Risks:** Dense mixed semantics in `PIPE_VIDEO_CAP_*` (boolean, limits, bitmasks) can be misread; sparse/non-sequential enum values imply compatibility sensitivity.
- **Study notes:** For each queried cap, confirm expected interpretation type and applicable codec/profile/entrypoint combination before use.

