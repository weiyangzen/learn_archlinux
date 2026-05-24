# Research: sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-blit-dsp-filter.c

Source group: `group-025604-9a55e23c1b5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/dmabuf.h`
- Purpose: Thin abstraction for DMA-BUF sync_file import/export so Vulkan code can bridge implicit and explicit sync.
- Important symbols/config: `DMA_BUF_SYNC_READ/WRITE/RW`; API: `dmabuf_check_sync_file_import_export`, `dmabuf_import_sync_file`, `dmabuf_export_sync_file`.
- Dependencies: `spa_log`; Linux DMA-BUF ioctl semantics (but header avoids direct kernel-header dependency for flags).
- Integration role: Called by `vulkan-utils.c` to decide/use implicit-sync interop path.
- Risks: Contract requires `dmabuf_export_sync_file` return `-1` on error; implementations must honor this strictly.
- Study notes: This is wlroots-derived compatibility glue, not a full DMA-BUF API.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/dmabuf_fallback.c`
- Purpose: Non-Linux / unsupported fallback implementation.
- Important symbols/config: `dmabuf_check_sync_file_import_export` always `false`; import/export log hard errors.
- Dependencies: `spa_log_error`, SPA result/string helpers.
- Integration role: Keeps build portable while disabling sync_file path.
- Risks: `dmabuf_export_sync_file` returns `false` (0) though header says error is `-1`; could be misinterpreted as valid fd `0`.
- Study notes: Behavior intentionally pessimistic; callers should tolerate missing interop.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/dmabuf_linux.c`
- Purpose: Linux implementation of DMA-BUF sync_file import/export via ioctls.
- Important symbols/config: Kernel-version gate (`>= 5.20.0`), fallback local definitions for `DMA_BUF_IOCTL_{IMPORT,EXPORT}_SYNC_FILE`.
- Dependencies: `<linux/dma-buf.h>`, `uname`, `drmIoctl` (libdrm), SPA logging/error strings.
- Integration role: Enables implicit-sync interop in Vulkan buffer sync path.
- Risks: Version-based capability check is heuristic; kernel backports/variants can violate assumption.
- Study notes: Uses `drmIoctl` on dma-buf fd directly; errors are logged with errno mapping.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/meson.build`
- Purpose: Build recipe for `spa-vulkan` plugin.
- Important symbols/config: `spa_vulkan_sources` list; conditional compile of `dmabuf_linux.c` vs `dmabuf_fallback.c`; always links `libdrm`.
- Dependencies: `spa_dep`, `vulkan_dep`, `mathlib`, `drm`.
- Integration role: Produces shared SPA plugin exposing multiple Vulkan node factories.
- Risks: `libdrm` is unconditional even when fallback dmabuf path is chosen.
- Study notes: Linux header/system check controls runtime sync interop availability at compile-time granularity.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/pixel-formats.c`
- Purpose: Map SPA video format IDs to bytes-per-pixel metadata.
- Important symbols/config: `pixel_infos[]`; `get_pixel_format_info(format, info)`.
- Dependencies: SPA format constants/macros.
- Integration role: Used for SHM stride/size math in raw-format paths.
- Risks: Limited format table; unsupported format causes negotiation/runtime failure.
- Study notes: Centralized bpp logic avoids duplicated per-node hardcoding.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/pixel-formats.h`
- Purpose: Header for pixel format metadata lookup.
- Important symbols/config: `struct pixel_format_info { uint32_t bpp; }`, `get_pixel_format_info`.
- Dependencies: stdint/stdbool.
- Integration role: Shared by blit/compute utils and node format setup.
- Risks: No include guard (relies on include discipline / possible indirect protection).
- Study notes: Semantics are byte-oriented (not bits).

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/plugin.c`
- Purpose: SPA plugin entrypoint exposing Vulkan factories.
- Important symbols/config: `spa_handle_factory_enum`; four factories: compute source/filter, blit filter, blit dsp filter.
- Dependencies: SPA plugin and logging headers.
- Integration role: Discovery surface for PipeWire to instantiate Vulkan nodes.
- Risks: Factory order is ABI-observable for index-based enumeration.
- Study notes: Minimal dispatcher; no runtime feature gating here.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/utils.c`
- Purpose: Shared SPA format enumeration/build helpers (DSP/raw + DMA-BUF modifier negotiation view).
- Important symbols/config: `find_EnumFormatInfo`, `build_dsp_EnumFormat`, `build_raw_EnumFormat`.
- Dependencies: SPA POD builder + video param constants; `vulkan-types.h` structures.
- Integration role: Common negotiation logic reused by compute/blit paths.
- Risks: `index` underflow sentinel logic (`uint32_t -1`) is compact but hard to reason about; high maintenance risk.
- Study notes: Enumerates modifier-capable variants before SHM variants.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/utils.h`
- Purpose: Declarations for shared format helpers.
- Important symbols/config: APIs for enum lookup and POD format object construction.
- Dependencies: `vulkan-types.h`, SPA pod builder.
- Integration role: Lightweight interface between node implementations and format utility logic.
- Risks: No explicit nullability contracts for outputs.
- Study notes: Intended to keep node files focused on SPA node lifecycle.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-blit-dsp-filter.c`
- Purpose: SPA node implementing Vulkan blit filter for DSP F32 RGBA video.
- Important symbols/config: `impl`/`port`/`buffer` structs, SPA node methods, rwlock-based render sync, two-stream `vulkan_blit_state`.
- Dependencies: SPA node APIs, pthread rwlock, `vulkan-blit-utils`, `pixel-formats`.
- Integration role: Real-time transform node negotiating DSP format, buffers, metadata, and invoking `spa_vulkan_blit_process`.
- Risks: `CHECK_PORT` only checks `port_id<1`; direction argument ignored; modifier-fixation condition uses XOR expression that is easy to get wrong semantically.
- Study notes: Supports DMABUF + SHM; DMABUF path can set `SPA_PORT_FLAG_CAN_ALLOC_BUFFERS`.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-blit-filter.c`
- Purpose: Generalized blit filter supporting both DSP and raw video subtypes.
- Important symbols/config: Adds `port_set_raw_format`, subtype-aware format/buffer/stride handling.
- Dependencies: Same base as DSP variant plus `get_pixel_format_info` for raw stride math.
- Integration role: Main conversion/scaling blit node for mixed raw/dsp pipelines.
- Risks: Same `CHECK_PORT`/XOR-fixation pattern; per-frame `pthread_rwlock_tryrdlock` can return `-EBUSY` causing transient stalls.
- Study notes: Output chunk stride computed differently for raw (bpp*width) vs dsp (position stride).

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-blit-utils.c`
- Purpose: Core Vulkan blit engine: buffer import/export, command recording/submission, sync interop, format enumeration.
- Important symbols/config: `spa_vulkan_blit_{use_buffers,process,fixate_modifier,...}`; `runImportSync`, `runCommandBuffer`, `runExportSync`.
- Dependencies: Vulkan API + external memory/semaphore extensions, SPA logging, shared `vulkan-utils` and format helpers.
- Integration role: Execution backend used by blit node frontends.
- Risks: Frequent `vkDeviceWaitIdle` in process path hurts throughput/latency; `MAX_STREAMS=2` and `DMABUF_MAX_PLANES=1` constrain format flexibility.
- Study notes: Uses queue-family ownership transfer (`VK_QUEUE_FAMILY_FOREIGN_EXT`) for external DMA-BUF images.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-blit-utils.h`
- Purpose: Public interface/state structs for blit backend.
- Important symbols/config: `vulkan_pass`, `vulkan_stream`, `vulkan_blit_state`, lifecycle and process APIs.
- Dependencies: Vulkan headers, SPA buffer/video/node/pod, shared `vulkan-utils.h`.
- Integration role: Contract between node implementations and blit engine.
- Risks: Header declares `spa_vulkan_blit_ready/cleanup` not implemented in shown C file (API drift risk).
- Study notes: `vulkan_pass` carries per-frame sync fd + command resources.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-compute-filter.c`
- Purpose: SPA node applying compute shader to input video and producing output video.
- Important symbols/config: Two ports, DSP-only format, `state.constants` frame/time updates, calls to `spa_vulkan_compute_process`.
- Dependencies: SPA node stack, `vulkan-compute-utils`.
- Integration role: Filter node frontend around compute backend.
- Risks: Requires `position` for dimensions/stride; uses same XOR-style modifier fixation expression; full-stop/re-init behavior on buffer clears can be expensive.
- Study notes: In `impl_init`, stream mapping is inverted (`port0->stream1`, `port1->stream0`) intentionally matching descriptor binding roles.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-compute-source.c`
- Purpose: Live SPA source node generating frames via compute shader on timerfd schedule.
- Important symbols/config: timer (`spa_source` + timerfd), `FRAMES_TO_TIME`, `make_buffer`, `on_output`, single output port.
- Dependencies: SPA loop/system/timer APIs, compute backend, CLOCK_MONOTONIC.
- Integration role: Producer node (`Video/Source`, `SPA_KEY_NODE_DRIVER=true`) for procedural Vulkan-generated frames.
- Risks: Timer-driven scheduling assumes valid framerate in `position`; missing/invalid position can break timing/stride.
- Study notes: Uses async callback (`spa_node_call_ready`) rather than pulling work only in `process`.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-compute-utils.c`
- Purpose: Vulkan compute backend: descriptors/pipeline/shader loading, buffer import/export, dispatch, sync fencing.
- Important symbols/config: `createDescriptors`, `createComputePipeline`, `updateDescriptors`, `runCommandBuffer`, `spa_vulkan_compute_*`.
- Dependencies: Vulkan compute + external memory/sync extensions, SPA logging, shared utils + pixel format helpers.
- Integration role: Shared engine for compute filter/source nodes.
- Risks: `vkDeviceWaitIdle` in `spa_vulkan_compute_process` serializes GPU work; shader path is runtime file path and can fail deployment-time.
- Study notes: Descriptor convention is binding 0 output storage image, bindings 1..N sampled inputs.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-compute-utils.h`
- Purpose: Compute backend API and state definitions.
- Important symbols/config: `push_constants`, `vulkan_compute_state`, stream buffer-id state machine (`pending/current/busy/ready`), lifecycle APIs.
- Dependencies: Vulkan + SPA headers + `vulkan-utils.h`.
- Integration role: ABI boundary between SPA node wrappers and compute engine.
- Risks: Declares `spa_vulkan_compute_cleanup` but implementation not shown (potential stale API).
- Study notes: `WORKGROUP_SIZE` fixed at 32; dispatch dimensions derived with ceil(width/32,height/32).

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-types.h`
- Purpose: Common Vulkan plugin type definitions/constants.
- Important symbols/config: `MAX_BUFFERS 16`, `DMABUF_MAX_PLANES 1`, `buffer_type_caps`, `vulkan_base`, format/modifier/buffer structs.
- Dependencies: Vulkan, SPA buffer/node.
- Integration role: Shared foundational types across all Vulkan plugin modules.
- Risks: `DMABUF_MAX_PLANES=1` excludes multi-plane YUV DMA-BUF workflows.
- Study notes: `vulkan_base.implicit_sync_interop` toggles dma-buf sync strategy globally.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-utils.c`
- Purpose: Low-level Vulkan utility layer: device init, memory/image helpers, dmabuf import/export, format/modifier discovery, syncfd bridging.
- Important symbols/config: `VK_CHECK_RESULT*` usage, `vulkan_base_init`, `vulkan_format_infos_init`, `vulkan_{import,create}_dmabuf`, sync helpers.
- Dependencies: Vulkan core + external memory/sync extensions, POSIX fd/mmap/poll, SPA logging, `dmabuf.h`.
- Integration role: Core primitive library used by compute/blit backends.
- Risks: Selects first physical device only; fence wait fallback polls DMA-BUF fd with fixed 1s timeout; potential resource leaks if partial failures happen around image/view creation paths.
- Study notes: Implements modifier filtering to exportable color-attachment capable formats and tracks `max_extent` per modifier.

## FILE: `sources/multimedia/pipewire/spa/plugins/vulkan/vulkan-utils.h`
- Purpose: Public declarations/macros for Vulkan helper layer.
- Important symbols/config: error-handling macros (`VK_CHECK_RESULT`, `CHECK`), I/O structs (`vulkan_write_pixels_info`, etc.), dmabuf fixation/import APIs.
- Dependencies: Vulkan, SPA buffer/node/types.
- Integration role: Shared include for all Vulkan backend C files.
- Risks: Macro-heavy style depends on local `s` variable name; easy to misuse in new code blocks/functions.
- Study notes: Centralizes conversion + synchronization helper function contracts across plugin modules.

