# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc3c0qmd.h

Source group: `group-021679-702715c8732f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc3c0.h`

**Purpose**  
Auto-generated register/method map for `VOLTA_COMPUTE_A` (`0xC3C0`) class. It defines pushbuffer method addresses and bitfields used to drive Volta compute-class engines.

**Important symbols/configuration**  
- Core class/object control: `NVC3C0_SET_OBJECT`, `NVC3C0_SET_COMPUTE_CLASS_VERSION`, `NVC3C0_SET_QMD_VERSION`.
- Launch/data path: `NVC3C0_LAUNCH_DMA`, `NVC3C0_LOAD_INLINE_DATA`, `NVC3C0_LOAD_INLINE_QMD_DATA(i)`, `NVC3C0_SEND_PCAS_*`.
- Memory/caching controls: shader/texture/sampler cache invalidation methods, `*_NO_WFI` variants, render-enable gates.
- Sync/signaling: notify, semaphore/report semaphore, trap handler, WFI/idle methods.
- Perf/instrumentation: PM triggers, perf counters, snapshot counters, MME shadow scratch.

**Dependencies**  
- Includes `nvtypes.h` for base integer types.
- Relies on NVIDIA bitfield packing conventions/macros used elsewhere in driver code.

**Integration role**  
Defines the authoritative method constants used by Nouveau command emission for compute queue setup, kernel dispatch, synchronization, and cache control on Volta-class compute contexts.

**Risks**  
- Writing wrong bitfields can cause hangs, invalid-method faults, or silent mis-execution.
- `*_NO_WFI` invalidates can introduce ordering hazards if barriers are missing.
- Version fields (`COMPUTE_CLASS_VERSION`, `QMD_VERSION`) must match firmware/hardware expectations.

**Study notes**  
- Treat this as ABI: don’t hand-edit; regen from NVIDIA class description tooling.
- Group methods by function (dispatch, cache, sync, perf) when tracing command streams.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc3c0qmd.h`

**Purpose**  
Auto-generated bit layout for `NVC3C0` Queue Meta Data (QMD) version `02_02` (multi-word structure up to bit 2047).

**Important symbols/configuration**  
- Queue pointers/flow: `OUTER_*`, `INNER_*`, overflow/sticky flags.
- Scheduling/dependency: QMD group, dependent QMD pointer/type, queue/circular queue fields, PCAS requirements.
- Launch shape/resources: CTA raster/thread dimensions, register count, shared memory sizes, barrier count, SM disable masks.
- Program/CB bindings: program address/offset, constant buffer address/size/valid/invalidate.
- Completion signals: two release semaphore payload/address/reduction blocks (`RELEASE0`, `RELEASE1`).
- Cache invalidate flags embedded per-QMD.

**Dependencies**  
- Requires `MW(x:y)`-style multiword bitfield helpers and corresponding extract/insert macros (comment references `DRF_VAL_MW()` usage pattern).

**Integration role**  
Used when building raw QMD payloads consumed by compute scheduler/microcode for each dispatch entry.

**Risks**  
- Bit-position mistakes are easy due to 2K-bit layout and repeated patterns.
- Reserved/HW-only fields must be handled carefully to avoid undefined behavior.
- QMD version mismatch can break launch semantics across GPU generations.

**Study notes**  
- Start from semantic clusters (queue control, launch shape, memory, signaling) instead of linear bit order.
- Verify per-field width and signedness when implementing pack/unpack helpers.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc46f.h`

**Purpose**  
Class header for `TURING_CHANNEL_GPFIFO_A` (`0xC46F`): channel-level DMA pushbuffer/GPFIFO control and method format definitions.

**Important symbols/configuration**  
- MMIO control struct: `Nvc46fControl` (`Put/Get/Reference/GPGet/GPPut` plus high bits).
- Channel methods: `SET_OBJECT`, semaphore ops (`SEMAPHOREA..D` and `SEM_*`), WFI/YIELD, fault clear.
- Memory ops: `MEM_OP_A/B/C/D` for membar, TLB invalidate, replay cancel, L2 operations, access-counter clear.
- GPFIFO entry encoding: `GP_ENTRY0/1` fetch/get/length/sync/opcode.
- DMA method packet encoding: incrementing, non-incrementing, immediate, subdevice mask ops, end-segment.

**Dependencies**  
- Includes `nvtypes.h`.
- Expects driver-side bitfield macros and pushbuffer builders.

**Integration role**  
Defines low-level packet/method ABI for submitting work to Turing channels and handling synchronization/memory-ordering at command-processor boundary.

**Risks**  
- `MEM_OP_D MUST be preceded by MEM_OPs A-C`: ordering violation can cause incorrect MMU/L2 effects.
- Semaphore format/size/reduction misprogramming can corrupt sync primitives.
- Wrong opcode packing in DMA/GPFIFO entries can desynchronize command parsing.

**Study notes**  
- Distinguish channel semaphore path (`SEMAPHORE*`) vs generic `SEM_*` path.
- Keep a reference table for `MEM_OP_*` replay/ack/access-type combinations.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc4c0qmd.h`

**Purpose**  
Auto-generated QMD v`02_02` layout for class prefix `NVC4C0` (same multi-word style as `clc3c0qmd.h`).

**Important symbols/configuration**  
- Same major groups as `clc3c0qmd.h`: queue flow fields, dependency scheduling, CTA dimensions, register/shared-memory sizing, constant buffers, program address, dual release semaphore blocks, HW-only scheduler fields.

**Dependencies**  
- Depends on `MW()` multi-word bitfield conventions and helper macros for extraction/packing.

**Integration role**  
Acts as the per-class QMD field namespace for compute dispatch metadata emission on `C4C0` class hardware.

**Risks**  
- High copy-similarity with `clc3c0qmd.h` increases risk of cross-class mixups during refactors.
- Reserved/HW-only fields are easy to accidentally touch when zeroing/initializing buffers.

**Study notes**  
- Diff against `clc3c0qmd.h` to isolate true class-specific deltas (if any) before changing shared packers.
- Use generated-field names directly to reduce manual bit-offset mistakes.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc56f.h`

**Purpose**  
Class header for `AMPERE_CHANNEL_GPFIFO_A` (`0xC56F`), Ampere-generation counterpart to `clc46f.h`.

**Important symbols/configuration**  
- Same control struct model as Turing: `Put/Get/Reference/GPGet/GPPut`.
- Same broad method families: object binding, semaphores, `MEM_OP_*`, WFI/YIELD, fault clearing, DMA/GPFIFO packet formats.
- Notable addition in Ampere memory op A: `TLB_INVALIDATE_INVAL_SCOPE` with link/non-link TLB scope controls.

**Dependencies**  
- Includes `nvtypes.h`; relies on driver bitfield and packet-building helpers.

**Integration role**  
Primary channel submission ABI for Ampere command transport and cache/MMU synchronization from Nouveau.

**Risks**  
- Near-duplicate of `clc46f.h` can hide subtle generation differences (e.g., invalidate scope semantics, method availability).
- Incorrect TLB invalidate scope/replay combinations can cause stale translations or excessive flush cost.
- Command packet encoding errors still cause parser faults/hangs.

**Study notes**  
- Maintain explicit “Turing vs Ampere” delta docs for `MEM_OP_A/C/D`.
- Reuse shared encoders only where bit layout is proven identical.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc597tex.h`

**Purpose**  
Large auto-generated texture state definition header for class family `C597`: texture header layouts (blocklinear/pitch/1D buffer and color-key variants) plus texture sampler state bitfields.

**Important symbols/configuration**  
- Texture header families: `TEXHEAD_BL*`, `TEXHEAD_BLCK*`, `TEXHEAD_1D*`, `TEXHEAD_PITCH*`, `TEXHEAD_PITCHCK*`.
- Format/type enums: extensive `*_COMPONENTS_SIZES_*` list (uncompressed, BCn, ETC/EAC, ASTC, depth/stencil).
- Address/layout controls: address bits, GOB/block dimensions, pitch bits, texture type, mip/lod/aniso controls.
- View/coherency: resource-view coherency hash, min/max view mip levels.
- Sampler words: `TEXSAMP0..7` covering addressing modes, filter modes, compare/reduction, LOD clamps/bias, border colors.

**Dependencies**  
- Uses `MW()` multi-word bit indexing model for many header fields.
- Consumed with shared bitfield pack/unpack utilities elsewhere in the stack.

**Integration role**  
Canonical mapping for encoding texture descriptors and sampler descriptors uploaded to GPU-visible pools used by shader texture instructions.

**Risks**  
- Extremely large enum surface: wrong `COMPONENTS_SIZES` or data type causes subtle format reinterpretation bugs.
- Repeated near-identical blocks (BL vs PITCH vs color-key variants) are prone to copy/paste mapping errors.
- Address/pitch/GOB field mistakes can produce out-of-bounds fetches or corrupted sampling.

**Study notes**  
- Build validation tables by grouping formats (color, compressed, depth/stencil) rather than scanning raw defines.
- Verify descriptor writers against per-layout header-version selector fields to avoid mixing blocklinear/pitch encodings.

