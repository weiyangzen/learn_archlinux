# Research: sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_internal.h

Source group: `group-021032-8c208498d243`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_emit.c`
- **Purpose:** Central 3D draw-state emission path for Etnaviv; translates `ctx->dirty` state into ordered GPU register writes and synchronization commands.
- **Important symbols/config:** `etna_stall()`, `required_stream_size()`, `emit_halti5_only_state()`, `emit_pre_halti5_state()`, `etna_emit_state()`, `EMIT_STATE*` macros, `ETNA_3D_CONTEXT_SIZE`, HALTI feature checks, dirty-bit groups (`ETNA_DIRTY_*`).
- **Dependencies:** Uses compiled state from context/screen/shader/blend/zsa/framebuffer modules and command-stream helpers from `etnaviv_emit.h`; relies on Vivante register definitions from `state*.xml.h`.
- **Integration role:** Final staging point before draw submission; enforces cache flush/stall ordering, uploads architecture-specific state, emits textures/uniforms/shader code, then clears dirty flags.
- **Risks:** Ordering is fragile (explicit comments mark “do not change ordering”); mixed HALTI/pre-HALTI paths can diverge; many magic values and feature gates can cause subtle GPU hangs/render corruption if changed incorrectly.
- **Study notes:** Trace by phases: pre-flush/stall -> fixed register weave -> arch-specific state -> texture/uniform/shader upload -> dirty clear. The “steering” and ICACHE branches are key for shader correctness.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_emit.h`
- **Purpose:** Inline command-stream primitives for register loads, reloc writes, draw packet emission, and state coalescing.
- **Important symbols/config:** `etna_emit_load_state()`, `etna_set_state*()`, `etna_set_state_multi()` (1023-word batch split), draw helpers (`etna_draw_*`), coalescing API (`etna_coalesce_start/end`, `etna_coalsence_emit*`).
- **Dependencies:** `etna_cmd_stream_*`, relocation type `etna_reloc`, hardware packet macros from `cmdstream.xml.h`.
- **Integration role:** Low-level API used throughout the driver (especially `etna_emit.c`) to build valid FE packet streams.
- **Risks:** Coalescing relies on contiguous register order and fixp mode tracking; typo’d function names (`coalsence`) are entrenched API; padding/alignment mistakes can corrupt packet decoding.
- **Study notes:** Understand `coalesce->start` semantics: header emitted with count=0 first, patched in `etna_coalesce_end()`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_etc2.c`
- **Purpose:** ETC2 compatibility workaround for hardware lacking HALTI1 ETC2 support details, by patching selected ETC2 blocks.
- **Important symbols/config:** `etna_etc2_needs_patching()`, `etna_etc2_calculate_blocks()`, `etna_etc2_patch()`, internal `needs_patching()` and `swap_colors()`.
- **Dependencies:** Gallium `pipe_resource`, format helpers (`util_format_*`), dynamic array (`util_dynarray`), screen feature checks (`ETNA_FEATURE_HALTI1`).
- **Integration role:** Preprocesses texture data/blocks before use so unsupported ETC2 block modes are rewritten into acceptable encodings.
- **Risks:** Bit-level block reinterpretation is format-sensitive; wrong offset/stride handling can patch wrong blocks and create visible artifacts.
- **Study notes:** The detection path hinges on ETC2 mode bits and `R_plus_dR` validity; patching stores only offsets first, then mutates in a second pass.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_etc2.h`
- **Purpose:** Public interface for ETC2 patch decision, block scan, and patch application.
- **Important symbols/config:** Function declarations for `etna_etc2_needs_patching`, `etna_etc2_calculate_blocks`, `etna_etc2_patch`.
- **Dependencies:** `u_formats.h`, `u_dynarray.h`, `pipe_resource` forward declaration.
- **Integration role:** Allows texture/resource paths to invoke ETC2 workaround without internal implementation details.
- **Risks:** Caller must provide correct block geometry/stride and retained offsets array lifecycle.
- **Study notes:** Minimal API surface; behavior details live entirely in `.c`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_fence.c`
- **Purpose:** Fence object lifecycle and wait/export/import logic for command completion sync.
- **Important symbols/config:** `pipe_fence_handle` struct (`fence_fd`, `timestamp`), `etna_fence_create()`, `etna_screen_fence_finish()`, `etna_create_fence_fd()`, `etna_fence_server_sync()`, `etna_fence_screen_init()`.
- **Dependencies:** `libsync` (`sync_wait`, `sync_accumulate`), pipe wait (`etna_pipe_wait_ns`), Gallium pipe screen hooks, fd utils (`os_dupfd_cloexec`).
- **Integration role:** Bridges Gallium fencing APIs with both native sync FD path and Etnaviv timestamp wait path.
- **Risks:** Dual sync model (fd vs timestamp) must remain consistent; fd ownership and dup/close behavior is correctness-critical.
- **Study notes:** Finish path prefers sync fd when present; otherwise falls back to GPU timestamp wait.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_fence.h`
- **Purpose:** Fence API declarations exposed to the rest of the driver.
- **Important symbols/config:** Create/import/export/sync helpers and screen init declarations.
- **Dependencies:** `pipe/p_context.h`.
- **Integration role:** Contract for context and screen code to register and use fence ops.
- **Risks:** Header declares `etna_fence_get_fd` while implementation uses static `etna_screen_fence_get_fd` assigned via hook; API use should follow screen hook path.
- **Study notes:** Keep in mind this file is mostly Gallium-facing plumbing.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_format.c`
- **Purpose:** Canonical format translation table and helpers across vertex fetch, texture sampler, and pixel engine formats.
- **Important symbols/config:** `formats[]` table with `vtx/tex/pe/present`; translation helpers (`translate_texture_format`, `translate_pe_format`, `translate_vertex_format_type`); swizzle/quirk helpers (`texture_use_int_filter`, `get_texture_swiz`, `translate_pe_internal_format`, `remap_texture_format_rb_swap`).
- **Dependencies:** Hardware format enums (`common_3d/state_3d`), Gallium `pipe_format`, util format introspection.
- **Integration role:** Shared conversion layer used in sampler setup, render target setup, and vertex element compilation.
- **Risks:** Static table completeness/accuracy is critical; RB swap and emulated format paths are subtle and easy to mismatch with memory byte order.
- **Study notes:** Separate “linearized format” handling (`util_format_linear`) from sRGB/depth/compression restrictions when reading behavior.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_format.h`
- **Purpose:** Public declarations and lightweight helpers for format translation and 128-bit format fallback logic.
- **Important symbols/config:** `ETNA_NO_MATCH`, `EXT_FORMAT`, `ASTC_FORMAT`, `translate_*` prototypes, `translate_format_128bit_to_64bit()`, `format_is_128bit()`.
- **Dependencies:** `u_format.h`, `p_state.h`.
- **Integration role:** Shared include for format decisions across resource/texture/render code.
- **Risks:** 128->64 fallback is lossy by design; callers must ensure semantic acceptability.
- **Study notes:** Inline helpers reveal explicit limitation handling for 128-bit vectors.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_internal.h`
- **Purpose:** Core internal constants, hardware capability model (`etna_specs`), and compiled-state data structures cached in context.
- **Important symbols/config:** alignment/margin constants (`ETNA_PE_ALIGNMENT`, scissor/clip margins), `etna_specs` fields (instmem/uniform/cache/RT limits/etc.), compiled structs (`compiled_*`, `compiled_shader_state`), `DEFINE_ETNA_BITARRAY`.
- **Dependencies:** Vivante register headers, DRM interface, Gallium `p_state.h`.
- **Integration role:** Foundational schema tying state compilation modules to emission code; feature bits drive major runtime branches.
- **Risks:** Margin constants noted as potentially chip-specific; incorrect spec population propagates to many subsystems.
- **Study notes:** Read this before `etna_emit_state()` to interpret where each compiled field originates.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml.c`
- **Purpose:** ML subgraph lifecycle: tensor/resource management, operation lowering, instruction compilation dispatch, invocation, output readback, teardown.
- **Important symbols/config:** tensor helpers (`etna_ml_get_*`, allocate/create/reference/recreate), `lower_operations()`, operation support checks, `etna_ml_subgraph_create/invoke/read_outputs/destroy`, debug dump helpers, layout enums usage (`NHWC/NCHW`), fake ops (`CONCAT/SPLIT/BYPASS` memory aliasing).
- **Dependencies:** `etnaviv_ml_nn.*`, `etnaviv_ml_tp.*`, command stream emit, dynarray/list utilities, pipe buffer mapping APIs.
- **Integration role:** Orchestrator between Gallium ML API operations and backend NN/TP emit paths; handles graph-level transforms (transpose/reshuffle/detranspose insertion).
- **Risks:** Extensive dynamic allocation and aliasing (`reference_tensor_with_offset`) can create lifetime/size coupling bugs; static `is_initialized` and static op index `i` imply global state behavior.
- **Study notes:** Follow dataflow in three passes: lower graph -> allocate/alias tensors -> compile executable instructions.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml.h`
- **Purpose:** ML subsystem types and public driver-internal API.
- **Important symbols/config:** `etna_ml_subgraph`, `etna_ml_tensor`, `etna_vip_instruction`, `etna_operation`, enums for job/tp/layout types, `ML_DBG` macro.
- **Dependencies:** Gallium ML types (`pipe_ml_*`), dynarray/list support, context/screen types.
- **Integration role:** Shared contract across ML lowering (`ml.c`), NN backend (`ml_nn*.c`), TP backend.
- **Risks:** `MAX_TENSORS` fixed-size arrays constrain operation lowering assumptions.
- **Study notes:** `etna_operation` is the normalized IR used before backend-specific compile.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml_nn.c`
- **Purpose:** NN backend lowering and config emission core for convolution/add/subtract/fully-connected, including quantization workarounds and hardware parameter block creation.
- **Important symbols/config:** huge `etna_nn_params` bitfield layout, lowering helpers (`etna_ml_lower_convolution/add/fully_connected`), tensor signed zero-point adaptation, stride/depthwise/pointwise transforms, per-channel requantization fallback, `create_nn_config()`, `etna_ml_compile_operation_nn()`, `etna_ml_emit_operation_nn()`.
- **Dependencies:** screen NPU capability fields (`nn_core_version`, SRAM sizes), coeff builders (`*_v7/v8`), command emit/state writes.
- **Integration role:** Converts normalized `etna_operation` into coefficient BO + config BO + command emission for NN execution.
- **Risks:** Heavy reliance on undocumented/partially known register semantics and magic fields; quantization/math rounding choices affect model accuracy; many architecture/version conditionals.
- **Study notes:** Distinguish model-lowering transforms (shape/weights) from runtime config emission (addresses/cache/tiling/scales).

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml_nn.h`
- **Purpose:** Declarations for NN tiling, coefficient packing, lowering, compile, and emit entry points.
- **Important symbols/config:** version-specific APIs (`*_v7`, `*_v8`) and shared lowering functions.
- **Dependencies:** `etnaviv_ml.h`, context types.
- **Integration role:** Interface boundary between orchestrator (`ml.c`) and NN backend implementations.
- **Risks:** Version split requires strict dispatch by `nn_core_version`; wrong path gives incompatible coefficient/config format.
- **Study notes:** Good index file to locate NN backend responsibilities quickly.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml_nn_v7.c`
- **Purpose:** NN core v7-specific tiling and coefficient compression/packing pipeline (including zero-run-length encoding).
- **Important symbols/config:** `etna_ml_calculate_tiling_v7()`, `calculate_zrl_bits()`, `write_core_*()` variants (`_6`, `_interleaved`, `_sequential`), `etna_ml_create_coeffs_v7()`, `wb_stream`/bit append helpers.
- **Dependencies:** NPU core info (`nn_core_count`, buffer depths, `nn_zrl_bits`), operation tensor/weight data from lowering stage.
- **Integration role:** Produces compressed coefficient BO and per-core size header consumed by NN v7 hardware path.
- **Risks:** Bitstream packing is error-prone; size/alignment miscalc can desynchronize decoder; heuristic ZRL search may be expensive.
- **Study notes:** Understand three writing modes by input channel layout and special handling for pointwise/addition paths.

### FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml_nn_v8.c`
- **Purpose:** NN core v8-specific tiling and advanced coefficient encoding using fixed-codebook Huffman-style stream plus headers.
- **Important symbols/config:** `etna_nn_header_v8`, `etna_ml_calculate_tiling_v8()`, encoder pipeline (`encode_byte`, `emit_pair`, `encoder_flush`), symbol-map derivation (`calculate_symbol_map`, `sort_map`), `fill_weights`, `fill_biases`, `etna_ml_create_coeffs_v8()`.
- **Dependencies:** util math/log helpers, core info, subgraph operations/weights/biases.
- **Integration role:** Generates v8 coefficient BO format (header + encoded streams + corrected biases) and cache-size output for config programming.
- **Risks:** Complex staged bitstream protocol with pipeline latency and flush markers is easy to break; ZRL/Huffman interactions include special-case vendor behavior (`customer_id == 0x99`).
- **Study notes:** Read the long decoder/encoding comment first; then map implementation steps to that protocol (symbol map -> pair encoding -> tail flush/alignment).

