# Research: sources/graphics/mesa/src/mesa/main/performance_monitor.h

Source group: `group-021615-d2a24dc56bb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/mtypes.h`
- **Purpose:** Central type/state definition header for core Mesa `gl_context` and almost all OpenGL state groups.
- **Important symbols/configuration:**  
  `struct gl_context`, `struct gl_shared_state`, `struct gl_multisample_attrib`, `struct gl_pixel_attrib`, `struct gl_texture_object`, `struct gl_buffer_object`, `struct gl_framebuffer`, `struct gl_query_state`, `struct gl_perf_monitor_state`, `_NEW_*` state-dirty bitmask flags, `IMAGE_*` transfer flags, many GL extension-specific fields.
- **Dependencies:** Pulls in Gallium (`pipe/p_state.h`), state tracker (`st_atom.h`), shader/compiler enums, VBO, threading primitives, util hash/set/dynarray, GL API headers.
- **Integration role:** Acts as the ABI contract between core Mesa subsystems (`main/*`), frontend API dispatch, and Gallium state tracker/driver backends.
- **Risks:** Very high coupling; field/layout assumptions are pervasive. Derived fields prefixed `_` must stay coherent with update paths. Threading fields (`Mutex`, `validate_mutex`, shared hash tables) require strict lock discipline.
- **Study notes:** Read alongside `context.c`, state update code, and object modules (`bufferobj`, `texobj`, `fbobject`) to map who owns/upgrades each subgroup.

## `sources/graphics/mesa/src/mesa/main/multisample.c`
- **Purpose:** Implements multisample-related GL entrypoints/state logic and sample-count validation helpers.
- **Important symbols/configuration:**  
  `_mesa_SampleCoverage`, `_mesa_SampleMaski`, `_mesa_MinSampleShading`, `_mesa_GetMultisamplefv`, `_mesa_check_sample_count`, `_mesa_check_storage_sample_count`, `_mesa_GetProgrammableSampleCaps`, `ctx->Multisample.*`, `ST_NEW_SAMPLE_STATE`, `ST_NEW_BLEND`.
- **Dependencies:** `mtypes.h` context state, framebuffer geometry helpers, state tracker validation (`st_validate_state`), Gallium `pipe->get_sample_position`, extension checks.
- **Integration role:** Bridges GL API calls to state-dirty flags and backend sample capabilities; enforces extension/version-specific error semantics.
- **Risks:** Spec-conditional behavior is dense (ARB/OES/AMD/ES version branches). Easy regression area for error codes (`INVALID_OPERATION` vs `INVALID_VALUE`) and flipped-Y sample positions on FBOs.
- **Study notes:** Cross-check with extension specs and framebuffer sample fields (`Visual.samples`, programmable sample location table).

## `sources/graphics/mesa/src/mesa/main/multisample.h`
- **Purpose:** Public declarations for multisample initialization/capability/sample-count validation utilities.
- **Important symbols/configuration:**  
  `_mesa_init_multisample`, `_mesa_check_sample_count`, `_mesa_check_storage_sample_count`, `_mesa_GetProgrammableSampleCaps`.
- **Dependencies:** `gl_context`, `gl_framebuffer`, GL types.
- **Integration role:** Shared API between core multisample logic and other modules that validate renderbuffer/texture sample parameters.
- **Risks:** Minimal; correctness depends on `.c` implementation and callers using correct `target/internalFormat`.
- **Study notes:** Treat as contract surface; behavior details live in `multisample.c`.

## `sources/graphics/mesa/src/mesa/main/objectlabel.c`
- **Purpose:** Implements KHR_debug/EXT_debug_label object labeling and retrieval.
- **Important symbols/configuration:**  
  `_mesa_ObjectLabel`, `_mesa_GetObjectLabel`, `_mesa_LabelObjectEXT`, `_mesa_ObjectPtrLabel`, `get_label_pointer`, `set_label`, `copy_label`, per-object `Label` fields.
- **Dependencies:** Object lookup modules (`bufferobj`, `arrayobj`, `texobj`, `fbobject`, `queryobj`, etc.), sync object refcount APIs, Gallium `screen->set_resource_label`.
- **Integration role:** Maintains user-visible debug labels in Mesa objects and propagates labels down to driver resources (`pipe_resource`) where possible.
- **Risks:** Identifier-specific validity rules vary by API path (EXT vs KHR/core). Label length handling has multiple branches (`ext_length` semantics). Must avoid stale pointers when replacing labels.
- **Study notes:** Useful for debugging tooling; review per-identifier lookup constraints (e.g., texture must have `Target`, TFO must be `EverBound`).

## `sources/graphics/mesa/src/mesa/main/pack.c`
- **Purpose:** Pixel/image packing and unpacking utilities (bitmap, stencil, depth, depth-stencil, color-index conversions).
- **Important symbols/configuration:**  
  `_mesa_unpack_image`, `_mesa_pack_bitmap`, `_mesa_unpack_stencil_span`, `_mesa_pack_stencil_span`, `_mesa_unpack_depth_span`, `_mesa_pack_depth_span`, `_mesa_pack_depth_stencil_span`, `_mesa_unpack_*_depth_stencil_row`, transfer flags (`IMAGE_*`), pixelstore flags (`SwapBytes`, `LsbFirst`, skips).
- **Dependencies:** Pixel transfer ops (`pixeltransfer.h`), format helpers (`glformats`, `format_pack/unpack`, util format descriptions), `mtypes` pixel state.
- **Integration role:** Core data-path utility used by texture upload/download, readpixels, display list capture, and format conversion stages.
- **Risks:** Bit-level and endianness-heavy code; high chance of subtle off-by-one or type-width mistakes. Notable complexity around packed depth/stencil representations and integer luminance conversions.
- **Study notes:** Start with fast paths vs general paths, then track where conversion clamps/scales/biases are applied to avoid double-application bugs.

## `sources/graphics/mesa/src/mesa/main/pack.h`
- **Purpose:** Declarations for pack/unpack helper API used across `main/`.
- **Important symbols/configuration:** Function prototypes matching bitmap/stencil/depth/image/color-index/luminance conversions.
- **Dependencies:** `gl_context`, `gl_pixelstore_attrib`, GL scalar/vector types.
- **Integration role:** Shared interface boundary for pixel transfer logic.
- **Risks:** Low directly; mismatched assumptions between callers and implementations (types, ownership of returned buffers) are the main hazard.
- **Study notes:** Pay attention to which functions allocate memory and require caller `free`.

## `sources/graphics/mesa/src/mesa/main/pbo.c`
- **Purpose:** Validation and mapping helpers for Pixel Buffer Object source/destination accesses.
- **Important symbols/configuration:**  
  `_mesa_validate_pbo_access`, `_mesa_map_validate_pbo_source`, `_mesa_map_validate_pbo_dest`, `_mesa_validate_pbo_teximage`, `_mesa_validate_pbo_compressed_teximage`, unmap counterparts.
- **Dependencies:** Buffer-object mapping APIs, pixelstore image offset/address helpers, packed type sizing, mapped-buffer legality checks.
- **Integration role:** Central guardrail for all PBO-backed pixel/texture transfer paths; converts user pointer-or-offset semantics into safe mapped CPU pointers.
- **Risks:** Integer overflow/wrap checks are critical; relies on `uintptr_t` math and image offset helpers. Map/unmap pairing must be strictly respected to avoid leaks or invalid mappings.
- **Study notes:** Understand dual mode (`BufferObj` present vs absent) and error message pathways (`INVALID_OPERATION` bounds/mapped violations).

## `sources/graphics/mesa/src/mesa/main/pbo.h`
- **Purpose:** Public PBO validation/mapping API declarations.
- **Important symbols/configuration:** Source/dest validate+map/unmap functions and compressed/uncompressed validation helpers.
- **Dependencies:** `gl_context`, `gl_pixelstore_attrib`.
- **Integration role:** Used by texture/pixel command implementations to centralize PBO safety and mapping behavior.
- **Risks:** Low in header; correctness depends on consistent call pairing and dimension/type arguments by callers.
- **Study notes:** Prefer `map_validate_*` wrappers where possible to avoid duplicated error logic.

## `sources/graphics/mesa/src/mesa/main/performance_monitor.c`
- **Purpose:** Core implementation of `AMD_performance_monitor` over Gallium driver queries (including batch query handling).
- **Important symbols/configuration:**  
  `_mesa_init_performance_monitors`, `init_groups`, `new_performance_monitor`, `begin/end/reset_perf_monitor`, `is_perf_monitor_result_available`, `_mesa_GetPerfMonitor*AMD` entrypoints, `_mesa_perf_monitor_counter_size`.  
  Uses `gl_perf_monitor_state/object/group/counter` from `mtypes.h`.
- **Dependencies:** Hash table infra, bitsets, ralloc, state tracker flush (`st_flush_bitmap_cache`), Gallium query APIs (`create_query`, `create_batch_query`, `get_driver_query_*`).
- **Integration role:** Discovers driver-exposed counters/groups, tracks active counter sets per monitor object, runs/collects query sessions, marshals results into extension-defined output format.
- **Risks:** Lifecycle complexity (active/ended/reset states), partial failure cleanup paths, and batch/non-batch mixed query handling. Threading assumptions are implicit; monitor objects are context-owned via hash table.
- **Study notes:** Follow monitor lifecycle transitions (`Gen` → `SelectCounters` → `Begin` → `End` → `GetData`) and the invalidation behavior after `SelectPerfMonitorCountersAMD`.

## `sources/graphics/mesa/src/mesa/main/performance_monitor.h`
- **Purpose:** Public declarations for performance monitor init/free and counter-size helper.
- **Important symbols/configuration:**  
  `_mesa_init_performance_monitors`, `_mesa_free_performance_monitors`, `_mesa_perf_monitor_counter_size`, `_mesa_free_perfomance_monitor_groups`.
- **Dependencies:** `gl_context`, `gl_perf_monitor_counter` type visibility via included headers in users.
- **Integration role:** API boundary used by context setup/teardown and monitor query code.
- **Risks:** Very low; typo in function name (`perfomance`) is legacy API naming baggage and must remain consistent.
- **Study notes:** Pair group free and monitor free in context teardown order.

