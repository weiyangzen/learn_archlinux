# Research: sources/gaming/wine/dlls/wined3d/cs_uav_clear_1d_array_float_code.hlsl

Source group: `group-019729-e6bf031803e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/cs.c`
- **Purpose:** Core WineD3D command-stream implementation. Encodes API calls into CS packets, executes them on single-threaded, multithreaded, or deferred contexts, and maintains device state transitions.
- **Important symbols/config:**
  - `enum wined3d_cs_op` + per-op packet structs define the binary command protocol.
  - `wined3d_cs_op_handlers[]` dispatch table maps opcode to executor.
  - Context ops vtables: `wined3d_cs_st_ops`, `wined3d_cs_mt_ops`, `wined3d_deferred_context_ops`.
  - Queue constants and packet helpers (`WINED3D_INITIAL_CS_SIZE`, `wined3d_cs_packet`, `wined3d_next_cs_packet()`).
- **Dependencies:** `wined3d_private.h`, `wined3d_gl.h`; adapter backends (`adapter_ops`, `decoder_ops`), context acquisition, resource/query objects, Win32 sync (`CreateEvent`, `Interlocked*`, `NtWait*`).
- **Integration role:** Bridge between frontend device-context calls and backend GL/VK execution; also hosts command-list recording/replay, deferred uploads, query polling, and decoder command submission (`WINED3D_CS_OP_DECODE`).
- **Risks:**
  - Concurrency-heavy queue/event logic (spin/wait, dual queues) is sensitive to races/ordering bugs.
  - Manual reference/bind-count management across many opcodes is error-prone.
  - Deferred context destruction looks suspicious: `HeapFree(..., deferred->uploads[i].resource)` likely frees wrong pointer.
  - Busy-spin paths (`wined3d_cs_mt_finish`, queue space waits) may impact CPU usage.
- **Study notes:** Read as paired `emit_*` (producer thread) vs `exec_*` (CS thread). Track lifetime through `reference_*`, `packet_incref/decref`, and command-list transfer paths.

---

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_1d_array_float_code.hlsl`
- **Purpose:** Compute kernel clearing `RWTexture1DArray<float4>` UAV regions.
- **Important symbols/config:** `u_info { clear_value, dst_offset, dst_extent }`, `[numthreads(64,1,1)]`, bounds check on `thread_id.x`.
- **Dependencies:** HLSL compute runtime; bound UAV `dst`.
- **Integration role:** One typed/dimensional variant used by WineD3D UAV clear pipeline.
- **Risks:** Assumes dispatch `y/z` dimensions map array slices correctly; no explicit guard for `thread_id.y`.
- **Study notes:** Writes `dst[int2(offset.x + x, y)]`.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_1d_array_uint_code.hlsl`
- **Purpose:** UInt variant of 1D-array UAV clear (`RWTexture1DArray<uint4>`).
- **Important symbols/config:** Same layout as float variant, `uint4 clear_value`, `[numthreads(64,1,1)]`.
- **Dependencies:** Same binding model, integer-typed UAV.
- **Integration role:** Used when clear value/format path is integer.
- **Risks:** Same dispatch/slice assumptions as float variant.
- **Study notes:** Logic is identical except integer data path.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_1d_float_code.hlsl`
- **Purpose:** Clear `RWTexture1D<float4>` ranges.
- **Important symbols/config:** `[numthreads(64,1,1)]`, `dst[offset.x + thread_id.x]`.
- **Dependencies:** 1D texture UAV binding.
- **Integration role:** Float typed 1D clear backend shader.
- **Risks:** Requires caller to dispatch enough threads for extent.
- **Study notes:** `dst_extent.y` exists in struct but unused for 1D.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_1d_uint_code.hlsl`
- **Purpose:** Integer variant for `RWTexture1D<uint4>`.
- **Important symbols/config:** Same as float 1D kernel with `uint4`.
- **Dependencies:** Integer UAV format compatibility.
- **Integration role:** Selected for uint clear path.
- **Risks:** Same as float 1D kernel.
- **Study notes:** Simple scalar-index clear loop via dispatch threads.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_2d_array_float_code.hlsl`
- **Purpose:** Clear `RWTexture2DArray<float4>` regions.
- **Important symbols/config:** `[numthreads(8,8,1)]`, `all(thread_id.xy < dst_extent.xy)`.
- **Dependencies:** 2D-array UAV binding, dispatch over x/y plus array layer in `thread_id.z`.
- **Integration role:** Float 2D-array clear kernel.
- **Risks:** Layer index taken directly from `thread_id.z`; caller must constrain dispatch depth.
- **Study notes:** Writes `dst[int3(offset.xy + xy, z)]`.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_2d_array_uint_code.hlsl`
- **Purpose:** UInt version of 2D-array clear.
- **Important symbols/config:** Same geometry as float variant; `uint4 clear_value`.
- **Dependencies:** Integer typed UAV.
- **Integration role:** Integer path for array texture clears.
- **Risks:** Same layer-dispatch assumption.
- **Study notes:** Structure matches float variant exactly except type.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_2d_float_code.hlsl`
- **Purpose:** Clear `RWTexture2D<float4>` regions.
- **Important symbols/config:** `[numthreads(8,8,1)]`, per-thread xy bounds check.
- **Dependencies:** 2D UAV binding.
- **Integration role:** Float 2D clear path.
- **Risks:** No z usage; dispatch z>1 would be redundant/undefined by caller contract.
- **Study notes:** Straight per-pixel write inside rectangular extent.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_2d_uint_code.hlsl`
- **Purpose:** Integer variant for 2D UAV clear.
- **Important symbols/config:** Same as float 2D with `uint4`.
- **Dependencies:** Integer UAV support.
- **Integration role:** Uint clear kernel for 2D textures.
- **Risks:** Same dispatch correctness requirements.
- **Study notes:** Keeps shared ABI (`u_info`) across variants.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_3d_float_code.hlsl`
- **Purpose:** Clear `RWTexture3D<float4>` regions.
- **Important symbols/config:** `[numthreads(8,8,1)]`; bounds check only on `xy`; write index `int3(offset.xy,0)+thread_id.xyz`.
- **Dependencies:** 3D UAV and caller-provided z dispatch.
- **Integration role:** Float 3D clear backend.
- **Risks:** `dst_extent` is `int2`; no explicit z bound guard in shader, so z safety relies fully on dispatch sizing.
- **Study notes:** z extent is implicit in dispatch rather than constants.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_3d_uint_code.hlsl`
- **Purpose:** Uint variant of 3D clear (`RWTexture3D<uint4>`).
- **Important symbols/config:** Same indexing model and threadgroup as float 3D.
- **Dependencies:** Integer 3D UAV path.
- **Integration role:** Integer-format 3D clear support.
- **Risks:** Same missing explicit z bounds check.
- **Study notes:** Mirrors float 3D kernel behavior exactly.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_buffer_float_code.hlsl`
- **Purpose:** Clear `RWBuffer<float4>` range.
- **Important symbols/config:** `[numthreads(128,1,1)]`, linear index from `dst_offset.x + thread_id.x`.
- **Dependencies:** Structured/raw UAV buffer bound as `RWBuffer<float4>`.
- **Integration role:** Float buffer clear path, likely chosen for throughput with larger X group size.
- **Risks:** Caller must match extent/dispatch to avoid overrun.
- **Study notes:** `dst_extent.x` is only active bound; y component unused.

## `sources/gaming/wine/dlls/wined3d/cs_uav_clear_buffer_uint_code.hlsl`
- **Purpose:** Uint variant of buffer clear (`RWBuffer<uint4>`).
- **Important symbols/config:** Same as float buffer kernel with `uint4`.
- **Dependencies:** Integer UAV buffer typing.
- **Integration role:** Integer clear path for UAV buffers.
- **Risks:** Same dispatch-dependent bounds safety.
- **Study notes:** Uniform ABI consistency simplifies host-side constant setup.

---

## `sources/gaming/wine/dlls/wined3d/decoder.c`
- **Purpose:** WineD3D video decoder subsystem, currently focused on DXVA-style H.264 decode backed by Vulkan Video (`KHR_video_queue` / `KHR_video_decode_h264`).
- **Important symbols/config:**
  - Base object `struct wined3d_decoder` with decoder buffers (`bitstream`, `parameters`, `matrix`, `slice_control`) and feedback state lock.
  - Ops tables: `wined3d_null_decoder_ops`, `wined3d_decoder_vk_ops`.
  - Vulkan implementation `struct wined3d_decoder_vk`: session, session memory, decode ACB/semaphores, DPB/output images, slot mapping.
  - `MAX_VK_DECODE_REFERENCE_SLOTS` fixed to 16 per DXVA H.264 ref constraints.
- **Dependencies:** `wined3d_private.h`, `wined3d_vk.h`, DXVA structs (`DXVA_PicParams_H264`, matrices/slices), Vulkan video session/parameters/decode APIs, CS integration via `wined3d_cs_emit_decode()`.
- **Integration role:** Converts DXVA buffers into Vulkan video decode commands, manages reference-slot translation, blits decoded NV12 planes into output texture, and exposes status feedback via `wined3d_decoder_extension()`.
- **Risks:**
  - Scope is narrow: codec/profile support is effectively H.264 + NV12 only.
  - Many `FIXME` fields are filled heuristically; correctness may depend on driver tolerance.
  - Status reporting is synthetic (command-submitted, not true decode completion).
  - Suspicious control flow: `wined3d_decoder_vk_create_image()` returns `false` when `view == NULL`, but some call sites pass `NULL` intentionally for layered images.
  - Complex lifetime/synchronization (aux command buffers + semaphores + main CB) can regress under heavy concurrent use.
- **Study notes:** Follow decode path in order:
  1. `begin_frame` / buffer writes / `wined3d_decoder_decode()`
  2. CS op `WINED3D_CS_OP_DECODE` from `cs.c`
  3. `wined3d_decoder_vk_decode()` and `wined3d_decoder_vk_decode_h264()`
  4. Session params creation, reference-slot mapping, `vkCmdDecodeVideoKHR`, output blit, feedback update.

