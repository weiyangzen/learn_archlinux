# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcb97sph.h

Source group: `group-021686-8f4f18db6806`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc9c0.h`

- **Purpose**
  - Auto-generated method/field definitions for NVIDIA **ADA_COMPUTE_A** class (`0xC9C0`): low-level compute engine command stream ABI.
- **Important symbols/configuration**
  - Object/binding: `NVC9C0_SET_OBJECT`, `ADA_COMPUTE_A`.
  - Sync/notification/semaphore: `SET_NOTIFY_*`, `REPORT_SEMAPHORE_EXECUTE`, `SET_REPORT_SEMAPHORE_*`, `WAIT_FOR_IDLE`.
  - Dispatch/control: QMD version checks (`SET/CHECK_QMD_VERSION`), inline QMD upload (`SET_INLINE_QMD_ADDRESS_*`, `LOAD_INLINE_QMD_DATA(i)`), PCAS signaling (`SEND_PCAS*`), CWD counters.
  - Memory/data movement: `LAUNCH_DMA` (layout, completion, interrupt, reduction flags), destination geometry/blocklinear setup (`SET_DST_*`), inline data.
  - Cache and execution behavior: multiple invalidate methods (`INVALIDATE_SHADER_CACHES*`, texture/sampler invalidate), SCG/SM scheduling controls, shader local/shared memory windows.
  - Instrumentation/perf: shader perf counter programming block (`SET_SHADER_PERFORMANCE_COUNTER_*`, start/stop), PM triggers.
  - MME microcode/data path: instruction/data RAM load, MME DMA read/write/reduction and macro call space.
- **Dependencies**
  - Includes `nvtypes.h`; relies on external pushbuffer packing conventions using `31:0` style bitfield notation.
- **Integration role**
  - Used by Nouveau/Mesa command submission code to emit valid compute methods for Ada-class GPUs; foundational for kernel launch, synchronization, cache policy, and profiling.
- **Risks**
  - Wrong bit programming can cause hangs, silent data corruption, or deadlocks (especially semaphore/reduction/trap fields).
  - Version mismatches (`COMPUTE_CLASS_VERSION`, `QMD_VERSION`) can break dispatch compatibility.
  - Auto-generated header: manual edits are non-persistent and unsafe.
- **Study notes**
  - Map methods into functional groups (launch, sync, cache, perf, MME) before reading call sites.
  - Cross-check with QMD layout header (`clc9c0qmd.h`) for dispatch semantics.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc9c0qmd.h`

- **Purpose**
  - Auto-generated bitfield layout for **Queue Meta Data (QMD)** consumed by class `C9C0`; defines packed dispatch descriptors.
- **Important symbols/configuration**
  - Two layouts: `NVC9C0_QMDV02_04_*` and `NVC9C0_QMDV03_00_*`.
  - Core queue pointers/counters: `OUTER_*`, `INNER_*`, overflow/sticky bits, queue address/entry size.
  - Execution topology/resources: CTA raster dims, thread dims, register count, shared-memory sizing, SM masks.
  - Dependency/scheduling graph: dependent QMD pointers/actions/prefetch flags, dependence counters, PCAS requirements.
  - Synchronization releases: release address/payload/reduction/trap/membar controls (v03 expands release model, incl. release2).
  - Program/CB setup: program address/prefetch, SASS version, constant-buffer addr/size/valid/invalidate bits.
  - Hardware-only bookkeeping fields (`HW_ONLY_*`) and debug IDs.
- **Dependencies**
  - Uses `MW(high:low)` macro family (defined elsewhere in NVIDIA header stack) for packed-word bit addressing.
- **Integration role**
  - Producer-side template for constructing launch descriptors written to GPU-visible memory and scheduled by compute front-end.
- **Risks**
  - Bit-offset mistakes are high impact; many fields move/change semantics between v02_04 and v03_00.
  - Hardware-only fields should not be treated as stable software contract.
- **Study notes**
  - Build a v02 vs v03 diff table first (dependency fields, occupancy/release semantics).
  - Trace one real launch path: method setup in `clc9c0.h` + populated QMD bits here.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc9d1.h`

- **Purpose**
  - Method definitions for `NVC9D1_VIDEO_NVJPG` (`0xC9D1`): NVJPG decode/encode engine control interface.
- **Important symbols/configuration**
  - App mode select: `SET_APPLICATION_ID` (`NVJPG_DECODER`/`NVJPG_ENCODER`).
  - Job flow: `EXECUTE` (notify timing, awaken), watchdog timer, PM triggers.
  - Sync/context: semaphore A/B/C/D, payload upper/lower, context save/switch (`CTX_SAVE_AREA`, `CTX_SWITCH` with ASID/restore flags).
  - Per-core picture inputs: indexed per-core method window (`SET_PER_CORE_*`) for bitstream/current picture planes.
  - Error/interrupt code enums (`NVC9D1_OS_ERROR_*`, `NVC9D1_ERROR_JPG*`).
- **Dependencies**
  - Includes `nvtypes.h`; C/C++ compatible extern block.
- **Integration role**
  - Command ABI for video stack paths targeting NVJPG; coordinates firmware job execution and host synchronization.
- **Risks**
  - Invalid ctx-switch/semaphore programming can stall engine or lose completion signaling.
  - Application ID mismatch (decode vs encode) likely causes invalid-method or application errors.
- **Study notes**
  - Correlate error enums with driver interrupt handling paths.
  - Verify per-core indexing limits in call sites; header gives stride but not max count.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clca6f.h`

- **Purpose**
  - Blackwell GPFIFO control class/header (`BLACKWELL_CHANNEL_GPFIFO_B`, `0xCA6F`) plus MMIO control struct.
- **Important symbols/configuration**
  - Control struct `Nvca6fControl` exposes `GPPut` register offset.
  - Semaphore methods: `SEM_ADDR_*`, `SEM_PAYLOAD_*`, `SEM_EXECUTE` (acquire/release, WFI, payload size).
  - GPFIFO entry format macros define submission packet layout (`ENTRY0/ENTRY1` fetch/get/opcode/length/level/sync).
  - Opcode set includes `NOP`, `GP_CRC`, `PB_CRC`, and PB segment base extension.
- **Dependencies**
  - Relies on `NvU32` type presence from broader NVIDIA type headers.
- **Integration role**
  - Base channel submission contract for pushing method buffers to Blackwell engines via GPFIFO.
- **Risks**
  - Incorrect `GP_ENTRY` packing (length/opcode/sync bits) can corrupt command stream parsing.
  - Semaphore execute flags affect ordering; misuse can produce race conditions.
- **Study notes**
  - Pair this with channel setup code that writes `GPPut`.
  - Decode one captured GPFIFO entry end-to-end using these macros.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcab5.h`

- **Purpose**
  - Blackwell DMA copy engine class (`BLACKWELL_DMA_COPY_B`, `0xCAB5`) method definitions.
- **Important symbols/configuration**
  - Launch control: `LAUNCH_DMA` bitfield governs transfer mode, flush, semaphore/interrupt behavior, layout, physical/virtual src/dst, reduction ops, secure/VPR/scrub options.
  - Addressing/geometry: src/dst offsets upper/lower, pitches, line length/count, block size and blocklinear metadata, origin/layer/depth.
  - Sync/fencing: semaphore setup and monitored fence type/address.
  - Security path: secure copy mode encrypt/decrypt and auth-tag/IV address methods.
  - Remap path: constants + component swizzle/size/source-destination component counts.
- **Dependencies**
  - Includes `nvtypes.h`; extern C guards for C++.
- **Integration role**
  - Core blit/copy primitive for Nouveau copy paths, including format remap and protected-memory workflows.
- **Risks**
  - `LAUNCH_DMA` is dense and overloaded; inconsistent flags (layout/type/reduction/payload size) can misexecute copies.
  - Physical mode fields (`*_PHYS_MODE`) introduce peer/coherency hazards if target selection is wrong.
  - Security mode fields are high risk for silent auth/tag failures.
- **Study notes**
  - Document valid flag combinations seen in real driver usage, not just enum space.
  - Pay attention to duplicated semaphore enum names mapping to different structural meanings.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcb97sph.h`

- **Purpose**
  - Auto-generated bitfield schema for **Shader Program Header (SPH) v4**: Type 1 and Type 2 layouts.
- **Important symbols/configuration**
  - Common identity: `SPH_TYPE`, `VERSION`, `SHADER_TYPE`, `SASS_VERSION`, local memory sizes.
  - Type 1: mostly boolean IMAP/OMAP/VMAP presence bits for system/generic/tex attributes across pipeline interfaces.
  - Type 2: richer interpolation mode encodings (`UNUSED/CONSTANT/PERSPECTIVE/SCREEN_LINEAR`) for IMAP/TEX/system values; explicit output maps (color/depth/sample mask).
  - Geometry/tessellation metadata: output topology, max output vertices, per-patch/thread primitive metadata.
  - Extended mapping regions (`*_EXT`) expand attribute map capacity.
- **Dependencies**
  - Uses `MW()` packed-bit addressing macro defined elsewhere; no direct includes in this header snippet.
- **Integration role**
  - Defines binary contract between shader compiler output and GPU front-end expectations for attribute routing/interpolation.
- **Risks**
  - Mis-encoding map/interpolation bits causes subtle rendering corruption rather than obvious faults.
  - Type-1 vs Type-2 mixups are easy because names are similar but semantics differ.
- **Study notes**
  - Build a decoder utility for SPH dumps using these macros.
  - Compare Type 1 boolean presence model vs Type 2 interpolation-mode model before modifying compiler emit paths.

