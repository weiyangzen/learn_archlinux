# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clb0c0qmd.h

Source group: `group-021675-03dcbfd4c919`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clb0c0qmd.h`

- **Purpose**: Auto-generated bitfield map for NVIDIA compute Queue Meta Data (QMD) descriptors, with two layouts: `QMDV00_06` and `QMDV01_07`.
- **Important symbols/configuration**:
  - Uses `MW(high:low)` multi-word bit ranges for a 2048-bit descriptor.
  - Launch/control fields: `PROGRAM_OFFSET`, `CTA_RASTER_*`, `CTA_THREAD_DIMENSION*`, `REGISTER_COUNT`, `BARRIER_COUNT`, `SASS_VERSION`, shared/local memory size fields.
  - Coherency/sync fields: cache invalidation bits (`INVALIDATE_*`), membar types (`RELEASE_MEMBAR_TYPE`, `CWD_MEMBAR_TYPE`), semaphore release blocks (`RELEASE0_*`, `RELEASE1_*`).
  - Constant buffer arrays: `CONSTANT_BUFFER_VALID(i)`, `CONSTANT_BUFFER_ADDR_*`, `CONSTANT_BUFFER_SIZE(i)`.
  - `V01_07` adds queue/scheduling-oriented fields (`OUTER/INNER_*`, `DEPENDENT_QMD_*`, circular queue fields, reference-count controls, SM disable masks, HW-only scheduler fields).
- **Dependencies**: Relies on external bitfield helpers that understand `MW(...)` (notably `DRF_VAL_MW`-style accessors referenced in comments).
- **Integration role**: Canonical ABI for building/parsing QMDs sent to compute engines; paired with class methods that submit/schedule QMD addresses.
- **Risks**:
  - Wrong version/layout selection (`00_06` vs `01_07`) causes misdecoded descriptors and potential GPU faults/hangs.
  - Reserved bits are pervasive; writing nonzero to unknown reserved fields is risky.
  - Indexed fields (`(i)`) require strict bounds discipline.
- **Study notes**: Best read by diffing `V00_06` vs `V01_07` and mapping each field to runtime code that fills launch descriptors.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clb197tex.h`

- **Purpose**: Auto-generated encoding tables for texture headers and sampler state for class `B197` hardware paths.
- **Important symbols/configuration**:
  - Multiple descriptor families: legacy `TEXHEAD*`, blocklinear (`_BL`), blocklinear+color key (`_BLCK`), 1D buffer (`_1D`), pitch (`_PITCH`), pitch+color key (`_PITCHCK`), and versioned headers (`TEXHEADV2_*`, `TEXHEADV3_*`).
  - Large format enums in `*_COMPONENT_SIZES` include uncompressed, depth/stencil, BCn/ETC/EAC/ASTC formats.
  - Per-channel type and swizzle controls: `*_R/G/B/A_DATA_TYPE`, `*_X/Y/Z/W_SOURCE`.
  - Layout/tiling fields: memory layout, GOB dimensions, texture type, width/height/depth, mip range, multisample mode.
  - Sampling quality controls: anisotropy, LOD bias/clamps, trilinear/iso/aniso controls.
  - Sampler block `NVB197_TEXSAMP*`: address modes, filter modes, compare func, reduction mode, border color.
- **Dependencies**: Uses both normal bitfields (`h:l`) and `MW(...)` multi-word ranges; consumers need matching pack/unpack helpers and class-specific descriptor writers.
- **Integration role**: Defines binary layout for texture/sampler descriptors placed in GPU-visible pools and consumed by shader units.
- **Risks**:
  - Many near-duplicate macro families; using wrong prefix (`BL` vs `PITCH` vs `V2/V3`) silently misprograms descriptors.
  - Version transitions (notably `V3` ASTC-focused encoding differences) can break format mapping.
  - Address field packing differs by layout (e.g., shifted address bits), easy source of alignment bugs.
- **Study notes**: Build a compact crosswalk of “layout selector -> macro family -> required fields” before touching descriptor emit code.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clb1c0.h`

- **Purpose**: Auto-generated method/register definitions for compute class `MAXWELL_COMPUTE_B` (`0xB1C0`), i.e., command stream interface for this engine class.
- **Important symbols/configuration**:
  - Core control/queue methods: `SET_OBJECT`, notify methods, `WAIT_FOR_IDLE`, render-enable controls.
  - Data movement/sync: `LAUNCH_DMA`, inline upload, semaphore/report semaphore setup, reduction op/format controls.
  - Cache management: invalidate shader/texture/sampler/constant-buffer caches, with WFI and NO_WFI variants.
  - Compute setup: QMD/class version check methods, PCAS send methods, CWD/SCG controls, shader local memory throttled/non-throttled sizing.
  - Resource binding: texture header/sampler pool base+limits, program region, bindless texture slot select.
  - Debug/perf: shader perf counter programming/start/stop, trap handler, instrumentation methods.
- **Dependencies**: Includes `nvtypes.h`; intended to be used with GPU pushbuffer method emitters and paired descriptor headers (QMD/texture headers).
- **Integration role**: Front-door command ABI for the compute engine; runtime writes these methods to launch kernels, configure memory/caches, and collect synchronization/perf data.
- **Risks**:
  - Incorrect bit packing (especially split upper/lower address fields and shifted address forms) can corrupt GPU memory operations.
  - Misuse of NO_WFI invalidate paths can introduce ordering/coherency bugs.
  - Many reserved/spare/noop methods; accidental use can hide real programming errors.
- **Study notes**: Map high-level runtime actions (“launch kernel”, “bind textures”, “sync semaphore”) to exact method sequences in this header, then verify expected QMD/version handshake paths.

