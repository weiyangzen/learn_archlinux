# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcd97tex.h

Source group: `group-021688-c01121c08acd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcbc0qmd.h`

**Purpose**
- Auto-generated bitfield map for NVIDIA compute Queue Meta Data (QMD) layouts, covering `QMDV03_00` and `QMDV04_00`.
- Defines the binary contract for queue/grid submission descriptors consumed by the scheduler/compute front-end.

**Important symbols/configuration**
- Queue pointers/counters: `OUTER_*`, `INNER_*`, overflow/sticky overflow fields.
- Dispatch shape/resources: `CTA_THREAD_DIMENSION*`, `CTA/GRID_*`, `REGISTER_COUNT*`, `SHARED_MEMORY_SIZE`, occupancy thresholds/max fields.
- Dependency chaining: `DEPENDENT_QMD*_POINTER`, `DEPENDENT_QMD*_ACTION`, enable/prefetch bits, `DEPENDENCE_COUNTER`.
- Sync/release semaphores: `RELEASE*_*` (v3 split as release0/1/2; v4 generalized indexed release controls + semaphore addr/payload blocks).
- Cache/control flags: invalidate texture/sampler/shader caches, auto-invalidate control, prefetch controls.
- Version/type gates: `QMD_VERSION`, `QMD_MAJOR_VERSION` (v3), `QMD_MINOR_VERSION`/`QMD_MAJOR_VERSION` + `QMD_TYPE` (v4).

**Dependencies**
- Relies on `MW(...)` field macro (defined elsewhere in NVIDIA header infrastructure).
- Consumed by compute class method programming (e.g., class headers like `clcdc0.h`).

**Integration role**
- Shared schema header used by driver pack/unpack code when constructing inline or memory-resident QMDs.
- Bridges high-level kernel launch metadata to exact hardware bit positions.

**Risks**
- Version mismatch (programming v3 fields into v4 descriptors or vice versa) can corrupt scheduling behavior.
- Many similarly named flags across versions increase risk of silent copy/paste bugs.
- “HW_ONLY_*” fields should not be user-programmed; accidental writes could break scheduler state.

**Study notes**
- Treat v3/v4 as different structs; don’t assume offsets are stable between versions.
- Build small helper encoders per QMD version to avoid ad-hoc bit programming.
- Focus first on dependency/release/caching clusters, as they strongly affect correctness.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcd97tex.h`

**Purpose**
- Auto-generated texture header + sampler-state bit definitions for class `CD97`.
- Encodes multiple texture header formats (blocklinear, pitch, color-key variants, 1D raw typed, 1D structured buffer) and sampler words `TEXSAMP0..7`.

**Important symbols/configuration**
- Layout/addressing: `ADDRESS_BITS*`, `PITCH_BITS*`, GOB/tile fields (`GOBS_PER_BLOCK_*`, `TILE_WIDTH_IN_GOBS`, `GOB3D`).
- Format model: `DATA_TYPE`, `COMPONENTS` enums (uncompressed + BC/ASTC/ETC/depth-stencil variants).
- View/type: `TEXTURE_TYPE`, dimensions (`WIDTH/HEIGHT/DEPTH_MINUS_ONE`), mip range/view fields.
- Sampling quality knobs: anisotropy fields, LOD bias/clamps, trilinear optimization, sector promotion.
- Channel swizzle/remap: `X/Y/Z/W_SOURCE`.
- Sampler state block: wrap modes, depth compare, min/mag/mip filters, reduction filter, border color fields.

**Dependencies**
- Also depends on `MW(...)` field macro for packed multiword layouts.
- Used alongside class methods that set texture/sampler pools (e.g., in compute/graphics class headers).

**Integration role**
- Defines ABI for descriptors uploaded to texture header pools and sampler pools.
- Driver format/texture code maps API objects (GL/VK formats, sampler state) into these enums/bitfields.

**Risks**
- Enum overlap across header variants (`*_BL`, `*_PITCH`, `*_1DRT`, etc.) can cause wrong macro-family use.
- Mis-encoding address/pitch shift variants (`BITS31TO5`, shifted encodings) can produce invalid memory fetches.
- Compression/depth-stencil format selections are error-prone due to dense enum space.

**Study notes**
- Keep per-header-format builder paths isolated; avoid sharing raw constants across variants.
- Verify `HEADER_VERSION` matches the selected layout family before writing descriptor words.
- Create validation tables for format→(`DATA_TYPE`,`COMPONENTS`,`PACK_COMPONENTS`) mapping.

---

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcdc0.h`

**Purpose**
- Method/register definition header for `BLACKWELL_COMPUTE_A` class (`0xCDC0`).
- Exposes method addresses and field enums for compute submission, synchronization, cache control, memory windows, and performance instrumentation.

**Important symbols/configuration**
- Class identity/version handshake: `SET_OBJECT`, `SET_COMPUTE_CLASS_VERSION`, `CHECK_COMPUTE_CLASS_VERSION`, `SET_QMD_VERSION`.
- QMD submission path: `SET_INLINE_QMD_ADDRESS_*`, `LOAD_INLINE_QMD_DATA(i)`, PCAS signaling (`SEND_PCAS*`, `SEND_SIGNALING_PCAS*`).
- Synchronization/semaphore ops: `REPORT_SEMAPHORE_EXECUTE`, `SET_REPORT_SEMAPHORE_*`, reduction/trap/awaken options.
- Texture/sampler binding/cache control: `SET_TEX_SAMPLER_POOL_*`, `SET_TEX_HEADER_POOL_*`, invalidate methods for sampler/texture/shader caches.
- Memory configuration: shader local/shared memory windows, local memory throttle/non-throttle controls.
- MME/FALCON/perf controls: MME RAM/DMA/macro calls, perf counters/snapshots, event triggers.

**Dependencies**
- Includes `nvtypes.h`.
- Semantically coupled with QMD layout headers (e.g., `clcbc0qmd.h`) and texture header definitions (e.g., `clcd97tex.h`) via versioned method programming.

**Integration role**
- Primary command interface used by Nouveau command stream emitters for Blackwell compute contexts.
- Provides low-level knobs required by queue scheduling, descriptor pool setup, synchronization, and profiling.

**Risks**
- Large method surface with many similarly named invalidate/report methods increases wrong-method programming risk.
- Incorrect semaphore reduction/trap config can deadlock or mis-signal.
- Cache invalidation ordering (`*_NO_WFI` vs regular) is safety-critical and easy to misuse.

**Study notes**
- Group methods by lifecycle: context setup, QMD launch, sync, cache maintenance, perf/debug.
- Prefer typed wrappers per method family to constrain enum/value combinations.
- Cross-check `SET_TEXTURE_HEADER_VERSION`/`SET_QMD_VERSION` with the actual descriptor versions being emitted.

