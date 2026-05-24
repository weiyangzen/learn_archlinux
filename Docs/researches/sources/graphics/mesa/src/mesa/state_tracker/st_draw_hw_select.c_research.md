# Research: sources/graphics/mesa/src/mesa/state_tracker/st_draw_hw_select.c

Source group: `group-021633-a116b21abca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_draw_hw_select.c`
- **Purpose:** Implements hardware-accelerated `GL_SELECT` in state tracker by generating specialized NIR geometry shaders that cull primitives and atomically update selection result depth ranges.
- **Important symbols/configuration:** `union state_key` (shader cache key), `geometry_constant` (uniform payload layout), `set_uniform_location` (packed/unpacked uniform offsets), primitive builders (`build_point_nir_shader`, `build_line_nir_shader`, `build_planar_primitive_nir_shader`), and prep entry points (`st_draw_hw_select_prepare_common`, `st_draw_hw_select_prepare_mode`).
- **Dependencies:** Mesa GL context state (`Viewport`, `Polygon`, clip planes, VP mode), NIR builder APIs, Gallium constant/SSBO binding (`pipe_upload_constant_buffer0`, `set_shader_buffers`), shader cache hash table, CSO geometry-shader binding.
- **Integration role:** Bridges fixed-function selection semantics into GPU-side geometry processing; rewrites draw modes (e.g., quads/polygon handling) and caches GS variants per draw/state combination.
- **Risks:** Highly pass/order sensitive NIR construction; subtle clip-space math (face orientation with negative `w`), early-return control flow correctness, and SSBO atomic layout contract must match consumer exactly.
- **Study notes:** Focus on `state_key` composition, `clip_with_plane` polygon clipping logic, and how result offset can come from attribute vs uniform to reduce draw splitting around name-stack updates.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_extensions.c`
- **Purpose:** Initializes GL limits (`gl_constants`) and extension exposure (`gl_extensions`) from Gallium `pipe_screen` caps, shader caps, format support, and driver config options.
- **Important symbols/configuration:** `st_init_limits`, `st_init_extensions`, `st_extension_format_mapping`, `init_format_extensions`, sample query helpers (`get_max_samples_for_formats*`), `EXT_CAP` macro, GLSL/ESSL version gating, and many profile/API-specific condition chains.
- **Dependencies:** `pipe_screen` caps and callbacks (`is_format_supported`, shader/compute caps), Mesa extension/version framework, SPIR-V extension tables, and `st_config_options`.
- **Integration role:** Central capability policy layer between Gallium hardware/driver features and advertised OpenGL/OpenGL ES behavior.
- **Risks:** Very high policy complexity; easy to regress by changing one cap/condition. Extension interdependencies and fallback advertising (compressed fallback paths) can over/under-report support if not kept aligned with actual runtime behavior.
- **Study notes:** Trace from raw caps to final extension bits; pay attention to API split (desktop GL vs GLES), `can_ubo` gating, and multisample/compute/ES compatibility composite predicates.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_extensions.h`
- **Purpose:** Declares state-tracker extension/limit initialization entry points.
- **Important symbols/configuration:** `st_init_limits`, `st_init_extensions`.
- **Dependencies:** `pipe_screen`, `gl_constants`, `gl_extensions`, `st_config_options`, `gl_api`.
- **Integration role:** Public interface used during context initialization.
- **Risks:** Minimal; correctness depends entirely on implementation in `st_extensions.c`.
- **Study notes:** Use as API boundary reference only.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_format.c`
- **Purpose:** Converts between Mesa/Gallium formats, chooses texture/renderbuffer formats, answers internalformat queries, and normalizes clear/border color channel semantics.
- **Important symbols/configuration:** `st_mesa_format_to_pipe_format` (fallback/transcode rules for ETC/ASTC/S3TC/RGTC/LATC/BPTC), giant `format_map`, `st_choose_format`, `st_ChooseTextureFormat`, `st_QueryInternalFormat`, `st_QueryTextureFormatSupport`, `st_translate_color`.
- **Dependencies:** Mesa format/type helpers, Gallium format support queries, texture object/fallback flags from `st_context`, and internalformat query plumbing.
- **Integration role:** Core format negotiation layer used by texture allocation, renderability checks, query APIs, and upload/readback fast paths.
- **Risks:** Large mapping tables are maintenance-heavy; fallback/transcode behavior must stay consistent with decompression/transcoding paths. Binding-based selection heuristics can subtly change renderability/completeness outcomes.
- **Study notes:** Follow decision order in `st_choose_format` and `st_ChooseTextureFormat`; inspect how unsized GLES formats, compressed fallbacks, and multisample/sample-count queries are handled.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_format.h`
- **Purpose:** Declares format translation/selection and internalformat-query APIs for state tracker.
- **Important symbols/configuration:** Prototypes for `st_choose_format`, `st_ChooseTextureFormat`, `st_QueryInternalFormat`, `st_translate_color`, and format conversion helpers.
- **Dependencies:** Mesa/Gallium format and GL type headers.
- **Integration role:** Shared contract for texture/renderbuffer/format-query code paths.
- **Risks:** Low; interface drift if implementation signatures/semantics evolve.
- **Study notes:** Good index of format-related entry points.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_gen_mipmap.c`
- **Purpose:** Implements `st_generate_mipmap` with layered fallback strategy: driver HW path, util blit-based path, then Mesa software path.
- **Important symbols/configuration:** Base/last level computation, immutable texture handling (`MinLevel` offsets), `_mesa_prepare_mipmap_levels`, `st_finalize_texture`, `generate_mipmap`/`util_gen_mipmap` fallback chain, sRGB decode override, compressed-format fallback short-circuit.
- **Dependencies:** GL texture object state, st texture finalization/allocation, Gallium pipe mipmap generation hooks, utility mipmap generator.
- **Integration role:** Runtime mipmap generation hook tied to GL API semantics and state tracker texture resource model.
- **Risks:** Resource migration/finalization timing is delicate; special handling for fallback compressed formats is easy to break; multisample assumption is assert-based.
- **Study notes:** Watch the immutable vs mutable path and why fallback compressed formats must call Mesa path to keep compressed/uncompressed representations coherent.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_gen_mipmap.h`
- **Purpose:** Declares the state-tracker mipmap generation entry point.
- **Important symbols/configuration:** `st_generate_mipmap`.
- **Dependencies:** `gl_context`, `gl_texture_object`.
- **Integration role:** Header-level link between GL driver hook and implementation.
- **Risks:** Minimal.
- **Study notes:** Interface-only file.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_glsl_to_nir.cpp`
- **Purpose:** Main shader link pipeline from GLSL/SPIR-V to finalized NIR and driver shader handles, including lowering, uniform/state parameter mapping, optimization, caching, and final program compilation.
- **Important symbols/configuration:** `st_link_shader`, `st_link_glsl_to_nir`, `st_glsl_to_nir_post_opts`, `st_finalize_nir`, uniform location helpers (`st_nir_assign_uniform_locations`, `st_update_state_param_locations`), sampler/uniform lowering, 64-bit lowering filters, and optional double-finalize path (`allow_st_finalize_nir_twice`).
- **Dependencies:** GLSL linker/NIR passes, SPIR-V frontend, program parameter/state systems, shader cache, Gallium screen/context hooks (`finalize_nir`, `link_shader`), and many cap-driven lowering switches.
- **Integration role:** Critical compiler bridge in state tracker; coordinates Mesa IR/link semantics with backend-ready NIR and program metadata.
- **Risks:** Extremely order-sensitive pass pipeline; divergent paths for GLSL vs SPIR-V and packed vs unpacked uniforms; fallback parameter lookup-by-name for struct uniforms is fragile; 64-bit lowering/scalarization/revectorization interactions can regress backend expectations.
- **Study notes:** Read in three phases: link/load, post-link lowering/metadata, finalization/per-stage sync. Track where `prog->Parameters`, `nir->num_uniforms`, and `prog->info` are mutated.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_glsl_to_nir.h`
- **Purpose:** Declares the shader link entry point for state tracker.
- **Important symbols/configuration:** `st_link_shader`.
- **Dependencies:** `gl_context`, `gl_shader_program` types via `mtypes.h`.
- **Integration role:** Public interface from core shader API into ST NIR compilation path.
- **Risks:** Minimal.
- **Study notes:** Interface shim only.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_interop.c`
- **Purpose:** Implements GL interop device query/export/flush for external APIs (notably OpenCL-style sharing), including object validation and handle export (dma-buf/Win32 plus optional driver-private export path).
- **Important symbols/configuration:** `st_interop_query_device_info`, `st_interop_export_object`, `st_interop_flush_objects`, internal `lookup_object` and `flush_object`, version negotiation behavior, access-to-usage mapping, and mutex/glthread synchronization.
- **Dependencies:** Mesa GL object lookup/completeness checks, ST texture finalization, Gallium resource handle export and fence APIs, shared-context mutex, sync object creation.
- **Integration role:** Interop boundary translating GL object IDs/targets into exportable Gallium resources and synchronization primitives.
- **Risks:** Validation matrix is broad and easy to mismatch with spec expectations; handle lifetime/ownership must match caller contract; version-field negotiation is subtle and split across query/export/flush paths.
- **Study notes:** Start with `lookup_object` rules per target class (buffer/renderbuffer/texture), then inspect export path (`interop_export_object` vs `resource_get_handle`) and flush/sync return variants for v1/v2 callers.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_interop.h`
- **Purpose:** Declares state-tracker interop API surface.
- **Important symbols/configuration:** `st_interop_query_device_info`, `st_interop_export_object`, `st_interop_flush_objects`.
- **Dependencies:** `mesa_glinterop.h` structures and `st_context`.
- **Integration role:** Header contract for interop entry points used by higher GL layers.
- **Risks:** Low; contract correctness depends on `st_interop.c`.
- **Study notes:** Use as quick reference for supported interop operations and argument structs.

