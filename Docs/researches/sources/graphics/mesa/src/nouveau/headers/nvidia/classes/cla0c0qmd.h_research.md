# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla0c0qmd.h

Source group: `group-021672-a5206381c345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla097sph.h`
**Purpose**
- Auto-generated register/bitfield map for NVIDIA A097 Shader Program Header (SPH), covering SPH v3 type 1 and type 2 layouts.

**Important symbols/config**
- Global header identity/type: `NVA097_SPHV3T{1,2}_SPH_TYPE`, `..._VERSION`, `..._SHADER_TYPE`.
- Execution capability flags: `..._KILLS_PIXELS`, `..._DOES_GLOBAL_STORE`, `..._DOES_LOAD_OR_STORE`, `..._DOES_FP64`.
- Resource sizing: local memory low/high/CRS sizes, per-patch attrs, thread/primitive parameters.
- Interpolant/input-output maps:
  - Type 1: mostly boolean lane-presence maps (`IMAP_*`, `OMAP_*`, `GENERIC_*`, `TEX_*`).
  - Type 2: richer interpolation mode enums (`UNUSED/CONSTANT/PERSPECTIVE/SCREEN_LINEAR`) for generic/color/tex channels.

**Dependencies**
- Requires multi-word bitfield helpers (`MW(...)`) and downstream DRF-style extract/set helpers (defined elsewhere, typically `nvmisc.h` path in NVIDIA stacks).

**Integration role**
- Consumed by Nouveau shader/header packers and command submission code to encode per-program metadata for graphics stages (VS/TES/GS/PS).

**Risks**
- Very high risk of subtle rendering breakage if wrong SPH type chosen or IMAP/OMAP lanes mismatch shader IO declarations.
- Numerous reserved bits; writing nonzero may be undefined on some chips.

**Study notes**
- Treat this as schema, not logic.
- For debugging, verify stage type + interpolation mode + local memory size fields first.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla097tex.h`
**Purpose**
- Auto-generated A097 texture-related ABI header: texture header state (v1 + v2 variants) and texture sampler state bitfields.

**Important symbols/config**
- Format encoding: `...COMPONENT_SIZES`, per-channel data types (`SNORM/UNORM/SINT/UINT/FLOAT`), swizzle sources (`X/Y/Z/W_SOURCE`).
- Layout/placement: offset upper/lower, texture type (1D/2D/3D/cube/arrays/buffer), pitch vs blocklinear, GOB geometry.
- Sampling quality knobs: LOD bias/clamps, anisotropy limits/spread funcs/modifiers, trilinear options, normalized coords.
- Sampler behavior: address modes U/V/P, depth compare enable/func, min/mag/mip filters, cubemap seam handling, border color fields.

**Dependencies**
- Plain `X:Y` bit-range macros plus external field-pack/extract machinery in callers.
- Shared usage with class headers that bind texture/sampler pools (e.g., compute/graphics classes).

**Integration role**
- Defines binary texture/sampler descriptors uploaded to GPU pools and referenced by shaders.

**Risks**
- Wrong format/swizzle/type combinations lead to silent corruption or shader-visible nonsense.
- Blocklinear/GOB/pitch mismatch can cause addressing faults or tiled interpretation bugs.
- v1 vs v2 field differences (e.g., extra v2 controls) require class-specific packing paths.

**Study notes**
- Group mental model by: format, memory layout, dimensions, filtering.
- Cross-check with class methods that set texture/sampler pool base + max index.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla0b5.h`
**Purpose**
- Method definitions for `KEPLER_DMA_COPY_A` (`0xA0B5`): copy engine command interface.

**Important symbols/config**
- Core launch control: `NVA0B5_LAUNCH_DMA` fields for transfer type, interrupt/semaphore completion, memory layout, physical/virtual src/dst, optional L2 bypass, reduction ops.
- Addressing and geometry: `OFFSET_IN/OUT`, `PITCH_IN/OUT`, `LINE_LENGTH_IN`, `LINE_COUNT`.
- Memory targeting: `SET_SRC_PHYS_MODE`, `SET_DST_PHYS_MODE`.
- Optional remap pipeline: remap constants/components + src/dst block sizes/origins/layers/depth/width/height.
- Conditional rendering gate: `SET_RENDER_ENABLE_*`.

**Dependencies**
- Includes `nvtypes.h`; relies on caller packing methods into pushbuffer format.

**Integration role**
- Used by Nouveau copy paths for linear and blocklinear blits, semaphore signaling, and some format/component remap operations.

**Risks**
- Incorrect layout/block geometry pairing is a common source of corrupted copies.
- Reduction-enabled semaphore writes are easy to misconfigure (op/sign/format), causing sync bugs.
- Physical vs virtual mode mismatches can fault or copy wrong memory aperture.

**Study notes**
- Validate launch word last after all geometry/mode registers are programmed.
- Keep a checklist: address space, layout, line params, completion semantics.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla0c0.h`
**Purpose**
- Method/register definitions for `KEPLER_COMPUTE_A` (`0xA0C0`) compute engine class.

**Important symbols/config**
- Queue/control flow: `SET_OBJECT`, `SEND_PCAS*`, `SET_CWD_SLOT_COUNT`, `SET_*_VERSION` checks (compute class + QMD).
- Dispatch/memory output path: DMA-style inline-to-memory block (`LINE_LENGTH_IN`, `OFFSET_OUT`, `PITCH_OUT`, `SET_DST_*`, `LAUNCH_DMA`, `LOAD_INLINE_DATA`).
- Cache and coherence controls: shader/texture/sampler/header/constant-buffer invalidations, with and without WFI variants.
- Shader resource binding: `SET_TEX_SAMPLER_POOL_*`, `SET_TEX_HEADER_POOL_*`, `SET_PROGRAM_REGION_*`, shader local/shared memory windows.
- Sync/reporting: notify methods, report semaphores with optional reductions, render-enable gating/override.
- Instrumentation/perf: PM triggers, shader performance counter setup, trap controls.

**Dependencies**
- Includes `nvtypes.h`.
- Couples tightly with QMD layout headers (notably `cla0c0qmd.h`), texture/sampler descriptor headers, and pushbuffer method encoding.

**Integration role**
- Primary low-level ABI surface used by Nouveau to launch and manage Kepler compute workloads.

**Risks**
- Cache invalidation ordering mistakes can cause stale code/data visibility.
- Version/QMD mismatch is fatal for launch correctness.
- Many “NO_WFI” variants trade safety for latency; misuse can introduce race conditions.

**Study notes**
- Read alongside `cla0c0qmd.h`; methods provide transport/control, QMD provides per-grid payload.
- Track which methods are pre-launch setup vs per-dispatch changes.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla0c0qmd.h`
**Purpose**
- Auto-generated multi-word field map for Compute Queue Meta Data (QMD) used by class A0C0; includes versions `00_06`, `01_06`, `01_07`.

**Important symbols/config**
- Dispatch shape/resources: `CTA_RASTER_*`, `CTA_THREAD_DIMENSION*`, `REGISTER_COUNT`, shared/local memory sizes, barrier count.
- Program + constants: `PROGRAM_OFFSET`, per-CB valid bits, CB addr/size/invalidate arrays.
- Coherence controls: invalidate instruction/shader/texture/sampler/constant caches.
- Scheduling/linkage: queue pointers (`OUTER/INNER PUT/GET`), circular queue address/size, dependent QMD fields (v01_07), group/link-list controls.
- Completion signaling: dual release semaphore blocks (`RELEASE0/1_*`) with reduction ops/formats/structure size.
- Policy bits: throttling, L1 config, SM disable masks, FP32 NaN/denorm behavior, sampler index mode.

**Dependencies**
- Requires `MW(...)` handling and multi-word DRF accessors (explicitly documented in file comments).

**Integration role**
- Concrete binary payload consumed by `KEPLER_COMPUTE_A` scheduling/launch methods; effectively the per-grid launch descriptor schema.

**Risks**
- Version-specific field drift is significant; reusing wrong version map will scramble launches.
- Reserved/hardware-only fields are numerous; writing them incorrectly is undefined.
- Pointer and queue fields are bit-packed across words, prone to off-by-shift bugs.

**Study notes**
- Build per-version pack/unpack tables; do not mix symbols across `00_06`, `01_06`, `01_07`.
- Validate minimal launch set: program offset, CTA dims, CB table, local/shared memory, release semantics.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla140.h`
**Purpose**
- Method definitions for `KEPLER_INLINE_TO_MEMORY_B` (`0xA140`): inline-data to memory engine/class.

**Important symbols/config**
- Similar DMA-style output controls as A0C0 inline path: destination layout/geometry/origin, output address/pitch, `LAUNCH_DMA`, `LOAD_INLINE_DATA`.
- Sync/completion: notify, semaphore setup (`SET_I2M_SEMAPHORE_*`), interrupt/completion/reduction modes.
- Control plumbing: global/render enable gates and override, PM/instrumentation hooks, Falcon register window (`SET_FALCON00..31`).

**Dependencies**
- Includes `nvtypes.h`.
- Consumed through pushbuffer method encoding.

**Integration role**
- Utility engine interface for writing inline payloads into GPU memory, likely used in setup/upload/report paths where CPU-provided data is pushed via command stream.

**Risks**
- Address upper-field widths differ from older classes (notably 24:0 in several methods); portability assumptions can break addressing.
- Wrong blocklinear/pitch setup yields data placement corruption.
- Completion and semaphore configuration errors can deadlock command chains.

**Study notes**
- Compare with `cla0c0` inline DMA block for shared behavior and subtle field-width differences.
- Confirm address-size handling per GPU VA mode before reuse.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla16f.h`
**Purpose**
- Definitions for `KEPLER_CHANNEL_GPFIFO_B` (`0xA16F`): channel/GPFIFO control structures, methods, and pushbuffer word formats.

**Important symbols/config**
- MMIO/control structs: `NvA16FControl` fields (`Put/Get/GetHi/PutHi/GPGet/GPPut/...`) describing channel ring state.
- Core channel methods: object binding, semaphore ops (`SEMAPHOREA-D` with acquire/release/reduction modes), memory ops (`MEM_OP_A/B` for membar/TLB/L2 ops), interrupts, WFI/yield/reference.
- GPFIFO entry format: `GP_ENTRY0/1` fields (`FETCH`, `GET`, `LENGTH`, `PRIV`, `LEVEL`, `SYNC`, opcode variants).
- DMA pushbuffer encoding families: incrementing/non-incrementing/one-increment/immediate/subdevice/end-segment formats.

**Dependencies**
- Includes `nvtypes.h`; depends on firmware/hardware definitions in referenced dev manuals (not included here).

**Integration role**
- Foundational command submission ABI: everything else (compute/copy/graphics class methods) is ultimately marshaled through this channel/GPFIFO packet format.

**Risks**
- Parsing/packing mistakes here are catastrophic (GPU faults, hangs, executing wrong methods).
- Privilege/sync/level bits in `GP_ENTRY1` are security and stability sensitive.
- Memory-op misuse (TLB/L2/membar) can create hard-to-debug coherency failures.

**Study notes**
- Treat this as transport-layer spec for Nouveau push submission.
- When debugging hangs, inspect GPFIFO entry fields and semaphore/memory-op ordering first.

