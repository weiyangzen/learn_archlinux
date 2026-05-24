# Research: sources/graphics/mesa/src/mesa/main/get_hash_generator.py

Source group: `group-021611-c0c3607eab75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/formats.csv`
- **Purpose:** Canonical data table for Mesa image/texture/renderbuffer format metadata; explicitly described as input to `format_parser.py`.
- **Important symbols/config:** Row schema encodes `MESA_FORMAT_*` name, layout (`array/packed/s3tc/rgtc/.../other`), block dimensions, channel bit/type tokens (`un8`, `sn16`, `f32`, `x*`), swizzle (`xyzw`, `zyx1`, etc.), and color space (`rgb/srgb/yuv/zs`).
- **Dependencies:** Consumed by codegen/parsing tooling (`format_parser.py`), and must align with `pipe_format` universe in Gallium and Mesa format utility functions.
- **Integration role:** Source-of-truth metadata that drives generated format handling (bytes, channels, compression blocks, type interpretation, swizzle behavior) used broadly in texture upload/readback and framebuffer logic.
- **Risks:** Manual table maintenance can drift from `formats.h` macro mappings or upstream `PIPE_FORMAT_*`; subtle mistakes (swizzle/block size/colorspace) can cause silent rendering/readback bugs. Comment text includes minor inconsistencies (`yub/sz` vs used `yuv/zs`), indicating documentation drift risk.
- **Study notes:** Treat this as declarative ABI-like data. When adding a format, validate layout + block geometry + swizzle + colorspace coherency and cross-check against `u_formats` capabilities.

## `sources/graphics/mesa/src/mesa/main/formats.h`
- **Purpose:** Mesa-facing format definitions and helpers, including `mesa_format` aliasing to `pipe_format`, format-layout enums, and packed encoding helpers for `mesa_array_format`.
- **Important symbols/config:** `enum mesa_format_layout`, swizzle constants (`MESA_FORMAT_SWIZZLE_*`), `MESA_ARRAY_FORMAT(...)` bit-packing macro and masks, inline decoders (`_mesa_array_format_get_*`), `MAX_PIXEL_BYTES`, endian-dependent `MESA_FORMAT_RGBA_*8` adapters.
- **Dependencies:** Includes `util/format/u_formats.h` and endian helpers; maps nearly every `MESA_FORMAT_*` macro to a `PIPE_FORMAT_*`.
- **Integration role:** Core contract between Mesa main code and Gallium format layer; framebuffer, texture, pixel transfer, and get/query code rely on these helpers for format introspection and conversion rules.
- **Risks:** Any mismatch between macro mappings, array-format bit encoding, and generated format metadata can corrupt channel interpretation or API-visible behavior. Endian adapter macros are correctness-critical on non-little-endian builds.
- **Study notes:** Keep three layers mentally separate: symbolic `MESA_FORMAT_*`, Gallium `PIPE_FORMAT_*`, and runtime `mesa_array_format` bitfield encoding.

## `sources/graphics/mesa/src/mesa/main/framebuffer.c`
- **Purpose:** Implements framebuffer object lifecycle, state derivation, resize behavior, buffer existence checks, and implementation-defined read format/type queries.
- **Important symbols/config:** `compute_depth_max`, `_mesa_initialize_window_framebuffer`, `_mesa_initialize_user_framebuffer`, `_mesa_resize_framebuffer`, `_mesa_update_framebuffer_visual`, `_mesa_update_framebuffer`, `_mesa_get_color_read_format`, `_mesa_get_color_read_type`, `_mesa_is_multisample_enabled`.
- **Dependencies:** Uses renderbuffer/texture reference management, format queries from `formats.h`, completeness checks from FBO code, state tracker hooks (`st_manager_add_color_renderbuffer`), and global state invalidation/update paths.
- **Integration role:** Central glue between attachments and API-visible framebuffer state (`Visual`, draw/read buffer routing, clamp/multisample decisions). It bridges window-system FBO behavior and user-created FBO completeness.
- **Risks:** Refcount/mutex misuse could leak or UAF framebuffer objects; stale `_Status`/derived pointers can break read/draw paths; attachment/sample assumptions (especially RTT multisample paths) are subtle and extension-sensitive.
- **Study notes:** Follow lifecycle order: init → attachment changes → `update_framebuffer`/completeness → derived pointers → query/read/write behavior.

## `sources/graphics/mesa/src/mesa/main/framebuffer.h`
- **Purpose:** Public interface for framebuffer management and query helpers used throughout Mesa main.
- **Important symbols/config:** Prototypes for create/init/destroy/reference/update/query functions; inline geometry accessors (`_mesa_geometric_width/height/samples/layers`); orientation helper `_mesa_fb_orientation` with `Y_0_TOP/Y_0_BOTTOM`.
- **Dependencies:** Relies on `mtypes.h` structs and fields (`_HasAttachments`, `DefaultGeometry`, `FlipY`, `Visual`).
- **Integration role:** Defines the cross-module API contract that other subsystems call for framebuffer state, dimensions, sample behavior, and read format info.
- **Risks:** Inlines encode policy (e.g., default-geometry fallback, Y flip semantics). Any struct-layout or semantics change in `mtypes` must stay synchronized.
- **Study notes:** This header captures “geometric” vs “attached” framebuffer semantics, which is important for no-attachment FBO extensions and viewport/sample queries.

## `sources/graphics/mesa/src/mesa/main/genmipmap.c`
- **Purpose:** Implements `glGenerateMipmap` family and DSA/EXT variants, including target/internalformat validation and dispatch to state-tracker generation.
- **Important symbols/config:** `_mesa_is_valid_generate_texture_mipmap_target`, `_mesa_is_valid_generate_texture_mipmap_internalformat`, internal `generate_texture_mipmap`, entrypoints `_mesa_GenerateMipmap*`.
- **Dependencies:** Context/texture lookup utilities, extension/version checks, texture completeness checks, and `st_generate_mipmap` backend call.
- **Integration role:** API-level validation + synchronization (`FLUSH_VERTICES`, texture lock) before delegating actual mipmap generation to driver/state tracker.
- **Risks:** Version/extension condition matrix is easy to regress (GL vs GLES1/2/3, texture-array/cubemap-array support). Internalformat rules differ for ES3 and compressed formats; mistakes surface as spec conformance bugs.
- **Study notes:** The key split is “validation in Mesa main” vs “generation in `st_generate_mipmap`”; audit both when debugging mipmap issues.

## `sources/graphics/mesa/src/mesa/main/genmipmap.h`
- **Purpose:** Header exposing mipmap validation helpers.
- **Important symbols/config:** Prototypes for target and internalformat validators.
- **Dependencies:** `util/glheader.h`; `struct gl_context` from included compile context.
- **Integration role:** Lets other modules reuse consistent validation logic for mipmap generation capability checks.
- **Risks:** Minimal by itself; risk is divergence if call sites re-implement rules instead of using these helpers.
- **Study notes:** Tiny but policy-bearing API surface; changes here affect multiple entrypoints’ error behavior.

## `sources/graphics/mesa/src/mesa/main/get.c`
- **Purpose:** Table-driven implementation of `glGet*` and indexed `glGet*i*` query APIs, including type conversion, API/extension gating, and custom-value fallbacks.
- **Important symbols/config:** `value_desc` metadata model, `value_type/location/extra` enums, `find_value`, `check_extra`, `find_custom_value`, conversion helpers (`FLOAT_TO_*`, etc.), indexed path `find_value_indexed`, and all `Get*` entrypoints.
- **Dependencies:** Generated `get_hash.h` (hash tables + descriptor list), context/framebuffer/texture/query subsystems, extension/version utilities, and driver screen caps.
- **Integration role:** Central query engine for huge parts of OpenGL/GLES state introspection; bridges core state structs to spec-visible return types with proper errors and conversions.
- **Risks:** High complexity and large switch surfaces increase regression risk (wrong enum gating, wrong type conversion, stale offset assumptions). Hash table generation/descriptors must stay aligned with enums and API partitions.
- **Study notes:** Understand in layers: lookup (hash) → extra checks/actions → locate/custom compute → typed conversion per API entrypoint. This mental model makes debugging far easier than reading per-query cases linearly.

## `sources/graphics/mesa/src/mesa/main/get.h`
- **Purpose:** Small header for get/query helpers.
- **Important symbols/config:** `_get_vao_pointerv` declaration for VAO pointer-style queries.
- **Dependencies:** `util/glheader.h`, `gl_vertex_array_object`.
- **Integration role:** Declares helper API consumed by query implementation paths outside this snippet.
- **Risks:** Low; correctness depends on implementation matching query error/type semantics.
- **Study notes:** Minimal interface, but related to pointer-return query behavior which has strict API rules.

## `sources/graphics/mesa/src/mesa/main/get_hash_generator.py`
- **Purpose:** Build-time generator for `get_hash.h`, producing per-API hash tables and value descriptor arrays used by `get.c`.
- **Important symbols/config:** Hash constants (`prime_factor=89`, `prime_step=281`, table size `1024`), API set/ordering (`api_enum`), descriptor ingestion (`get_hash_params.descriptor`), and GLES inheritance logic (GLES2→GLES3/31/32, etc.).
- **Dependencies:** `get_hash_params.py`, GL XML parser (`gl_XML` from `glapi/gen`), API enum naming contract with `mtypes.h`.
- **Integration role:** Converts declarative parameter metadata into efficient static C lookup tables, enabling fast `glGet` dispatch without giant switches.
- **Risks:** Tight coupling to API enum ordering and descriptor correctness; generator/output drift can silently break query availability or return wrong metadata index. Hash collision handling is open-addressing and relies on fixed constants/table size assumptions.
- **Study notes:** Any `glGet` token additions/changes should update descriptors and regenerate header; verify API coverage and collision behavior rather than editing generated C tables manually.

