# Research: sources/graphics/mesa/src/mesa/main/get_hash_params.py

Source group: `group-021612-a13af3e116dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/main/get_hash_params.py`
- **Purpose:** Data-driven descriptor for Mesa’s `glGet*` state query table generation (hash/dispatch metadata by API profile).
- **Important symbols/config:** `descriptor` list of API-scoped blocks; each param entry maps GL enum name to access spec like `CONTEXT_*`, `BUFFER_*`, `ARRAY_*`, `LOC_CUSTOM`, `CAPS_*`, `CONST(...)`, plus extension/version guards (`extra_*`).
- **Dependencies:** Tightly coupled to `struct gl_context` / related structs via field names and `offsetof(...)`; coupled to enum/token definitions and extension predicates used by generated C.
- **Integration role:** Central schema layer for query behavior consistency across GL/GLES/GL core; drives what `glGet` accepts and how values are read/typed.
- **Risks:** Field/offset drift if context structs change; wrong `extra_*` guard can expose invalid enums or hide valid ones; duplicated tokens across API blocks can cause subtle behavior mismatch.
- **Study notes:** Track the meaning of each accessor macro and `TYPE_*`; verify how this file is consumed by codegen and where generated tables are used in `get.c`/query paths.

### `sources/graphics/mesa/src/mesa/main/getstring.c`
- **Purpose:** Implements string/pointer/error query entrypoints: `_mesa_GetString`, `_mesa_GetStringi`, pointer queries, and `_mesa_GetError`.
- **Important symbols/config:** `shading_language_version`; GL vs GLES branching; `ctx->Const.{VendorOverride,RendererOverride}`; `screen->get_vendor/get_name`; extension-string lazy build; SPIR-V extension string path; no-error behavior in `_mesa_GetError`.
- **Dependencies:** `gl_context`, extension/version helpers, Gallium `pipe_screen`, debug output state (`_mesa_get_debug_state_ptr`), shader/extension query helpers.
- **Integration role:** User-visible identity/version/capability strings and pointer state introspection; enforces API-specific enum validity and error codes.
- **Risks:** API/version gate mistakes are spec-visible regressions; returning pointers to transient/incorrect storage can break apps; `glGetStringi` index checks must stay strict.
- **Study notes:** Compare behavior with GL core vs compatibility vs GLES requirements, especially `GL_EXTENSIONS` and `GL_SHADING_LANGUAGE_VERSION` handling.

### `sources/graphics/mesa/src/mesa/main/glconfig.h`
- **Purpose:** Defines framebuffer/visual configuration struct `gl_config`.
- **Important symbols/config:** `color_format/zs_format/accum_format` (`pipe_format`), color/depth/stencil bit sizes/masks/shifts, buffering flags, multisample `samples`, `sRGBCapable`, `floatMode`.
- **Dependencies:** Gallium `u_format.h`, GL types.
- **Integration role:** Shared config object describing drawable/renderbuffer capabilities and format properties consumed across context/FB setup and queries.
- **Risks:** Internal consistency issues between `pipe_format` fields and explicit bitfields; comments indicate historical ABI/size constraints (int-sized fields expected by some code).
- **Study notes:** Follow where `gl_config` is populated from driver visuals and where query paths read it (e.g., `BUFFER_INT(Visual.*)` users).

### `sources/graphics/mesa/src/mesa/main/glformats.c`
- **Purpose:** Core format/type utility and validation layer for pixel/texture/internalformat logic across GL and GLES.
- **Important symbols/config:**  
  - Component mapping table (`mappings`, `get_map_idx`, `_mesa_compute_component_mapping`).  
  - Format/type classifiers (`_mesa_is_*`, `_mesa_components_in_format`, `_mesa_bytes_per_pixel`).  
  - Compression/sRGB/ASTC/ETC2 checks.  
  - Validation engines: `_mesa_error_check_format_and_type`, `_mesa_es_error_check_format_and_type`, `_mesa_gles_error_check_format_and_type`, `_mesa_gles_check_internalformat`.  
  - Base/internal conversions: `_mesa_base_tex_format`, `_mesa_get_nongeneric_internalformat`, `_mesa_get_linear_internalformat`.  
  - GL format+type to Mesa format mapping: `_mesa_format_from_format_and_type`, `_mesa_tex_format_from_format_and_type`.
- **Dependencies:** `gl_context` feature/extension predicates, Mesa format system (`mesa_format`, array-format packing), enum tables, compressed-format helpers, NIR/driver-facing format consumers indirectly.
- **Integration role:** Canonical source for accepting/rejecting API format/type combos and translating GL enums into Mesa internal representations used by uploads, readbacks, and texture/renderbuffer paths.
- **Risks:** High regression surface from duplicated switch logic and extension-conditional branches; small spec interpretation mistakes change error type (`INVALID_ENUM` vs `INVALID_OPERATION`); unsupported pair reaches `UNREACHABLE`.
- **Study notes:** Build a matrix for GL vs GLES validation differences; focus on unsized-to-effective internalformat resolution and integer/packed-format corner cases.

### `sources/graphics/mesa/src/mesa/main/glformats.h`
- **Purpose:** Public header for `glformats.c` utilities.
- **Important symbols/config:** Prototypes for all format/type classification, conversion, validation, and ES3 capability helpers.
- **Dependencies:** `gl_context` forward declaration, GL headers, shared ABI with many Mesa main/driver components.
- **Integration role:** Contract boundary; callers depend on these helpers for consistent format policy.
- **Risks:** Prototype drift vs implementation can silently break builds/behavior; broad surface means changes ripple widely.
- **Study notes:** Use as index for navigating format-related call graph throughout Mesa main/state tracker.

### `sources/graphics/mesa/src/mesa/main/glspirv.c`
- **Purpose:** SPIR-V shader object lifecycle, specialization, link-stage wiring, and SPIR-V→NIR translation.
- **Important symbols/config:**  
  - Refcount helpers: `_mesa_spirv_module_reference`, `_mesa_shader_spirv_data_reference`.  
  - Binary ingestion: `_mesa_spirv_shader_binary` (basic validity checks, stores module, clears GLSL source/IR).  
  - Link setup: `_mesa_spirv_link_shaders` (one shader per stage, stage pairing checks, compute exclusivity).  
  - Lowering: `_mesa_spirv_to_nir` (capabilities fill, specialization constants, NIR passes).  
  - API entrypoint: `_mesa_SpecializeShaderARB` (entry point/spec constant validation and persistence).
- **Dependencies:** `gl_context`, shader/program objects, NIR/SPIR-V frontend (`spirv_to_nir`, verification helpers), atomic ops, driver `NewProgram`, Gallium subgroup caps.
- **Integration role:** Bridges OpenGL SPIR-V API (`ShaderBinary`/`SpecializeShaderARB`) into Mesa’s normal linked-shader and NIR compiler pipeline.
- **Risks:** Ownership/refcount mistakes can leak/use-after-free; specialization validation must match spec error conditions; assumptions like one SPIR-V shader per stage are policy-sensitive.
- **Study notes:** Track object lifetime across shader compile/link/delete; inspect driver `LinkShader` expectations since this file defers “real” linking.

### `sources/graphics/mesa/src/mesa/main/glspirv.h`
- **Purpose:** Declares SPIR-V data structures and APIs used by Mesa shader pipeline.
- **Important symbols/config:** `gl_spirv_module` (refcounted raw binary), `gl_shader_spirv_data` (module ref + entry point + specialization arrays), and function declarations for reference mgmt/binary/link/NIR conversion.
- **Dependencies:** NIR types, GL types, shader/program/context forward declarations.
- **Integration role:** Shared interface between shader object management, linker, and compilation backends.
- **Risks:** Struct layout/ownership assumptions must stay aligned with `glspirv.c`; refcount field types differ (`unsigned` vs `GLint`) and require disciplined atomic use.
- **Study notes:** Useful for quickly understanding SPIR-V state attached to `gl_shader` and `gl_linked_shader`.

### `sources/graphics/mesa/src/mesa/main/glthread.c`
- **Purpose:** Implements Mesa `glthread` command marshalling/unmarshalling pipeline to offload GL API execution to a worker thread.
- **Important symbols/config:**  
  - Batch execution: `glthread_unmarshal_batch`, `_mesa_glthread_flush_batch`, `_mesa_glthread_finish`.  
  - Adaptive global locking heuristic: `glthread_update_global_locking` with `NoLockDuration`/context-switch timing.  
  - Initialization/teardown: `_mesa_glthread_init`, `_mesa_glthread_destroy`, dispatch table setup.  
  - Runtime toggles: `_mesa_glthread_enable/_disable`; pixelstore shadow update `_mesa_glthread_PixelStorei`.  
  - Thread scheduling policy hooks (`util_thread_sched_*`, `PIPE_CONTEXT_PARAM_UPDATE_THREAD_SCHEDULING`).
- **Dependencies:** `gl_context` shared state locks, marshal dispatch tables, util queue/fences/atomics/thread APIs, state tracker background context, Gallium pipe context/screen caps.
- **Integration role:** Performance shim at GL dispatch boundary; keeps API thread lightweight by batching commands and executing on worker while preserving synchronization semantics.
- **Risks:** Concurrency/ordering bugs (locks, fences, dispatch switching) can cause data races or deadlocks; heuristic locking/timing behavior may regress specific multi-context workloads.
- **Study notes:** Trace synchronization points (`_finish`, call fences, queue fences) and conditions that force direct execution; understand context-loss and debug-sync interactions.

