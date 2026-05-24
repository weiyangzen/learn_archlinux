# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc097tex.h

Source group: `group-021676-2b54dc9bcdf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clb1c0qmd.h`

- **Purpose:** Auto-generated bitfield map for NVIDIA Queue Meta Data (QMD) layouts for compute scheduling, with two schema versions: `QMDV00_06` and `QMDV01_07`.
- **Important symbols/config:**  
  - Launch/control fields: `PROGRAM_OFFSET`, `CTA_RASTER_*`, `CTA_THREAD_DIMENSION*`, `REGISTER_COUNT`, `SHADER_LOCAL_MEMORY_*`, `BARRIER_COUNT`.  
  - Synchronization/release: `SEMAPHORE_RELEASE_ENABLE0/1`, `RELEASE{0,1}_ADDRESS_*`, `RELEASE{0,1}_REDUCTION_*`, `RELEASE_MEMBAR_TYPE`, `CWD_MEMBAR_TYPE`.  
  - Cache controls: `INVALIDATE_*_CACHE` flags (texture/sampler/data/shader/instruction/constant).  
  - Constant buffers: `CONSTANT_BUFFER_VALID(i)`, `CONSTANT_BUFFER_ADDR_*`, `CONSTANT_BUFFER_SIZE(i)`.
- **Dependencies:** Relies on `MW(high:low)` multi-word bitfield convention and downstream helpers (not defined here) to pack/unpack fields.
- **Integration role:** Hardware contract for building/parsing QMD payloads submitted to Pascal-class compute engines; versioned naming indicates strict ABI per QMD revision.
- **Risks:** Using wrong QMD version namespace, touching `QMD_RESERVED*` bits, or mismatching reduction/semaphore formats can cause silent scheduling faults or incorrect sync behavior.
- **Study notes:** Compare `V00_06` vs `V01_07` deltas (queue/circular-queue and dependency fields were expanded in `01_07`); treat this file as authoritative layout, not behavioral spec.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc06f.h`

- **Purpose:** Class/method definitions for `PASCAL_CHANNEL_GPFIFO_A` (`0xC06F`), including channel control struct, GP entry format, and pushbuffer DMA method encodings.
- **Important symbols/config:**  
  - Class and control: `PASCAL_CHANNEL_GPFIFO_A`, `Nvc06fControl` (`Put/Get/Reference/GPGet/GPPut` MMIO view).  
  - Sync/memory ops: `SEMAPHOREA..D`, `MEM_OP_A..D` (membar, MMU TLB invalidate, replay cancel, L2 ops).  
  - GP entry encoding: `NVC06F_GP_ENTRY0/1_*` (`FETCH`, `GET`, `LENGTH`, `SYNC`, `PRIV`, `OPCODE`).  
  - Pushbuffer method packet formats: `DMA_*` incrementing/non-incrementing/immediate/segment-end forms.
- **Dependencies:** Includes `nvtypes.h`; assumes shared bitfield extraction macros and host/PBDMA method submission path.
- **Integration role:** Defines how userspace/kernel encode commands into FIFO/pushbuffer packets for channel execution and synchronization.
- **Risks:** Ordering constraints matter (`MEM_OP_D MUST be preceded by A-C`); Tegra-only syncpoint methods are invalid on discrete GPUs; incorrect opcode/field packing can trigger method faults.
- **Study notes:** Useful as the canonical map for low-level command stream decoding when debugging FIFO hangs or semaphore/TLB invalidation behavior.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc097tex.h`

- **Purpose:** Auto-generated texture header and sampler state bitfield definitions (`NVC097`) for multiple texture header layouts (blocklinear, pitch, 1D buffer, color-key variants) plus sampler state words.
- **Important symbols/config:**  
  - Format/type descriptors: `*_COMPONENTS_SIZES_*`, `*_R/G/B/A_DATA_TYPE_*`, `*_TEXTURE_TYPE_*`.  
  - Address/layout: `ADDRESS_BITS*`, `HEADER_VERSION_*`, `GOBS_PER_BLOCK_*`, `PITCH_*`, blocklinear tiling fields.  
  - Sampling/filtering: anisotropy (`*_MAX_ANISOTROPY*`), LOD bias/clamps, mip/min/mag filters, wrap modes (`ADDRESS_U/V/P_*`), compare ops, border colors (`TEXSAMP2..7`).  
  - View behavior: `RESOURCE_VIEW_COHERENCY_HASH`, min/max view mip levels, multisample modes.
- **Dependencies:** Uses `MW()` multi-word bitfield scheme and external pack/unpack helpers; no local code logic.
- **Integration role:** ABI-level layout contract for texture/sampler descriptors consumed by GPU hardware; shared by compiler/driver descriptor emit paths.
- **Risks:** Massive near-duplicate macro families (`BL`, `BLCK`, `PITCH`, `PITCHCK`, `1D`) increase mis-selection risk; wrong header version/layout or format enum causes data reinterpretation bugs.
- **Study notes:** Start by mapping common fields across variants, then isolate variant-only fields (`COLOR_KEY_*`, pitch/blocklinear addressing differences) to reduce confusion.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc0b5.h`

- **Purpose:** Method/field definitions for `PASCAL_DMA_COPY_A` (`0xC0B5`) engine class used for copy/blit-style DMA transfers.
- **Important symbols/config:**  
  - Launch control: `LAUNCH_DMA` fields for transfer type, source/dest layout/type, interrupt mode, semaphore release/reduction, L2 bypass flags.  
  - Address/shape: `OFFSET_IN/OUT_*`, `PITCH_IN/OUT`, `LINE_LENGTH_IN`, `LINE_COUNT`.  
  - Blocklinear geometry: `SET_{SRC,DST}_BLOCK_SIZE`, `SET_{SRC,DST}_{WIDTH,HEIGHT,DEPTH,LAYER,ORIGIN}`.  
  - Sync/conditional: semaphore setup (`SET_SEMAPHORE_*`), render-enable gating (`SET_RENDER_ENABLE_*`), profiling triggers.
  - Remap pipeline: `SET_REMAP_CONST_{A,B}`, `SET_REMAP_COMPONENTS` for component swizzle/const injection.
- **Dependencies:** Includes `nvtypes.h`; intended for pushbuffer method emission through FIFO classes.
- **Integration role:** Describes copy-engine command stream ABI for memory-to-memory transfers across FB/sysmem and layout conversions.
- **Risks:** Invalid layout/type combinations (physical vs virtual, blocklinear vs pitch), incorrect semaphore reduction mode/sign, or mismatched geometry fields can corrupt output or stall completion.
- **Study notes:** Treat `LAUNCH_DMA` as the central “mode word”; validate all prerequisite setters before issuing it.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc0c0.h`

- **Purpose:** Auto-generated method map for `PASCAL_COMPUTE_A` class (`0xC0C0`), covering compute dispatch, memory windows, cache control, QMD submission, and perf counters.
- **Important symbols/config:**  
  - Dispatch/QMD path: `SET_QMD_VERSION`, `SEND_PCAS_*`, `SET_INLINE_QMD_ADDRESS_*`, `LOAD_INLINE_QMD_DATA(i)`.  
  - Memory/output setup: `LINE_*`, `OFFSET_OUT*`, `PITCH_OUT`, destination block geometry, inline data load.  
  - Cache/control: `INVALIDATE_SHADER_CACHES*`, `INVALIDATE_TEXTURE_*`, `INVALIDATE_SAMPLER_*`, `SET_SHADER_CACHE_CONTROL`.  
  - Resource pools: `SET_TEX_SAMPLER_POOL_*`, `SET_TEX_HEADER_POOL_*`, `SET_PROGRAM_REGION_*`.  
  - Sync/reporting: notify/report semaphore methods, WFI/idle controls, render-enable override, class/version checks.
  - Debug/perf: shader performance counter programming (`*_COUNTER_*`), trap handler, numerous reserved/noop/falcon registers.
- **Dependencies:** Includes `nvtypes.h`; interoperates closely with QMD layout headers (e.g., `clb1c0qmd.h`) and FIFO channel methods.
- **Integration role:** Core compute engine command interface that driver uses to configure context state, submit work, and manage coherency/perf instrumentation.
- **Risks:** Version mismatch between compute class expectations and QMD contents, misuse of no-WFI invalidation variants, or incorrect semaphore/report config can yield hard-to-debug hangs/races.
- **Study notes:** Group methods by lifecycle: context setup → resource pool binding → QMD submission → cache maintenance/synchronization → reporting/perf.

