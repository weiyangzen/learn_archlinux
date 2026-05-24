# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc5c0qmd.h

Source group: `group-021680-2acf640be9df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc5b0.h`

**Purpose**
- Defines class `NVC5B0_VIDEO_DECODER` (`0xC5B0`) method IDs, bitfields, and decoder/OS error codes for NVDEC-style video decode command streams.

**Important symbols/configuration**
- Control flow/sync: `NVC5B0_EXECUTE`, `NVC5B0_SEMAPHORE_*`, `NVC5B0_CTX_SWITCH`, `NVC5B0_SET_WATCHDOG_TIMER`.
- Codec selection: `NVC5B0_SET_APPLICATION_ID_ID_*` and `NVC5B0_SET_CONTROL_PARAMS_CODEC_TYPE_*` (MPEG1/2/4, VC1, H264, VP8, HEVC, VP9).
- Buffer wiring: many `SET_*_OFFSET` registers for picture luma/chroma refs, slice offsets, history, coloc, status, codec-specific scratch/probability/filter buffers.
- Error taxonomy: OS-level (`NVC5B0_OS_ERROR_*`, interrupts) plus large codec-specific decode error families (`H264_*`, `VC1_*`, `MPEG12_*`, `MPEG4_*`, `DEC_ERROR_*`).

**Dependencies**
- No includes in this header; relies on surrounding code/macros that consume `FIELD hi:lo` style defines.

**Integration role**
- Used by command submission code to build decode pushbuffers and by status/error handling paths to interpret returned failure codes.

**Risks**
- Wrong codec/application ID pairing can route to incorrect firmware path.
- Many raw 32-bit offsets: alignment/size mistakes can trigger `INVALID_DMA_PAGE`, bitstream-empty, or buffer-too-small errors.
- Reserved bits/fields appear throughout; setting them non-zero may cause undefined behavior.

**Study notes**
- Treat this as a decode ABI map: group methods into sync, global control, common buffers, then codec-specific buffers.
- Build a lookup table from numeric error to subsystem (OS vs codec stage) for faster debugging.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc5b5.h`

**Purpose**
- Defines `TURING_DMA_COPY_A` class (`0xC5B5`) methods/bitfields for copy-engine DMA blits and optional semaphore/interrupt behavior.

**Important symbols/configuration**
- Core launch descriptor: `NVC5B5_LAUNCH_DMA` with transfer type, layout (pitch/blocklinear), semaphore type, interrupt type, reduction ops, L2 bypass flags, VPR mode.
- Addressing/config: `OFFSET_IN/OUT_{UPPER,LOWER}`, `PITCH_IN/OUT`, `LINE_LENGTH_IN`, `LINE_COUNT`.
- Memory target selection: `SET_SRC_PHYS_MODE`, `SET_DST_PHYS_MODE` (local FB vs coherent/noncoherent sysmem).
- Format remap path: `SET_REMAP_CONST_{A,B}`, `SET_REMAP_COMPONENTS`, block size and src/dst geometry/origin controls.

**Dependencies**
- Includes `nvtypes.h`.

**Integration role**
- Backend for GPU-side copies/format remaps in nouveau: buffer/image moves, layout conversions, and synchronization via semaphores.

**Risks**
- Bitfield-heavy launch word is easy to mispack (layout/type/reduction interactions).
- Physical vs virtual source/destination type mismatch can break copies.
- Blocklinear parameter mismatches (GOB sizes/origins) can silently corrupt image data.

**Study notes**
- Decode `LAUNCH_DMA` once into a helper struct in research notes; most behavioral bugs come from that single method word.
- Compare with compute class DMA-style fields for common semaphore/reduction semantics.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc5b7.h`

**Purpose**
- Defines `NVC5B7_VIDEO_ENCODER` (`0xC5B7`) command interface: methods, context/sync controls, buffer bindings, control params, and encoder errors.

**Important symbols/configuration**
- App/codec roles: `SET_APPLICATION_ID_ID_NVENC_*` (H264/VP8/H265/VP9/RC/OFS).
- Execution and sync: `EXECUTE`, `SEMAPHORE_*`, `CTX_SAVE_AREA`, `CTX_SWITCH`, watchdog.
- Input/output surfaces/buffers: extensive `SET_IN_REF_PIC*_{LUMA,CHROMA}`, current pic, coloc/mepred, RC data, bitstream output, status/task-status buffers.
- Encoding controls: `SET_CONTROL_PARAMS` flags (ME-only, slice stats, subframe mode, RC stat read/write, RC mode).
- Error set: OS errors/interrupts plus encoder family errors (shown for H264 in this header).

**Dependencies**
- No explicit include here; uses unsigned-suffixed constants (`U`) and field macros.

**Integration role**
- Serves as the low-level ABI for NVENC job submission and status harvesting in nouveau.

**Risks**
- Large buffer map increases chance of swapped luma/chroma or wrong ref index binding.
- Context save/restore fields (`ASID`, restore bits) are sensitive; bad values can produce hard-to-diagnose context failures.
- Subframe/RC flags likely interact; invalid combinations may produce bad output or firmware errors.

**Study notes**
- Organize by pipeline stage: refs in, setup/control, execute, outputs/status.
- Keep a per-codec minimal required binding checklist before `EXECUTE`.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc5c0.h`

**Purpose**
- Auto-generated register/method header for `TURING_COMPUTE_A` class (`0xC5C0`), covering compute dispatch control, caches, QMD submission, perf counters, and synchronization.

**Important symbols/configuration**
- Queue/dispatch plumbing: `SET_OBJECT`, `SEND_PCAS_*`, `SET_INLINE_QMD_ADDRESS_*`, `LOAD_INLINE_QMD_DATA(i)`, class/QMD version checks.
- Memory/copy helpers: `LAUNCH_DMA`, `LOAD_INLINE_DATA`, destination block/geometry and pitch methods.
- Cache/consistency controls: multiple invalidate methods for shader/instruction/texture/sampler/sked caches (with and without WFI), shader cache control.
- Resource windows/pools: shader local/shared memory windows, tex sampler/header pools, bindless texture slot.
- Scheduling/partitioning: SCG controls, SM timeout, compute scheduling parameters, local memory throttling controls.
- Profiling/debug: PM triggers, perfmon transfer, shader performance counter programming, trap/report semaphore controls.

**Dependencies**
- Includes `nvtypes.h`.
- Comment marks it as auto-generated by NVIDIA class tooling (`sw_header.pl`).

**Integration role**
- Central command-set definition used by nouveau compute path for kernel launch setup, cache policy, synchronization, and performance instrumentation.

**Risks**
- Very broad surface area with many reserved/spare methods; accidental writes can cause undefined behavior.
- Cache invalidate ordering mistakes can produce stale code/data bugs.
- Version mismatch (`SET/CHECK_*_VERSION`) can break QMD compatibility.

**Study notes**
- Split study by functional blocks: dispatch/QMD, memory ops, cache control, scheduling, perf/debug.
- Cross-reference with `clc5c0qmd.h` for end-to-end launch semantics.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc5c0qmd.h`

**Purpose**
- Auto-generated bitfield map for Queue Meta Data layout `QMDV02_03` (multi-word structure) used by `C5C0` compute dispatch.

**Important symbols/configuration**
- Queue pointers/flow: `OUTER_*`, `INNER_*`, overflow/sticky bits, queue size/address/entry size.
- Scheduling/dependency: group ID, dependent QMD pointer/type, scheduling PCAS requirements, coalescing period.
- CTA/kernel shape: CTA raster dims, thread dimensions, queue entries per CTA, shared memory limits, register counts, barrier count.
- Program/CB binding: program address/prefetch fields, constant buffer valid/address/size/invalidate fields.
- Sync/release: dual release semaphore descriptors (`RELEASE0/1_*`) with reduction op/format/enable/size/payload.
- Cache policy flags embedded in QMD (texture/shader/instruction invalidations) and SM disable masks/debug IDs.

**Dependencies**
- Uses `MW(x:y)` multi-word field notation; comments explicitly reference `nvmisc.h` `DRF_VAL_MW()` helpers for manipulation.

**Integration role**
- Defines the in-memory launch descriptor format consumed by GPU micro-scheduler; software must pack these fields correctly before submit.

**Risks**
- Multi-word bit packing is error-prone (bit ranges exceed 32 bits).
- Incorrect QMD version/major fields or invalid CB/program addresses can fail dispatch or cause silent misexecution.
- Hardware-only fields exist; software should avoid touching undocumented HW-only/reserved areas.

**Study notes**
- Build/verify a serializer with explicit word/bit tests for representative fields (program address, CTA dims, release semaphores).
- Keep a “required minimum fields for simple grid launch” subset to reduce setup mistakes.

