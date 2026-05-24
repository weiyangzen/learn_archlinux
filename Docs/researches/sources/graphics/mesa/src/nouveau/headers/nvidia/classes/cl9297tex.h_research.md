# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9297tex.h

Source group: `group-021671-67d6eda833ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl90b5.h`
**Purpose**
- Defines method IDs/bitfields for `GF100_DMA_COPY` class (`0x90B5`), a copy engine interface for blit/DMA-style transfers.

**Important symbols/config**
- Core launch/config: `NV90B5_LAUNCH_DMA`, `NV90B5_ADDRESSING_MODE`, `NV90B5_OFFSET_*`, `NV90B5_PITCH_*`, `NV90B5_LINE_*`.
- Tiling/block-linear controls: `SET_{SRC,DST}_BLOCK_SIZE`, `GOB_HEIGHT`, memory layout bits in `LAUNCH_DMA`.
- Synchronization/flow: `SET_SEMAPHORE_*`, `SET_RENDER_ENABLE_*`, `SET_WATCHDOG_TIMER`.
- Remap path: `SET_REMAP_CONST_{A,B}`, `SET_REMAP_COMPONENTS` (swizzle/component routing).

**Dependencies**
- `nvtypes.h` for NVIDIA fixed-width types/macros conventions.

**Integration role**
- Used by Nouveau pushbuf emitters to program copy-engine jobs across pitch/blocklinear resources, including format remap and semaphore signaling.

**Risks**
- Wrong bitfield packing can corrupt memory or produce silent copy corruption.
- Addressing mode mismatches (virtual/physical, FB/sysmem target) can fault.
- Missing semaphore/interrupt configuration can cause hangs or race conditions.

**Study notes**
- Treat this as hardware contract, not logic code.
- Start from `LAUNCH_DMA` + src/dst layout fields, then trace required pre-state (offset/pitch/extent/semaphore).


## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl90c0.h`
**Purpose**
- Auto-generated register/method header for `FERMI_COMPUTE_A` class (`0x90C0`).

**Important symbols/config**
- Queue/control: `SET_OBJECT`, `NO_OPERATION`, `WAIT_FOR_IDLE`, `SEND_GO_IDLE`, `PM_TRIGGER`.
- Compute launch setup: CTA dims/counts (`SET_CTA_*`), `SET_CTA_PROGRAM_START`, `LAUNCH`, `BEGIN_GRID`/`END_GRID`.
- Memory/caches: shader local/shared memory windows/sizes, `INVALIDATE_*_CACHE*`, constant buffer load/bind.
- Resource binding: texture sampler/header binding, pool base/max (`SET_TEX_*_POOL_*`), `UNBIND_ALL`.
- Advanced paths: `LOAD_GA_TO_VA_MAPPING_ENTRY`, `SET_SU_LD_ST_TARGET_*`, performance counter controls, MME macro calls.

**Dependencies**
- `nvtypes.h`; consumed by command submission code that emits class methods.

**Integration role**
- Primary method map for Fermi compute channel programming (kernel launch, resource binding, cache coherency, perf instrumentation).

**Risks**
- Cache invalidation ordering errors can yield stale data or nondeterminism.
- Incorrect CTA/register/shared-memory limits can trigger launch failures/hardware exceptions.
- Format/layout mismatches in SU/LD/ST targets can break typed surface operations.

**Study notes**
- Group methods by lifecycle: bind state → invalidate/sync → launch → report/semaphore.
- The `FALCONxx`/`SPARE_NOOPxx` ranges are typically low-level/firmware-facing and easy to misuse.


## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl91c0.h`
**Purpose**
- Auto-generated method header for `FERMI_COMPUTE_B` class (`0x91C0`), closely related to `0x90C0` with generation/feature deltas.

**Important symbols/config**
- Same overall domains as `cl90c0.h`: launch, binding, cache control, constant buffers, SU/LD/ST targets, perf counters, MME calls.
- Notable deltas visible here:
- `SET_TEX_HEADER_EXTENDED_DIMENSIONS` exists (`0x02e0`).
- `SET_L1_CONFIGURATION` includes `32KB` option.
- `SET_SHADER_CONTROL` adds FP32 NaN behavior bits.
- `SET_CTA_RASTER_SIZE_B` includes `WIDTH_UPPER`.
- Wider ref-count fields in some launch/wait methods.

**Dependencies**
- `nvtypes.h`; integrated by chipset-specific compute path selection.

**Integration role**
- Compute method ABI for a newer/variant Fermi compute class where driver code must pick `90C0` vs `91C0` correctly.

**Risks**
- Assuming `90C0` and `91C0` are identical can cause subtle misprogramming.
- Field-width differences (`REF_CNT`, raster size pieces) can truncate values.
- New shader-control semantics can change numerical behavior if not explicitly set.

**Study notes**
- Best read as “90C0 baseline + targeted extensions/behavior changes”.
- Audit shared emit paths for hardcoded field masks copied from `90C0`.


## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9297tex.h`
**Purpose**
- Defines texture header and texture sampler descriptor bit layouts (`NV9297_*`), including both legacy and Version 2 header schemas.

**Important symbols/config**
- Texture header v1: `TEXHEAD0..7` (format/component typing/swizzle, address/layout, dimensions, mip/aniso controls).
- Texture header v2: `TEXHEADV2_0..7` (adds resource-view/multisample/min-LOD and high bits for dimensions).
- Sampler state: `TEXSAMP0..7` (address modes, compare func, filters, LOD clamp/bias, border color).

**Dependencies**
- Macro-only descriptor schema; no runtime logic. Consumed by code that packs GPU texture/sampler descriptors.

**Integration role**
- Shared encoding contract between Mesa/Nouveau texture state and GPU hardware descriptor fetch path.

**Risks**
- Component size/data-type/swizzle mismatches lead to wrong sampled values.
- Blocklinear/pitch and GOB geometry mistakes can produce addressing corruption.
- V1 vs V2 header confusion can break MSAA/resource-view behavior.

**Study notes**
- Read in three passes: format typing, memory layout/extent, sampling/filtering.
- Keep a per-format mapping table when debugging texture decode bugs.


## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla040.h`
**Purpose**
- Auto-generated methods for `KEPLER_INLINE_TO_MEMORY_A` class (`0xA040`), an inline-data-to-memory transfer engine.

**Important symbols/config**
- Transfer geometry/destination: `LINE_LENGTH_IN`, `LINE_COUNT`, `OFFSET_OUT*`, `PITCH_OUT`, `SET_DST_*`.
- Execution: `LAUNCH_DMA` with completion/interrupt/semaphore/reduction/sysmembar controls.
- Inline payload: repeated writes to `LOAD_INLINE_DATA`.
- Sync/control: notify/wait/idle/render-enable, I2M semaphore registers.

**Dependencies**
- `nvtypes.h`; used by push command generators for I2M uploads.

**Integration role**
- Efficient path for uploading immediate data into GPU memory/images without a separate source buffer object.

**Risks**
- Wrong line/pitch/block-size config can mis-stride writes.
- Reduction mode misuse changes semantics from copy to atomic-like reduction.
- Completion/semaphore mode mistakes can cause unsignaled work or ordering bugs.

**Study notes**
- Verify destination layout bits and origin fields first; then validate launch completion mode against caller sync expectations.


## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla06f.h`
**Purpose**
- Defines `KEPLER_CHANNEL_GPFIFO_A` class (`0xA06F`): channel control registers, GPFIFO entry format, and DMA pushbuffer method encoding.

**Important symbols/config**
- Control structs:
- `NvA06FControl` fields like `Put/Get/Reference/GPGet/GPPut` model ring progress/state.
- Channel methods: `SET_OBJECT`, `SEMAPHORE*`, `MEM_OP_*`, `SET_REFERENCE`, `YIELD`, `FB_FLUSH`, interrupts.
- GPFIFO entries: `GP_ENTRY0/1` (`GET`, `LENGTH`, `PRIV`, `LEVEL`, `SYNC`, opcode).
- Pushbuffer packet formats: incrementing/non-incrementing/one-increment/immediate/subdevice-mask/end-segment opcodes.

**Dependencies**
- `nvtypes.h`; tightly coupled to PBDMA/FIFO hardware docs and command streamer.

**Integration role**
- Foundational command submission ABI: everything else (compute/copy/3D class methods) is transported through these packet formats/channels.

**Risks**
- Packet encoding errors can desynchronize parser, causing hangs or illegal-method traps.
- Privilege/sync bits (`PRIV`, `SYNC_WAIT`) are safety-critical.
- Memory ops (TLB/L2/sysmembar) are easy to misuse and can create hard-to-reproduce coherency bugs.

**Study notes**
- Learn this header before class-specific ones: it explains how methods are delivered.
- Debug flow usually starts from `Put/Get` movement, then decode GPFIFO entries and DMA opcodes.

