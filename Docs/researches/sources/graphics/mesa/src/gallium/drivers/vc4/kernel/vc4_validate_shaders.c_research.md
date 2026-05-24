# Research: sources/graphics/mesa/src/gallium/drivers/vc4/kernel/vc4_validate_shaders.c

Source group: `group-021158-29ee11426d21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/.dir-locals.el`
- **Purpose**: Emacs directory-local coding style for this mirrored VC4 kernel code.
- **Important configuration**: Tabs enabled, `tab-width=8`, `c-basic-offset=8`, Stroustrup style, `fill-column=78`, custom C offsets for `innamespace`/`inline-open`, and tabs for `makefile-mode`.
- **Dependencies**: Emacs `cc-mode` behavior (`c-set-offset`), local editor only.
- **Integration role**: Keeps formatting aligned with Linux/kernel-style source expected by this subtree.
- **Risks**: `eval` in dir-locals executes Lisp in editor context; safe in trusted repos, risky in untrusted checkouts.
- **Study notes**: Confirms this subtree intentionally follows kernel indentation conventions rather than broader Mesa defaults.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/.editorconfig`
- **Purpose**: Minimal cross-editor indentation rule.
- **Important configuration**: For `*.c`/`*.h`, `indent_style=tab`.
- **Dependencies**: EditorConfig plugin support in IDE/editor.
- **Integration role**: Reinforces tab-only indentation for C headers/sources in this folder.
- **Risks**: Only defines indent style, not width/offset; behavior still depends on per-editor tab width settings.
- **Study notes**: Complements `.dir-locals.el`; together they encode kernel-like style expectations.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/README`
- **Purpose**: States this directory is a mirror of VC4 kernel validation code used in Mesa userspace when simulator mode is enabled.
- **Important configuration**: Active only under `USE_VC4_SIMULATOR`.
- **Dependencies**: simpenrose simulator, x86 build path, VC4 userspace+kernel validation logic.
- **Integration role**: Enables faster, debuggable validation testing across kernel/userspace boundary without native hardware.
- **Risks**: Mirror can drift from real kernel implementation if not synchronized.
- **Study notes**: This subtree is test/simulation infrastructure, not the production kernel driver path.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/vc4_drv.h`
- **Purpose**: Core shared header for simulator-side VC4 validation/execution state and APIs.
- **Important symbols/configuration**:
  - `struct vc4_exec_info`: central per-submit state (BO table, validated command buffers, shader/uniform pointers, tile/bin metadata, RCL/BCL addresses, packet-presence flags).
  - `struct vc4_texture_sample_info`: per-texture uniform offsets, including “direct” mode.
  - `struct vc4_validated_shader_info`: shader validation output (uniform sizes, texture samples, uniform address patch sites, threading flag).
  - API surface: `vc4_validate_bin_cl`, `vc4_validate_shader_recs`, `vc4_validate_shader`, `vc4_use_bo`, `vc4_get_rcl`, `vc4_check_tex_size`.
- **Dependencies**: DRM VC4 submit structs, GEM CMA objects, list APIs, simulator validator types (`vc4_simulator_validate.h`).
- **Integration role**: Contract between bin CL validator, shader validator, and render CL builder.
- **Risks**: Many raw pointer/size fields require strict sequencing; misuse can cause bounds bugs or stale-state validation errors.
- **Study notes**: Understand this struct first; most `.c` files mutate `vc4_exec_info` progressively as validation advances.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/vc4_gem.c`
- **Purpose**: Entry path for command-list validation setup in simulator builds.
- **Important symbols/configuration**:
  - `vc4_get_bcl()`: copies user bin CL/shader recs/uniforms into temp memory, allocates exec BO, sets pointer windows, runs `vc4_validate_bin_cl()` and `vc4_validate_shader_recs()`.
  - `vc4_cl_validate()`: sets tile dimensions from MSAA bit, conditionally validates bin CL, always builds/validates render CL via `vc4_get_rcl()`.
  - Entire file gated by `#ifdef USE_VC4_SIMULATOR`.
- **Dependencies**: DRM/GEM CMA allocators, `copy_from_user`, kernel allocators, vc4 validators and RCL generator.
- **Integration role**: Bridges user submit args into validated internal BO-backed command streams.
- **Risks**:
  - Error-handling around `drm_gem_cma_create` is partly disabled (`#if 0` block), which is notable for robustness.
  - Multiple overflow checks are present, but this path is security-sensitive.
- **Study notes**: Track memory layout math (`bin_offset`, `shader_rec_offset`, `uniforms_offset`) and how validated/unsafe pointers are separated.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/vc4_packet.h`
- **Purpose**: VC4 packet opcode enum, packet sizes, and bitfield macros/constants for command and texture encoding.
- **Important symbols/configuration**:
  - `enum vc4_packet` opcodes including pseudo-packet `VC4_PACKET_GEM_HANDLES`.
  - `*_SIZE` constants used by validator parser.
  - `VC4_SET_FIELD` / `VC4_GET_FIELD` macros for packed fields.
  - Render/bin/load-store/config bit masks and shifts.
  - `enum vc4_texture_data_type` and `VC4_TEX_P*` field definitions.
- **Dependencies**: Assertions and common integer types/macros used by validator/builders.
- **Integration role**: Shared ABI-like definition layer across validator and RCL emission code.
- **Risks**:
  - Duplicate definition block for `VC4_LOADSTORE_FULL_RES_*` appears present; potential maintenance confusion.
  - Macro-heavy field encoding is error-prone if shifts/masks mismatch hardware docs.
- **Study notes**: Cross-reference packet sizes with parser table in `vc4_validate.c`; mismatches would be catastrophic.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/vc4_render_cl.c`
- **Purpose**: Kernel-side generation of render command lists (RCL), avoiding user-provided RCL validation complexity.
- **Important symbols/configuration**:
  - `struct vc4_rcl_setup`: resolved BOs for read/write surfaces plus output RCL BO state.
  - Emit helpers: `rcl_u8/u16/u32`, `vc4_tile_coordinates`, `vc4_store_before_load`, `emit_tile`.
  - `vc4_create_rcl_bo()`: computes exact command stream size, allocates BO, emits per-tile sequence and EOF semantics.
  - Surface validators: `vc4_rcl_surface_setup`, `vc4_rcl_msaa_surface_setup`, `vc4_rcl_render_config_surface_setup`, `vc4_full_res_bounds_check`.
  - Entry: `vc4_get_rcl()`.
- **Dependencies**: Packet constants from `vc4_packet.h`, BO lookup via `vc4_use_bo`, bounds check via `vc4_check_tex_size`.
- **Integration role**: Produces trusted render thread CL (`ct1ca/ct1ea`) after validating surface descriptors and tile ranges.
- **Risks**:
  - Size precomputation must exactly match emission path; guarded by `BUG_ON(next_offset != size)`.
  - Subtle semantics around load/store ordering, pending loads, and EOF flags can break rendering or sync.
  - One suspicious branch in full-res setup (`if (!ret) return ret; return 0;`) may invert intended error handling.
- **Study notes**: Read `emit_tile()` as the execution grammar for per-tile operations; most correctness constraints appear there.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/vc4_validate.c`
- **Purpose**: Validates bin command lists, relocates BO addresses, validates texture bounds, and processes shader records/uniform relocation.
- **Important symbols/configuration**:
  - Geometry/tiling helpers: `utile_width/height`, `size_is_lt`, `vc4_check_tex_size`.
  - BO access guards: `vc4_use_bo`, `vc4_use_handle`.
  - Packet-specific validators: flush/start/semaphore/indexed prim/array prim/shader state/tile bin config/GEM handles.
  - Parser table `cmd_info[]` with strict whitelist and packet lengths.
  - `vc4_validate_bin_cl()` main parser and final structural checks.
  - Shader record/uniform relocation pipeline: `validate_gl_shader_rec()`, `reloc_tex()`, `vc4_validate_shader_recs()`.
- **Dependencies**: `vc4_packet.h` encodings, validated shader metadata from `vc4_validate_shaders.c`.
- **Integration role**: Security boundary enforcing no out-of-BO memory access in CL, index buffers, attributes, uniforms, textures.
- **Risks**:
  - Extremely stateful pointer arithmetic over untrusted inputs; small logic mistakes become memory safety issues.
  - Accept/rewrite behavior for pseudo-packet `GEM_HANDLES` is subtle and must stay aligned with userspace encoding.
  - Complex texture mip/cubemap checks are correctness-critical and easy to regress.
- **Study notes**: Start from `vc4_validate_bin_cl()` and follow each packet validator; then study `validate_gl_shader_rec()` for end-to-end relocation flow.

### `sources/graphics/mesa/src/gallium/drivers/vc4/kernel/vc4_validate_shaders.c`
- **Purpose**: QPU shader static validator that ensures safe register/memory behavior and derives uniform/texture relocation metadata.
- **Important symbols/configuration**:
  - `struct vc4_shader_validation_state`: per-pass control-flow/live-state tracking (TMU setup, branch targets, clamp provenance, uniform address discipline, threaded-shader constraints).
  - Branch pass: `vc4_validate_branches()` ensures relative/aligned/in-bounds branch targets and delay-slot legality.
  - Instruction checks: `check_instruction_writes`, `check_instruction_reads`, `check_branch`, plus TMU/direct-load rules and clamp-tracking.
  - Uniform reset enforcement: `validate_uniform_address_write()` + `require_uniform_address_uniform()`.
  - Output entry: `vc4_validate_shader()` returning `vc4_validated_shader_info`.
- **Dependencies**: VC4 QPU decode macros (`vc4_qpu.h`, `vc4_qpu_defines.h`), shared metadata types from `vc4_drv.h`.
- **Integration role**: Produces trusted shader metadata consumed by CL validation for uniform stream relocation and texture bounds enforcement.
- **Risks**:
  - Validator policy is intentionally restrictive; legitimate shaders outside allowed patterns are rejected.
  - Control-flow + live-state reasoning is complex; branch/reset mistakes could permit unsafe uniform addressing.
  - Threaded-shader register-half rule is subtle and tied to hardware behavior.
- **Study notes**: Treat this as a dataflow validator, not just syntax checks; key invariants are uniform-address validity, TMU setup completeness, and branch-safe state resets.

