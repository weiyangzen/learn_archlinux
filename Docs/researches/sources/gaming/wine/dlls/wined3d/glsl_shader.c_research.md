# Research: sources/gaming/wine/dlls/wined3d/glsl_shader.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/wined3d/glsl_shader.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/wined3d/glsl_shader.c/chunk-8dd07707b460-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/wined3d/glsl_shader.c/chunk-8dd07707b460-00002-of-00003_research.md` |
| 3 | 524288-542913 | `Docs/researches/chunks/sources/gaming/wine/dlls/wined3d/glsl_shader.c/chunk-8dd07707b460-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8dd07707b460-00001-of-00003`

## `sources/gaming/wine/dlls/wined3d/glsl_shader.c` (CHUNK `chunk-8dd07707b460-00001-of-00003`, bytes `0-262144`)

### Purpose
Implements a large part of WineD3D’s D3D-shader-to-GLSL backend: shader source generation, GL/VKD3D compilation setup, resource/uniform binding, constant updates, and opcode-to-GLSL translation for many instruction families.

### Important symbols and configuration
- Core backend state:
  - `struct shader_glsl_priv`: global GLSL backend state (program lookup trees, constant heaps, temp stacks, FFP shader caches, `use_vkd3d` flag).
  - `struct glsl_shader_prog_link`: linked program object across stages (`vs/hs/ds/gs/ps/cs`), plus constant versioning and clip-distance flags.
- Capability/version policy:
  - `shader_glsl_get_version()`: maps runtime GL info to emitted GLSL versions (`120/130/150/440`).
  - Feature gates like `shader_glsl_use_layout_qualifier()`, `shader_glsl_use_layout_binding_qualifier()`, `needs_legacy_glsl_syntax()`, `shader_glsl_use_interface_blocks()`.
- Resource/type mapping tables:
  - `resource_type_info[]`: coordinate/resinfo dimensionality and legacy type suffixes by `WINED3D_SHADER_RESOURCE_*`.
  - `component_type_info[]`: D3D component type to GLSL scalar/vector prefixes.
- Shader compilation/logging:
  - `shader_glsl_compile()`, `print_glsl_info_log()`, `shader_glsl_validate_link()`, `shader_glsl_dump_program_source()`.
  - VKD3D GLSL path via `shader_glsl_generate_vkd3d_shader()` with descriptor/interface binding creation helpers.
- Constant update infrastructure:
  - Heap-based dirty tracking: `constant_heap`, `update_heap_entry()`, `walk_constant_heap()`, `walk_constant_heap_clamped()`.
  - Loaders: `shader_glsl_load_constants_f/i/b()`, orchestrated by `shader_glsl_load_constants()`.
- Declaration and register mapping:
  - `shader_generate_glsl_declarations()` generates uniforms, cbuffers, samplers, UAV images/atomics, temp regs, interface I/O.
  - `shader_glsl_get_register_name()`, swizzle/write-mask helpers, data-type cast handling.
- Instruction lowering (partial in this chunk):
  - Arithmetic/logic/compare/control flow (`shader_glsl_binop`, `*_relop`, `*_if/loop/switch`, etc.).
  - Texture/sample ops (`shader_glsl_tex`, `texldd`, `sample*`, `gather4`, `ld`, `sample_c`).
  - UAV/image/atomic ops (`shader_glsl_atomic`, `*_store_*`, `*_ld_*`, `shader_glsl_sync`).
  - Legacy fixed-function/ps1.x-style texture ops (`texm3x*`, `texbem`, `texdepth`, etc.).

### Dependencies
- Internal WineD3D APIs/types from `wined3d_private.h`, `wined3d_gl.h`.
- OpenGL entrypoints via `GL_EXTCALL(...)` and extension flags in `gl_info->supported[...]`.
- VKD3D shader compiler interface (`vkd3d_shader_compile`, descriptor binding structs).
- Wine utilities/macros: RB trees, linked lists, debug channels, string buffers, bit helpers.

### Integration role
- Sits in the rendering pipeline between parsed D3D bytecode/reg maps and executable GL shader programs.
- Translates per-shader IR/register semantics into GLSL text, compiles/links programs, then updates uniforms/resources at draw/dispatch time based on state dirty masks.
- Bridges modern shader models and legacy FFP emulation in one backend, including compatibility fallbacks for older GLSL/driver behavior.

### Risks and edge cases visible in this chunk
- Heavy compatibility branching by GLSL version/extension; behavior may diverge across drivers.
- Many `FIXME` paths indicate partial or degraded handling (unsupported resource types, stream-output constraints, complex color fixups, some atomics/type combos).
- String-assembled GLSL generation is error-prone for subtle swizzle/write-mask/type-cast cases.
- Constant heap version rollover/reset logic is nontrivial; bugs here can cause stale uniform uploads.
- Legacy shader semantics (ps1.x/ffp/texbem/texm3x*) have special-case paths that are hard to validate comprehensively.

### Study notes
- Best entry points to trace end-to-end:
  - Declarations: `shader_generate_glsl_declarations()`
  - Register/source/destination formatting: `shader_glsl_get_register_name()`, `shader_glsl_add_src_param_ext()`, `shader_glsl_append_dst_ext()`
  - Resource/sampler binding: `shader_glsl_load_program_resources()`, `shader_glsl_load_samplers*()`
  - Constant upload path: `shader_glsl_load_constants()` + heap walkers.
- For debugging shader failures, follow:
  - compile/link logs (`print_glsl_info_log`, `shader_glsl_validate_link`)
  - emitted source dumping (`shader_glsl_dump_program_source`).
- This chunk ends mid-function (`shader_glsl_bem`), so later opcode handlers and backend glue are not covered here.

### Chunk 2: `chunk-8dd07707b460-00002-of-00003`

## `sources/gaming/wine/dlls/wined3d/glsl_shader.c` (chunk `00002-of-00003`)

### Purpose
This chunk is the core GLSL backend implementation for WineD3D shader generation, variant caching, GL program linking, and fixed-function pipeline (FFP) emulation. It translates D3D shader semantics/opcodes and legacy FFP state into GLSL source, compiles stage shaders, links reusable programs, and wires uniform/state updates.

### Important symbols and configuration
- Instruction lowering:
  - `shader_glsl_texreg2ar()`, `shader_glsl_texreg2gb()`, `shader_glsl_texreg2rgb()`, `shader_glsl_texkill()`, `shader_glsl_dp2add()`.
  - Dispatch table: `shader_glsl_instruction_handler_table[]` and `shader_glsl_handle_instruction()`.
- Input/output packing and semantic mapping:
  - `shader_glsl_input_pack()`, `shader_glsl_setup_vs3_output()`, `shader_glsl_setup_sm3_rasterizer_input()`, `shader_glsl_setup_sm4_shader_output()`.
  - System-value handling for `SV_POSITION`, `SV_IS_FRONT_FACE`, `SV_SAMPLE_INDEX`, clip/cull distances, layer/viewport index.
- Stage shader generators:
  - `shader_glsl_generate_fragment_shader()`, `..._vertex_shader()`, `..._hull_shader()`, `..._domain_shader()`, `..._geometry_shader()`, `..._compute_shader()`.
  - Shared epilogues: `shader_glsl_generate_ps_epilogue()`, `..._vs_epilogue()`, `..._ds_epilogue()`.
- Program/shader caching:
  - Program key RB-tree: `add_glsl_program_entry()`, `get_glsl_program_entry()`, `delete_glsl_program_entry()`, `glsl_program_key_compare()`.
  - Per-stage compiled variant lookup: `find_glsl_*_shader()` with compile-arg comparisons.
- FFP emulation path:
  - Vertex: `shader_glsl_generate_ffp_vertex_shader()`, lighting helpers.
  - Fragment: `shader_glsl_generate_ffp_fragment_shader()`, texture stage ops via `shader_glsl_ffp_fragment_op()`.
- Backend lifecycle and capability reporting:
  - `shader_glsl_alloc()/free()`, `shader_glsl_destroy()`, `shader_glsl_get_caps()`, `shader_glsl_get_shader_model()`.
  - Backend vtable: `glsl_shader_backend`.
- State integration:
  - `set_glsl_shader_program()`, `shader_glsl_update_graphics_program()`, compute equivalents, invalidation paths.
- Blitter/YUV conversion path starts here:
  - `glsl_blitter_generate_*` and YUV read helpers (`gen_packed_yuv_read`, `gen_yv12_read`, `gen_nv12_read`).

### Dependencies
- OpenGL/GLSL API via `GL_EXTCALL(...)`, GLSL extensions and capability flags from `gl_info->supported[...]`.
- Wine infrastructure:
  - `wine_rb_*` (RB-tree), `list_*` linked lists, `wined3d_string_buffer`.
  - D3D/WineD3D state structs (`wined3d_shader`, `reg_maps`, compile args, signatures, context/state).
- VKD3D optional path:
  - `priv->use_vkd3d` diverts stage generation to `shader_glsl_generate_vkd3d_shader()`.

### Integration role
This chunk is the runtime bridge between D3D shader/state semantics and OpenGL execution:
- Chooses or compiles shader variants per current draw/compute state.
- Builds complete GL programs from active stages, binds attrib/frag output locations, links, and caches.
- Determines which constants/resources must be refreshed (`constant_update_mask`) when program/state changes.
- Supports both programmable pipeline and FFP emulation in one backend.

### Risks and edge cases
- Capability-fragile behavior:
  - Many paths guarded by GL extension support; unsupported sysvals/features often degrade with `FIXME`.
- Variant explosion/perf pressure:
  - Multiple compile-arg keyed variants per stage; frequent state churn can increase shader/program count.
- Legacy/core profile divergence:
  - Separate code paths for legacy GLSL syntax and modern syntax increase maintenance and mismatch risk.
- Correctness-sensitive coordinate conversions:
  - `vpos` floor/fixup logic, clip-control dependent position fixups, YUV unpack math are precision-sensitive.
- Memory/lifecycle complexity:
  - Per-shader arrays, linked-program lists, and cross-context invalidation require strict ownership discipline.

### Study notes
- Read flow in this order:
  1. `set_glsl_shader_program()` and `find_glsl_*_shader()` (selection/caching).
  2. `shader_glsl_generate_*_shader()` per stage (source synthesis).
  3. `shader_glsl_generate_*_epilogue()` and input/output setup helpers (pipeline glue).
  4. FFP generators and texture-stage op mapping for legacy behavior.
  5. Destruction/invalidation (`shader_glsl_destroy`, context invalidation) for lifecycle guarantees.
- The chunk ends mid-function in blitter program generation; final shader assembly/link details for blitter are in the next chunk.

### Chunk 3: `chunk-8dd07707b460-00003-of-00003`

## `sources/gaming/wine/dlls/wined3d/glsl_shader.c` (chunk `...00003-of-00003`)

- **Purpose**
  - Implements the GLSL blitter backend path for WineD3D: shader program generation/caching, palette upload for P8, capability checks, and the actual textured-quad blit execution.
  - Finalizes backend registration via `wined3d_glsl_blitter_create()` and chains to other blitters when unsupported.

- **Important symbols / configuration**
  - `glsl_blitter_generate_program(...)`: Builds vertex + fragment shaders from runtime args (`texture_type`, `fixup`, `use_colour_key`), binds attributes/frag output, compiles/links, sets sampler uniforms.
  - `enum complex_fixup` handling:
    - `COMPLEX_FIXUP_P8` -> palette path (`sampler_palette`, 1D palette texture).
    - YUV-related fixups (`YUY2/UYVY/YV12/NV12/YUV`) -> specialized shader + `size` uniform.
    - `COMPLEX_FIXUP_NONE` -> plain sampling shader.
  - `glsl_blitter_get_program(...)`: RB-tree cache keyed by `glsl_blitter_args`, lazy-creates programs.
  - `glsl_blitter_supported(...)`: Gatekeeper for allowed blit ops/resource formats/locations/access patterns.
  - `glsl_blitter_blit(...)`: Main runtime path; may create a GPU staging texture for non-GPU source, prepares dst location, configures color key/alpha-test behavior, draws shaded quad.
  - Creation constraints in `wined3d_glsl_blitter_create(...)`:
    - Requires GLSL shader backend (`device->shader_backend == &glsl_shader_backend`).
    - Requires `ARB_VERTEX_SHADER` and `ARB_FRAGMENT_SHADER`.

- **Dependencies**
  - OpenGL API (program/shader lifecycle, uniforms, textures, FBO-related assumptions).
  - WineD3D infrastructure:
    - texture/context helpers (`wined3d_texture_*`, `wined3d_context_gl_*`)
    - format/fixup/color-key conversion (`wined3d_format_*`, `is_identity_fixup`, `get_complex_fixup`)
    - utility containers (`wine_rb_*`, string buffer pool).
  - Blitter chain contract (`blitter->next`, fallback delegation).

- **Integration role**
  - Sits as a GPU blit implementation in a chained blitter pipeline.
  - Handles color blits (including color key and alpha-test variants), format fixups, and some decompression-driven source upload scenarios.
  - Falls through to next blitter for unsupported ops/resources.

- **Risks / edge cases**
  - Shader lifecycle ordering is non-obvious (attach/delete/compile sequence); likely intentional but fragile to driver behavior.
  - Limited op coverage (non-color blits mostly rejected unless remapped from raw path).
  - Destination non-identity fixups are mostly unsupported unless strict conditions are met.
  - P8 without palette logs `FIXME` and uploads a black fallback entry.
  - Correctness depends on caller-managed GL context activation and state discipline.

- **Study notes**
  - Trace the flow in order: `supported -> get_program -> optional staging upload -> uniform setup -> draw_shaded_quad`.
  - For debugging blit correctness, focus on:
    - computed `glsl_blitter_args` cache key
    - `complex_fixup` branch taken
    - `colour_key` conversion to float uniforms
    - dst location (`DRAWABLE` coordinate translation path).
