# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc7c0qmd.h

Source group: `group-021684-82ae74b8dc7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc7c0.h`

- **Purpose:** Auto-generated method/bitfield map for `AMPERE_COMPUTE_B` class (`0xC7C0`), used to encode compute pushbuffer methods.
- **Important symbols/config:** Class/object setup (`SET_OBJECT`), sync/notification (`SET_NOTIFY*`, `REPORT_SEMAPHORE*`, `WAIT_FOR_IDLE`), DMA path (`LINE_*`, `OFFSET_*`, `PITCH_*`, `LAUNCH_DMA`), QMD/versioning (`SET/ CHECK_COMPUTE_CLASS_VERSION`, `SET/CHECK_QMD_VERSION`, inline QMD load), cache invalidation (`INVALIDATE_*` variants), scheduling/PCAS (`SEND_PCAS*`, `SEND_SIGNALING_PCAS*`, `SET_SCG_CONTROL`), MME/FALCON/perf blocks (`LOAD_MME_*`, `CALL_MME_*`, `SET_FALCON*`, shader perf counter methods).
- **Dependencies:** Includes `nvtypes.h`; operationally depends on shared NVIDIA bitfield helper macros in surrounding code (for extracting/inserting `X:Y` fields).
- **Integration role:** Core constants consumed by Nouveau/NVIDIA command emit paths to build legal method streams for Ampere compute queues.
- **Risks:** Very high field density; many similarly named methods with subtle semantic differences (`NO_WFI`, `FLUSH_DISABLE`, structure size, trap type, reduction settings). Address split/shifted fields (`UPPER/LOWER`, `SHIFTED8`) are easy to mispack.
- **Study notes:** Read in functional clusters (queue control, semaphore/sync, DMA copy-like path, QMD/scheduling, cache control, perf/MME). Cross-check QMD-related methods with `clc7c0qmd.h`.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc7c0qmd.h`

- **Purpose:** Auto-generated layout definitions for Queue Meta Data (QMD) blobs for class `C7C0`, versions `02_03`, `02_04`, and `03_00`.
- **Important symbols/config:** `MW(high:low)` multiword bit addressing; queue pointers (`OUTER/INNER PUT/GET`), dependency/scheduling controls, cache invalidate flags, CTA raster/thread dimensions, register/shared-memory sizing, constant-buffer descriptor arrays, multi-release semaphore blocks (`RELEASE0/1/2` in newer layout), occupancy tuning fields (notably expanded in `03_00`).
- **Dependencies:** Requires multiword bitfield tooling (`MW(...)` convention; comment references `DRF_VAL_MW()` in NVIDIA kernel interface utilities).
- **Integration role:** Defines the binary contract for packing kernel launch metadata consumed by firmware/scheduler when dispatching compute work.
- **Risks:** Version drift is the main hazard: fields move/expand between `02_03`, `02_04`, `03_00`; writing one layout with another version’s offsets will silently corrupt launches. `HW_ONLY_*` and reserved bits should not be treated as general-purpose.
- **Study notes:** Build a version-diff table before implementing pack/unpack logic; verify indexed-field strides (e.g., constant-buffer entries) and release/semaphore format changes across versions.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc86f.h`

- **Purpose:** Hopper channel GPFIFO class (`HOPPER_CHANNEL_GPFIFO_A`, `0xC86F`) definitions: control-structure layout, channel methods, GP entry encoding, and DMA method packet formats.
- **Important symbols/config:** `Nvc86fControl` register map (`Put/Get/Reference/GPGet/GPPut`), object binding, semaphore ops (`SEMAPHORE*`, `SEM_*`), memory ops (`MEM_OP_A..D` with TLB invalidate/membar/L2 operations), scheduling controls (`WFI`, `YIELD`, `CLEAR_FAULTED`), GP entry and method opcodes (`INC/NON_INC/IMMD/ONE_INC`).
- **Dependencies:** Includes `nvtypes.h`; C/C++ compatible via `extern "C"`.
- **Integration role:** Front-door channel submission ABI for pushbuffers on Hopper; critical for synchronization, MMU/TLB maintenance, and command stream formatting.
- **Risks:** `MEM_OP_D` ordering dependency (“must be preceded by A-C”) is easy to violate. Header contains legacy/deprecated aliases and overlapping semantic fields; misuse can cause hard-to-debug MMU or sync faults.
- **Study notes:** Treat as protocol spec: first understand GP entry encoding, then method packet encoding, then high-risk memory-op sequencing rules.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc8b5.h`

- **Purpose:** Hopper DMA copy engine class (`HOPPER_DMA_COPY_A`, `0xC8B5`) method definitions for memory copy/blit-style operations plus secure/remap features.
- **Important symbols/config:** Launch control (`LAUNCH_DMA`) with transfer/flush/semaphore/interrupt/layout/type/reduction/secure/VPR flags; source/destination physical mode (`SET_SRC_PHYS_MODE`, `SET_DST_PHYS_MODE`); geometry/addressing (`OFFSET_*`, `PITCH_*`, `LINE_*`, block sizes/origins/layers); secure copy/auth-tag/IV methods; remap constants and component swizzle.
- **Dependencies:** Includes `nvtypes.h`; C/C++ linkage guards.
- **Integration role:** Used by command emitters for copy engine jobs, including plain copies, blocklinear/pitch conversions, remap, and protected/secure copy flows.
- **Risks:** `LAUNCH_DMA` has many interdependent bits (src/dst virtual/physical, layout, semaphore payload size, reduction mode). Invalid combinations can produce silent corruption or sync anomalies. Secure-copy paths add correctness/safety constraints on auth-tag and IV addresses.
- **Study notes:** Validate launch-field combinations with a matrix (copy type, memory target, layout, semaphore mode). Separate “address/shape setup” from “launch semantics” in implementation.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc96f.h`

- **Purpose:** Blackwell channel GPFIFO class (`BLACKWELL_CHANNEL_GPFIFO_A`, `0xC96F`) with a reduced method surface compared with Hopper’s channel header.
- **Important symbols/config:** Minimal control struct (`GPPut`), reduced memory op set (`MEM_OP_A..D` focused on TLB invalidate + L2 ops), basic semaphore execute fields, and GP entry encoding.
- **Dependencies:** Uses `NvU32` but does not include `nvtypes.h` directly; relies on include order/context providing typedefs.
- **Integration role:** Next-gen channel command ABI for Blackwell; provides essential queue submission, MMU invalidation, and semaphore synchronization primitives.
- **Risks:** Sparse definitions can mislead reuse of Hopper-era assumptions; some operations/flags are intentionally absent. Include-order dependency for `NvU32` is a build fragility point if consumed standalone.
- **Study notes:** Diff directly against `clc86f.h` to identify removed/retained functionality and changed op enumerations (e.g., L2 invalidate variants).

