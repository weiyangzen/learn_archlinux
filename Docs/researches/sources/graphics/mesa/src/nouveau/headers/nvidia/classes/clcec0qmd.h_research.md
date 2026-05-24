# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcec0qmd.h

Source group: `group-021690-2a1a71585531`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcec0qmd.h`

- **Purpose:** Defines bitfield layout macros for NVIDIA Queue Meta Data (QMD) packets for class `CEC0`, across QMD versions `05_00`, `05_01`, and `04_01`. It is a hardware interface map, not executable logic.
- **Important symbols/configuration:**
  - Uses `NVCEC0_QMDVxx_xx_*` macros with `MW(high:low)` bit-range encoding.
  - Core scheduling/queue controls: `INNER_GET/PUT`, `OUTER_GET/PUT`, overflow flags, dependence counters, dependent-QMD actions/pointers.
  - Execution shape/resources: CTA dimensions, grid dimensions, register count, barrier count, shared memory sizes, occupancy thresholds.
  - Memory/cache controls: invalidate flags for texture/shader/instruction/constant caches, membar types, latch acquire/release invalidation.
  - Synchronization/release: `RELEASE_*` semaphore address/payload/operation/reduction fields, trap types, payload width.
  - Version `05_01` adds explicit per-sub-task field families (`SUB_TASK_*`), including per-sub-task program/CTA/constant-bank descriptors.
  - “Inferred arrays” provide indexed aliases over repeated scalar fields (e.g., `DEPENDENT_QMD_ENABLE(i)`, sub-task constant-bank `(...,j)` accessors).
- **Dependencies:**
  - Relies on external definition of `MW(...)` macro and surrounding packing/unpacking helpers from NVIDIA/Mesa header infrastructure.
  - Consumed by Nouveau command/QMD builders that serialize compute launch metadata into pushbuffers.
- **Integration role:** Serves as authoritative ABI constants between software QMD construction and GPU firmware/hardware decode for multiple QMD generations.
- **Risks:**
  - Off-by-one/bit-range mistakes when mapping software structs to these fields can cause silent GPU misexecution or hangs.
  - Mixing versioned macros (`04_01` vs `05_00`/`05_01`) for wrong chip/firmware path is high-risk.
  - “HW_ONLY” fields should not be blindly written by user-mode builders unless explicitly required by the kernel/firmware contract.
  - “Inferred arrays” are convenience aliases; misuse of indices can overlap unrelated bit regions.
- **Study notes:**
  - Track version deltas first (`04_01` legacy layout vs `05_xx` expanded layout; `05_01` sub-task expansion).
  - Group fields by lifecycle: queue state, dependency chaining, launch resources, memory/coherency, completion signaling.
  - When auditing call sites, verify units implied by names (`SHIFTED4`, `SHIFTED6`, `SHIFTED7`, `..._MINUS_ONE`) before value conversion.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cle7d0.h`

- **Purpose:** Defines method IDs, field masks, and error/interrupt codes for NVIDIA class `0xE7D0` (`NVE7D0_VIDEO_NVJPG`), i.e., NVJPG video engine control interface.
- **Important symbols/configuration:**
  - Engine/method control: `NOP`, `SET_APPLICATION_ID` (decoder/encoder), `SET_WATCHDOG_TIMER`.
  - Sync/context methods: semaphore A-D registers, `CTX_SAVE_AREA`, `CTX_SWITCH`.
  - Execution trigger: `EXECUTE` with notify/awaken flags; semaphore operation selection (`RELEASE`, `TRAP`).
  - Job parameter methods: picture index, setup/status offsets, bitstream offset, current luma/chroma surfaces.
  - Error taxonomy: OS-level method/data/context errors plus JPEG-specific errors (`JPGINVALID_INPUT`, `JPGBAD_MAGIC`, etc.).
- **Dependencies:**
  - Depends on pushbuffer/method submission code in Nouveau video paths that write these method offsets/bitfields.
  - Coupled to NVJPG firmware/engine expectations for buffer offsets and semaphore protocol.
- **Integration role:** Hardware command contract for NVJPG decode/encode jobs; upper layers translate codec job state into these method writes and consume completion/error codes.
- **Risks:**
  - Incorrect buffer offsets or surface setup fields can produce decode failure or hardware faults.
  - Misusing semaphore structure size/operation/flush bits can break synchronization with host or other engines.
  - Wrong application ID (decoder vs encoder) may route commands to invalid firmware path.
- **Study notes:**
  - Map each `SET_*` method to the corresponding job descriptor field in the caller.
  - Validate command ordering around `EXECUTE` and semaphore signaling.
  - Distinguish OS interrupt/error codes from JPEG domain errors when building diagnostics.

