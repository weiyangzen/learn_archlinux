# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video_bsp.c

Source group: `group-021071-db4d5ad345f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/meson.build)
- **Purpose:** Build definition for Gallium `nouveau` driver static library and exported dependency bundle.
- **Key symbols/config:** `files_libnouveau` (core + nv30/nv50/nvc0/video/xml headers), `libnouveau = static_library(...)`, `driver_nouveau = declare_dependency(...)`, `-DGALLIUM_NOUVEAU`.
- **Dependencies:** links `libnouveauwinsys`; depends on `libdrm`, Mesa util/NIR headers, nouveau codegen, nvidia headers.
- **Integration role:** Central aggregation point for all nouveau driver source families and generated code.
- **Risks/study notes:** Any missing/extra file in `files_libnouveau` causes silent feature skew across GPU generations.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_buffer.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_buffer.c)
- **Purpose:** Buffer resource lifecycle, CPU map/unmap strategy, migration (USER/GART/VRAM), scratch upload paths.
- **Key symbols/config:** `struct nouveau_transfer`, `nouveau_buffer_transfer_map/unmap`, `nouveau_buffer_allocate/reallocate/release_gpu_storage`, `nouveau_buffer_migrate`, `nouveau_scratch_*`, status flags and `valid_buffer_range`.
- **Dependencies:** `nouveau_mm` allocator, `nouveau_fence` deferred free and sync, winsys BO map/wait/copy hooks via `nouveau_context` (`copy_data`, `push_data`, `push_cb`), Gallium util ranges/transfers.
- **Integration role:** Core CPU/GPU coherency bridge for almost all buffer-backed state (VBO/IB/const/video staging).
- **Risks/study notes:** High complexity around map flags (`DISCARD`, `UNSYNCHRONIZED`, `DONTBLOCK`) and fence state; easy regression surface for stalls or stale-data bugs.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_buffer.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_buffer.h)
- **Purpose:** Public buffer/resource definitions and APIs for nouveau Gallium backend.
- **Key symbols/config:** `struct nv04_resource`, status bits (`GPU_READING`, `GPU_WRITING`, `DIRTY`, `USER_PTR`, `USER_MEMORY`), `NOUVEAU_BUFFER_STATUS_REALLOC_MASK`.
- **Dependencies:** Gallium `pipe_resource`, util range/transfer APIs, fence/mm/winsys types.
- **Integration role:** Shared contract used by screen/context/video/generation-specific code.
- **Risks/study notes:** `domain==0` dual-use (CPU-only/cache) is subtle; correctness depends on consistent status bit transitions.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_context.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_context.h)
- **Purpose:** Defines per-context state and backend function hooks.
- **Key symbols/config:** `struct nouveau_context`, transfer/upload hooks (`copy_data`, `push_data`, `push_cb`), `invalidate_resource_storage`, scratch ring (`NOUVEAU_MAX_SCRATCH_BUFS`), `vbo_dirty`, frame stats update helper.
- **Dependencies:** `pipe_context`, winsys objects, fences, screen.
- **Integration role:** Runtime glue between draw/state paths and common resource/fence code.
- **Risks/study notes:** Scratch buffer ownership rules are strict; consumers must not unref returned BOs.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_debug.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_debug.h)
- **Purpose:** Lightweight debug flag and print macros.
- **Key symbols/config:** `NOUVEAU_DEBUG_*` masks, `NOUVEAU_ERR`, `NOUVEAU_DBG`; compile-time `#define NOUVEAU_DEBUG 0`.
- **Dependencies:** stdio + Mesa `u_debug`.
- **Integration role:** Optional diagnostics for shader/program paths.
- **Risks/study notes:** With `NOUVEAU_DEBUG` fixed to `0`, `NOUVEAU_DBG` is effectively disabled unless rebuilt/overridden in source.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_fence.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_fence.c)
- **Purpose:** Fence object lifecycle, sequencing, wait/signalled checks, deferred work execution.
- **Key symbols/config:** `_nouveau_fence_emit/update/wait/ref/next`, `nouveau_fence_work`, states `AVAILABLE..SIGNALLED`, per-screen fence list with lock.
- **Dependencies:** screen fence backend callbacks (`emit/update`), pushbuf kick, BO wait/map, util time/debug.
- **Integration role:** Synchronization backbone for buffer/resource deferred frees and CPU/GPU hazard control.
- **Risks/study notes:** Locking discipline is critical; mixed refcount/list transitions under lock are a primary bug hotspot.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_fence.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_fence.h)
- **Purpose:** Fence type definitions and API surface.
- **Key symbols/config:** `struct nouveau_fence`, `struct nouveau_fence_list`, work queue node, state constants.
- **Dependencies:** util list + mutex + pipe fence handle.
- **Integration role:** Shared interface for screen/context/resource code to sync and defer operations.
- **Risks/study notes:** Exposes both locked and unlocked helpers; misuse can cause races/deadlocks.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_gldefs.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_gldefs.h)
- **Purpose:** Enum translation helpers from Gallium/Mesa pipeline enums to numeric GL-style constants used in command setup.
- **Key symbols/config:** `nvgl_blend_func/eqn`, `nvgl_logicop_func`, `nvgl_comparison_op`, `nvgl_polygon_mode`, `nvgl_stencil_op`, `nvgl_primitive`.
- **Dependencies:** Gallium/Mesa enum constants.
- **Integration role:** Reduces duplicated switch logic in state emit code.
- **Risks/study notes:** Unknown/default cases silently map to fallback constants, which can mask upstream enum mismatches.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_heap.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_heap.c)
- **Purpose:** Simple linked-list heap allocator implementation.
- **Key symbols/config:** `nouveau_heap_init/alloc/free/destroy`; alloc carves from tail of free node, free merges adjacent free blocks.
- **Dependencies:** `nouveau_heap.h`, libc alloc/free.
- **Integration role:** Legacy/general-purpose suballocation helper.
- **Risks/study notes:** O(n) scans and fragmentation behavior; no locking (caller must serialize).

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_heap.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_heap.h)
- **Purpose:** Heap data structure contract and invariants.
- **Key symbols/config:** `struct nouveau_heap` (`prev/next`, `start/size`, `in_use`, `priv`) and API declarations.
- **Dependencies:** none beyond C types.
- **Integration role:** Documents usage convention relied on by allocator users.
- **Risks/study notes:** Invariants (no adjacent free nodes, first node sentinel) must be preserved by all callers.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_mm.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_mm.c)
- **Purpose:** GPU memory manager with slab/bucket suballocation and fallback direct BO alloc for large sizes.
- **Key symbols/config:** `MM_MIN_ORDER=7`, `MM_MAX_ORDER=21`, per-order `mm_bucket` (`free/used/full` lists + lock), `nouveau_mm_allocate/free/create/destroy`.
- **Dependencies:** nouveau BO API, util lists/atomic/mutex, screen/winsys debug globals.
- **Integration role:** Primary suballocator feeding buffer allocations in VRAM/GART and staging paths.
- **Risks/study notes:** Allocation granularity and slab-size heuristics trade memory waste vs churn; failures in `mm_slab_new` path can cascade into map/transfer failures.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_mm.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_mm.h)
- **Purpose:** MM API and allocation token type used for deferred free.
- **Key symbols/config:** `struct nouveau_mm_allocation { priv, offset; }`, `nouveau_mm_allocate/free/free_work`.
- **Dependencies:** nouveau device/bo config forward declarations.
- **Integration role:** Abstraction boundary between resource code and slab internals.
- **Risks/study notes:** `priv` is opaque slab pointer; lifetime must be managed through fence-delayed free when GPU may still read/write.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_screen.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_screen.c)
- **Purpose:** Screen/device initialization, pushbuf/channel setup, memory managers, fence plumbing, shader disk cache, UUIDs, SVM setup.
- **Key symbols/config:** `nouveau_screen_init/fini`, `nouveau_pushbuf_create/destroy`, `nouveau_query_memory_info`, `transfer_pushbuf_threshold`, `vidmem_bindings/sysmem_bindings`, optional env/debug (`NOUVEAU_MESA_DEBUG`, `NOUVEAU_DISABLE_FENCES`, `NOUVEAU_SVM`).
- **Dependencies:** libdrm nouveau, nvif classes, Mesa util/disk_cache/GLSL singleton, fence/mm/buffer modules.
- **Integration role:** Top-level backend bootstrap used by nv30/nv50/nvc0 screen creators.
- **Risks/study notes:** Error paths span kernel objects + mmap cutout + channel/client/pushbuf; cleanup ordering must remain exact.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_screen.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_screen.h)
- **Purpose:** Screen struct definition, stats macros, and shared screen-level declarations.
- **Key symbols/config:** `struct nouveau_screen` fields for device/channel/fence/mm/cache/SVM; `NOUVEAU_DRV_STAT*` macros; `NV_VRAM_DOMAIN`.
- **Dependencies:** pipe screen, atomic/memory util, fence header.
- **Integration role:** Cross-module state container for context/resource/video paths.
- **Risks/study notes:** Driver statistics are debug-build dependent (`NDEBUG` guard), so behavior/metrics differ by build type.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_video.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_video.c)
- **Purpose:** Legacy NV31/NV84 MPEG decode path and video-buffer helpers for Gallium video API.
- **Key symbols/config:** decoder creation (`nouveau_create_decoder`), macroblock command builders (`nouveau_vpe_mb_*`), buffer/sampler/surface helpers, chipset/profile gating.
- **Dependencies:** Gallium video (`pipe_video_codec`, `vl_video_buffer`), nouveau pushbuf/bufctx, XML register macros, buffer resources.
- **Integration role:** Implements IDCT/MC decode for older chipsets and integrates decode buffers into generic pipe resource flow.
- **Risks/study notes:** Many hardcoded assumptions/asserts (frame motion, surface slots <=8); likely fragile on edge streams/interlace cases.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_video.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_video.h)
- **Purpose:** Types and helper macros for legacy MPEG decode implementation.
- **Key symbols/config:** `struct nouveau_video_buffer`, `struct nouveau_decoder`, bind-slot constants, `nouveau_vpe_write`, `PUSH_MTHDl`, subchannel macros.
- **Dependencies:** winsys, generated `nv17_mpeg.xml.h`/`nv31_mpeg.xml.h`/`nv_object.xml.h`.
- **Integration role:** Shared state and command emit helpers used by `nouveau_video.c`.
- **Risks/study notes:** Macro-heavy push methods hide relocation details; misuse can break command stream validation.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video.c)
- **Purpose:** VP3/VP4/VP5-era video decode support: buffers, firmware probing/loading, capability reporting.
- **Key symbols/config:** `nouveau_vp3_video_buffer_create`, `nouveau_vp3_load_firmware`, `firmware_present`, `nouveau_vp3_screen_get_video_param`, `nouveau_vp3_screen_video_supported`.
- **Dependencies:** filesystem firmware files under `/lib/firmware/nouveau`, nvif class probing, pipe video descriptors/formats.
- **Integration role:** Screen-level video capability gate and common buffer/decode lifetime logic for VP3-family decoders.
- **Risks/study notes:** Runtime behavior depends on external firmware presence and exact chipset branching; missing firmware degrades support silently to unsupported caps.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video.h)
- **Purpose:** Data model and helper math for VP3 decoder pipeline.
- **Key symbols/config:** `struct nouveau_vp3_decoder`, queue depth macros, memory layout constants (`SLICE_SIZE`, `VP_OFFSET`, `COMM_OFFSET`), helpers (`mb`, `nouveau_vp3_ycbcr_offsets`, `nouveau_vp3_inter_sizes`).
- **Dependencies:** winsys, Gallium video structs, util video helpers.
- **Integration role:** Shared contract consumed by BSP/VP stage implementations.
- **Risks/study notes:** Several fields are reverse-engineered/implicit; comments indicate uncertainty around some buffers/flags.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video_bsp.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video_bsp.c)
- **Purpose:** BSP-side command/parameter packing for MPEG12/VC1/H264 bitstream preprocessing.
- **Key symbols/config:** codec-specific picparm fillers, `nouveau_vp3_bsp_begin/next/end`, `strparm_bsp` layout and end-marker insertion.
- **Dependencies:** VP3 decoder state, pipe picture descriptors.
- **Integration role:** Produces per-frame BSP payload in BO memory for later VP/PPP stages.
- **Risks/study notes:** Struct layout must exactly match hardware/firmware expectations; minor packing mistakes can produce decode corruption with no compile-time signal.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video_vp.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_vp3_video_vp.c)
- **Purpose:** VP-stage parameter filling and reference-frame bookkeeping for MPEG12/VC1/H264.
- **Key symbols/config:** `nouveau_vp3_vp_caps`, codec-specific `fill_picparm_*_vp`, `nouveau_vp3_handle_references`, H264 field/ref metadata handling.
- **Dependencies:** VP3 decoder core structs, pipe picture descriptors.
- **Integration role:** Converts Gallium descriptors into VP firmware parameter blocks and keeps decode-reference slots coherent.
- **Risks/study notes:** Reference-slot reuse logic is correctness-critical; interlaced/field order handling is complex and easy to regress.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_winsys.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nouveau_winsys.h)
- **Purpose:** Common winsys helpers/macros for pushbuf packet emission, BO map/wait wrappers, and transfer flag conversion.
- **Key symbols/config:** `PUSH_*` helpers, `BEGIN_NV04/NI04`, `BO_MAP/BO_WAIT`, `NOUVEAU_MIN_BUFFER_MAP_ALIGN`, resource private flags.
- **Dependencies:** libdrm nouveau types, screen/fence lock, Gallium map flags.
- **Integration role:** Widely used thin abstraction ensuring push/bo operations occur under screen fence lock.
- **Risks/study notes:** Header inlines encode locking policy; bypassing these wrappers can introduce subtle fence races.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv17_mpeg.xml.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv17_mpeg.xml.h)
- **Purpose:** Autogenerated register/bitfield definitions for NV17 MPEG command stream.
- **Key symbols/config:** `NV17_MPEG_CMD_*`, MV/MB header encodings, opcode constants.
- **Dependencies:** Generated from `rnndb` XML (rules-ng-ng).
- **Integration role:** Used by legacy decode command builders in `nouveau_video.c`.
- **Risks/study notes:** Generated constants are authoritative for packet encoding; manual edits should be avoided.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv31_mpeg.xml.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv31_mpeg.xml.h)
- **Purpose:** Autogenerated NV31/NV84 MPEG object register offsets and field masks.
- **Key symbols/config:** DMA slots (`DMA_CMD/DATA/IMAGE`), image offsets, format/pitch/exec/query registers.
- **Dependencies:** Generated rnndb headers.
- **Integration role:** Used during decoder object setup and command submission in `nouveau_video.c`.
- **Risks/study notes:** Register mismatches across chipset classes can break decode init.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv_m2mf.xml.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv_m2mf.xml.h)
- **Purpose:** Autogenerated M2MF copy engine register definitions (NV03/NV50 variants).
- **Key symbols/config:** in/out offsets, pitches, tiling mode/position, line count, format increment fields.
- **Dependencies:** rnndb-generated constants.
- **Integration role:** Shared by copy/upload paths elsewhere in nouveau driver families.
- **Risks/study notes:** Mostly declarative; correctness depends on users choosing class-appropriate fields.

## [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv_object.xml.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/nv_object.xml.h)
- **Purpose:** Autogenerated object class IDs and common method offsets for many GPU engines.
- **Key symbols/config:** `*_CLASS` identifiers (3D/compute/copy/video/etc), subchannel method constants; local note says `_CLASS` suffix was added to avoid macro conflicts.
- **Dependencies:** rnndb XML generation pipeline.
- **Integration role:** Central class/method constant source used by screen creation and engine object instantiation.
- **Risks/study notes:** This file intentionally diverges from raw generated naming; upstream regen must preserve local conflict-avoidance convention.

