# Research: sources/multimedia/ffmpeg/libswscale/vulkan/vulkan_glslang.c

Source group: `group-023623-6e9b0a6883c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/vulkan/Makefile`
- **Purpose:** Build wiring for `libswscale` Vulkan backend objects and cleanup targets.
- **Important symbols/config:** `OBJS-$(CONFIG_VULKAN)`, `OBJS-$(CONFIG_LIBSHADERC)`, `OBJS-$(CONFIG_LIBGLSLANG)`, `clean::` with `$(CLEANSUFFIXES)`.
- **Dependencies:** Build-time config flags decide whether core Vulkan ops and GLSL compiler adapters are compiled.
- **Integration role:** Ensures Vulkan swscale path is linked when Vulkan is enabled; compiler-specific bridge objects are optional.
- **Risks:** Mis-set config flags can compile core Vulkan path without GLSL compiler support (or vice versa), reducing backend availability.
- **Study notes:** Entry point for understanding which backend variants exist in this directory.

## `sources/multimedia/ffmpeg/libswscale/vulkan/ops.c`
- **Purpose:** Core Vulkan swscale execution backend: context init, shader generation/compile (SPIR-V assembly or GLSL->SPIR-V), buffer setup, dispatch, synchronization, and backend registration.
- **Important symbols/config:**  
  - Context lifecycle: `ff_sws_vk_init`, `ff_sws_vk_uninit`, `ff_sws_vk_device_ref`, `FFVulkanOpsCtx`.  
  - Execution object: `VulkanPriv` (exec pool, shader, data buffers, src/dst representation).  
  - Runtime path: `process()` creates image views, updates descriptors, inserts barriers, dispatches compute, waits.  
  - Shader builders: `add_ops_spirv` (manual SPIR-V via `spvasm.h`) and `add_ops_glsl` (generated GLSL compiled by shaderc/glslang).  
  - Backend exports: `backend_spirv`, `backend_glsl` gated by compile-time macros.
- **Dependencies:** `libavutil` Vulkan helpers (`ff_vk_*`), swscale op graph (`SwsOpList`/`SwsOp`), optional SPIR-V headers and shader compiler libs (`CONFIG_LIBSHADERC`, `CONFIG_LIBGLSLANG`).
- **Integration role:** Converts abstract swscale op lists into GPU compute shaders and runs them on Vulkan images (`AV_PIX_FMT_VULKAN`).
- **Risks:**  
  - `create_filter_buf()` fail path returns `0` after error cleanup, likely masking allocation/map failures.  
  - SPIR-V buffer is fixed (`16 KiB`); complex op lists may overflow and fail at `spi_end`.  
  - Several op modes return `ENOTSUP` (interlaced, fractional read/write, some filtered RW), so feature coverage is partial.  
  - Heavy use of descriptor/index bookkeeping (`nb_const_ids`, dither indices, linear op offsets) is correctness-sensitive.
- **Study notes:** Read in order: `compile()` -> `add_ops_spirv`/`add_ops_glsl` -> `process()`. This gives full compile-time and runtime pipeline flow.

## `sources/multimedia/ffmpeg/libswscale/vulkan/ops.h`
- **Purpose:** Public/private interface for Vulkan swscale ops context.
- **Important symbols/config:** `FFVulkanOpsCtx` (holds `FFVulkanContext`, queue family, optional `FFVkSPIRVCompiler*`), `ff_sws_vk_init`, `ff_sws_vk_device_ref`.
- **Dependencies:** `libavutil/vulkan.h`, `../swscale.h`, optional `libavutil/vulkan_spirv.h`.
- **Integration role:** Shared contract between swscale core and Vulkan backend implementation.
- **Risks:** Conditional `spvc` field means code must stay aligned with feature macros across translation units.
- **Study notes:** Minimal but key for ownership/lifetime boundaries of Vulkan state in `SwsContext`.

## `sources/multimedia/ffmpeg/libswscale/vulkan/spvasm.h`
- **Purpose:** Lightweight in-tree SPIR-V binary emitter (instruction writers, ID management, helpers/macros).
- **Important symbols/config:** `SPICtx`, `spi_init/spi_end`, `spi_get_id`, variadic helpers (`COUNT_ARGS`, `SPI_ARGS`), large set of `spi_Op*` encoders and templated macros.
- **Dependencies:** SPIR-V enums/opcodes from either `spirv-headers` or `spirv/unified1`; FFmpeg utilities (`intreadwrite`, `avassert`, `FFALIGN`).
- **Integration role:** Enables `ops.c` to build compute shaders without external GLSL compiler at runtime.
- **Risks:**  
  - Manual opcode encoding is brittle; subtle word-count/opcode mistakes can invalidate shaders.  
  - Buffer overflow is tracked via `overwrite` and surfaced late by negative `spi_end`, so callers must handle carefully.  
  - Some code patterns rely on macro argument tricks; hard to maintain/debug.
- **Study notes:** Treat as a constrained assembler DSL; map each helper to SPIR-V spec opcodes when auditing correctness.

## `sources/multimedia/ffmpeg/libswscale/vulkan/vulkan.c`
- **Purpose:** Local compilation unit wrapper that includes shared Vulkan utility implementation.
- **Important symbols/config:** `#include "libavutil/vulkan.c"`.
- **Dependencies:** Directly pulls `libavutil` Vulkan C implementation into this target.
- **Integration role:** Reuses common Vulkan helper implementation in this library build context.
- **Risks:** Include-C pattern can complicate symbol visibility/ODR expectations if build wiring is changed.
- **Study notes:** No local logic; behavior is defined in included `libavutil` source.

## `sources/multimedia/ffmpeg/libswscale/vulkan/vulkan_glslang.c`
- **Purpose:** Wrapper TU for GLSLang-backed SPIR-V compiler integration.
- **Important symbols/config:** `#include "libavutil/vulkan_glslang.c"`.
- **Dependencies:** Enabled when GLSLang path is built (`CONFIG_LIBGLSLANG`).
- **Integration role:** Provides compiler backend used by `add_ops_glsl()` path.
- **Risks:** Same include-C maintenance caveats; availability fully depends on build config/library presence.
- **Study notes:** Implementation details live in `libavutil` counterpart, not here.

## `sources/multimedia/ffmpeg/libswscale/vulkan/vulkan_shaderc.c`
- **Purpose:** Wrapper TU for shaderc-backed SPIR-V compiler integration.
- **Important symbols/config:** `#include "libavutil/vulkan_shaderc.c"`.
- **Dependencies:** Enabled when shaderc path is built (`CONFIG_LIBSHADERC`).
- **Integration role:** Alternative compiler backend for `add_ops_glsl()` compile step.
- **Risks:** Same include-C coupling and config sensitivity as GLSLang variant.
- **Study notes:** Useful to compare with GLSLang backend for compiler behavior differences, but logic is external to this file.

