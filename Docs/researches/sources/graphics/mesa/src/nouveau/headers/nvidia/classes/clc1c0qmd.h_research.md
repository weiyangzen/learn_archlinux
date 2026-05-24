# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc1c0qmd.h

Source group: `group-021678-0f7aa16006d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc1c0qmd.h`

**Purpose**
- Auto-generated bitfield definitions for NVIDIA compute Queue Meta Data (QMD) packets for class `C1C0`.
- Encodes kernel launch, queueing, scheduling, cache policy, constant buffers, semaphores, and HW scheduler-private fields.

**Important symbols/configuration**
- Versioned layouts: `NVC1C0_QMDV01_07_*`, `NVC1C0_QMDV02_00_*`, `NVC1C0_QMDV02_01_*`.
- Queue pointers/flow control: `OUTER_*`, `INNER_*`, `CIRCULAR_QUEUE_*`, `QUEUE_ENTRIES_PER_CTA_MINUS_ONE`.
- Execution config: `PROGRAM_OFFSET`, `CTA_RASTER_*`, `CTA_THREAD_DIMENSION*`, `REGISTER_COUNT`, `SHARED_MEMORY_SIZE`, `BARRIER_COUNT`.
- Memory/cache controls: multiple `INVALIDATE_*_CACHE`, `CWD_MEMBAR_TYPE`, `RELEASE_MEMBAR_TYPE`.
- Sync/release: `SEMAPHORE_RELEASE_ENABLE0/1`, `RELEASE0_*`, `RELEASE1_*` (address, reduction op/format, payload).
- Constant buffers: `CONSTANT_BUFFER_VALID(i)`, `CONSTANT_BUFFER_ADDR_*`, `CONSTANT_BUFFER_SIZE*`.

**Dependencies**
- Relies on multiword bitfield macro semantics `MW(x:y)` and downstream helpers like `DRF_VAL_MW()` (not defined here).
- Consumed by Nouveau/NVIDIA command-building code that packs raw QMD memory.

**Integration role**
- Contract header between software launch descriptors and GPU firmware/hardware schedulers.
- Version-specific macros let runtime choose correct packing per GPU/QMD format generation.

**Risks**
- Using wrong QMD version silently mispacks fields because bit offsets differ across `01_07`, `02_00`, `02_01`.
- Many reserved/HW-only fields (`QMD_RESERVED_*`, `HW_ONLY_*`) are easy to clobber; should be preserved/zeroed per spec.
- Size/encoding differences like `CONSTANT_BUFFER_SIZE` vs `CONSTANT_BUFFER_SIZE_SHIFTED4` can cause bad addressing.

**Study notes**
- First identify where runtime selects QMD version, then trace packing of: program offset, CTA dims, register/shared memory, semaphore release.
- Compare field moves across versions, especially resume/dependent pointer and HW-only block placement.

---

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc36f.h`

**Purpose**
- Register/method definitions for `VOLTA_CHANNEL_GPFIFO_A` (`0xC36F`) user channel class.
- Describes pushbuffer/GPFIFO control structure and DMA method encoding.

**Important symbols/configuration**
- Class ID/type alias: `VOLTA_CHANNEL_GPFIFO_A`, `NVC36F_TYPEDEF`.
- Control MMIO layout struct: `Nvc36fControl` with `Put/Get/Reference`, hi parts, `GPGet/GPPut`.
- Synchronization methods: `SEMAPHOREA/B/C/D`, `SEM_ADDR_*`, `SEM_PAYLOAD_*`, `SEM_EXECUTE`, `NON_STALL_INTERRUPT`.
- Memory ops: `MEM_OP_A/B/C/D` for membars, TLB invalidation, replay cancel, L2 invalidation/flush, access-counter clear.
- Scheduling/control: `WFI`, `YIELD`, `CLEAR_FAULTED`, `SET_OBJECT`.
- GPFIFO entry format: `NVC36F_GP_ENTRY*` fields (fetch, get, privilege, level, length, sync/opcode).
- DMA method formats: incrementing/non-incrementing/immediate/end-segment encodings.

**Dependencies**
- Includes `nvtypes.h` for `NvU32`.
- Assumes bitfield extraction helpers/macros used elsewhere in Nouveau/NVIDIA stack.
- Comments reference hardware docs (`dev_pbdma.ref`, `dev_ram.ref`).

**Integration role**
- Core interface for channel submission: host writes put pointers and pushbuffer methods, PBDMA consumes them.
- Bridges user-space command streams to engine object methods and synchronization primitives.

**Risks**
- Field reuse in `MEM_OP_C` is operation-dependent; same bits mean different things for different opcodes.
- Ordering constraint: `MEM_OP_D` must follow `MEM_OP_A/B/C`; violating sequence changes behavior.
- Address fields often omit low bits (`31:2` style), so alignment errors are easy.

**Study notes**
- Trace one end-to-end submission path: fill GP entry, update `Put/PutHi`, then decode semaphore and membar methods.
- Build a matrix of `MEM_OP_D_OPERATION_*` values and valid companion fields in A/B/C.

---

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc397tex.h`

**Purpose**
- Auto-generated texture header and sampler bitfield definitions for class family `C397`.
- Defines packed layouts for multiple texture header variants and sampler state words.

**Important symbols/configuration**
- Header families: blocklinear (`TEXHEAD_BL_*`), blocklinear color-key (`BLCK_*`), 1D buffer (`1D_*`), pitch (`PITCH_*`), pitch color-key (`PITCHCK_*`).
- Shared format enums: extensive `*_COMPONENTS_SIZES_*` list covering uncompressed, BCn, ETC2/EAC, ASTC, depth/stencil formats.
- Channel typing/remap: `R/G/B/A_DATA_TYPE`, `X/Y/Z/W_SOURCE`, `PACK_COMPONENTS`.
- Layout/addressing: `ADDRESS_BITS*`, `HEADER_VERSION`, GOB/block geometry (`GOBS_PER_BLOCK_*`, `TILE_WIDTH_IN_GOBS`, `GOB3D`), pitch bits.
- Sampling quality controls in headers: anisotropy spread/func/bias, mip clamp/bias, multisample count, normalized coords.
- Sampler words (`TEXSAMP0..7`): addressing modes, compare func, min/mag/mip filters, reduction filter, LOD clamps, border color.

**Dependencies**
- Uses `MW(...)` multiword bitfield convention; packing/extraction logic is external.
- Consumed by texture/image descriptor builders in Nouveau and by shader/sampler state setup paths.

**Integration role**
- Canonical source of hardware-accurate descriptor encoding for texture/sampler state emission.
- Needed for translating API texture views/samplers into GPU descriptor memory.

**Risks**
- Very high duplication across header families; easy to accidentally use wrong namespace (`BL` vs `PITCH` vs `1D`).
- `HEADER_VERSION` must match chosen layout variant; mismatch corrupts descriptor interpretation.
- Many packed address/pitch fields drop low bits and split high bits, making alignment/overflow bugs likely.
- Reserved bits are numerous; writing nonzero may cause undefined behavior on some chips.

**Study notes**
- Start by mapping each API resource type to one header family and `TEXTURE_TYPE` value.
- Create quick reference tables for format enum, address split, and anisotropy/filter fields to reduce copy/paste errors.

---

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc3b5.h`

**Purpose**
- Method definitions for `VOLTA_DMA_COPY_A` class (`0xC3B5`), the copy/BLIT engine command interface.
- Covers launch control, source/destination addressing/layout, remap, and synchronization signaling.

**Important symbols/configuration**
- Core launch method: `NVC3B5_LAUNCH_DMA` with transfer type, pipeline mode, flush, semaphore/interrupt behavior, layout/type flags, L2 bypass, VPR mode.
- Address/size setup: `OFFSET_IN/OUT_{UPPER,LOWER}`, `PITCH_IN/OUT`, `LINE_LENGTH_IN`, `LINE_COUNT`.
- Physical memory modes: `SET_SRC_PHYS_MODE`, `SET_DST_PHYS_MODE` (FB/coherent sysmem/noncoherent sysmem + kind).
- Synchronization: `SET_SEMAPHORE_*`, payload, render-enable gating.
- Remap path: `SET_REMAP_CONST_{A,B}`, `SET_REMAP_COMPONENTS` (src channel swizzle, const inject, component counts).
- Blocklinear geometry for 2D/3D copies: `SET_{SRC,DST}_BLOCK_SIZE`, dimensions, layers, origins.

**Dependencies**
- Includes `nvtypes.h`.
- Used by command stream emitters for copy engine classes; requires generic method-packing helpers.

**Integration role**
- Implements GPU-side memory copy/format-conversion operations used by buffer/image uploads, resolves, and blits.
- Often serves as backend for transfer paths when graphics/compute engines are not used directly.

**Risks**
- `LAUNCH_DMA` is dense; invalid flag combinations (layout, phys/virtual type, multi-line/remap) can yield faults or silent bad copies.
- Blocklinear parameters must match actual surface tiling; wrong GOB geometry corrupts data.
- Semaphore reduction/sign settings can produce unexpected sync values if payload format assumptions are wrong.

**Study notes**
- For debugging, decode every `LAUNCH_DMA` bit alongside the current src/dst setup to spot incompatible combinations.
- Keep separate templates for common modes: linear-to-linear, blocklinear-to-linear, remap-enabled format conversion.

