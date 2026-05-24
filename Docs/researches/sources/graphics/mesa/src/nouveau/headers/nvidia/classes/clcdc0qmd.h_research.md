# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcdc0qmd.h

Source group: `group-021689-db9179f3357b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcdc0qmd.h`

- **Purpose:** Defines Queue Meta Data (QMD) bitfield layouts for NVIDIA compute scheduling packets, covering versions `05_00`, `05_01`, and `04_01`.
- **Important symbols/configuration:**  
  `NVCDC0_QMDV*_QMD_TYPE`, `*_DEPENDENCE_COUNTER`, `*_DEPENDENT_QMD*`, `*_RELEASE_*` (semaphore/reduction/trap), cache invalidate flags, program address/prefetch fields, CTA/grid/resource sizing fields, constant buffer descriptors, and resume/sub-task controls.  
  `05_01` adds explicit sub-task program/resource blocks (`SUB_TASK_*`), while `04_01` has older layout/offsets.
- **Dependencies:** Relies on `MW(high:low)` bitfield macro and external packet/QMD writer logic; no C functions here.
- **Integration role:** Source of truth for encoding/decoding QMD words written to compute engines (e.g., scheduler/PCAS paths). Must match the class-selected QMD version at runtime.
- **Risks:**  
  Version/layout mismatch (`04_01` vs `05_00` vs `05_01`) will corrupt scheduling behavior.  
  “Shifted” address/size fields (`SHIFTED4/6/7/8`) are easy to mis-encode.  
  “HW_ONLY” and overflow/sticky counters should not be treated as generic software-owned fields.
- **Study notes:**  
  Treat macros as a binary ABI spec; build helpers per QMD version instead of sharing a single struct.  
  Validate inferred-array aliases (`DEPENDENT_QMD_*`, `SUB_TASK_CONSTANT_BANK_*`) against actual hardware docs before refactoring.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clce97tex.h`

- **Purpose:** Auto-generated texture/sampler hardware format definitions for `CE97` texture headers and sampler state.
- **Important symbols/configuration:**  
  Header families: `TEXHEAD_V2_BL`, `BLCK`, `PITCH`, `PITCHCK`, `1DRT`, `1DSB`.  
  Core fields: address bits, tiling/blocklinear GOB geometry, format/type (`DATA_TYPE`, `COMPONENTS`), swizzle (`X/Y/Z/W_SOURCE`), dimensions, mip/aniso knobs, multisample, sector promotion, border source.  
  Sampler registers: `NVCE97_TEXSAMP0..7` (addressing modes, compare funcs, min/mag/mip filters, LOD clamps, border color).
- **Dependencies:** Uses `MW()` packing macro; consumed by texture header/sampler builders in Nouveau command submission paths.
- **Integration role:** Canonical enum/bit positions for programming texture header memory and sampler pools used by shader stages.
- **Risks:**  
  Wrong `HEADER_VERSION` or header family selection (`BLOCKLINEAR` vs `PITCH` vs `1D*`) causes invalid sampling.  
  Format enums are dense and non-linear; cross-API format mapping mistakes are high risk.  
  Many reserved fields exist; writing nonzero values may trigger undefined behavior.
- **Study notes:**  
  Keep per-header-type packing code paths explicit.  
  Centralize format/swizzle translation tables and validate against these constants.  
  Respect “AUTO GENERATED FILE -- DO NOT EDIT”; upstream regeneration should drive changes.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcec0.h`

- **Purpose:** Method/field definitions for `BLACKWELL_COMPUTE_B` class (`0xCEC0`) command stream programming.
- **Important symbols/configuration:**  
  Class/control: `NVCEC0_SET_OBJECT`, `SET_COMPUTE_CLASS_VERSION`, `SET_QMD_VERSION`, `SET_SPA_VERSION`.  
  Queue launch path: inline/external QMD address/data (`SET_INLINE_QMD_ADDRESS_*`, `LOAD_INLINE_QMD_DATA`, `SEND_PCAS*`, signaling PCAS actions).  
  Memory/sync: report semaphore setup/execute, DMA launch (`LAUNCH_DMA` with completion/reduction/membar options), render enable gates, WFI/idle methods.  
  Cache management: shader/texture/sampler invalidate methods (with and without WFI, by tag).  
  Resource binding: texture sampler/header pool setters, shader local/shared memory windows, bindless texture slot select.  
  Instrumentation/perf: performance counters/snapshots and event triggers.
- **Dependencies:** Includes `nvtypes.h`; depends on command push infrastructure and QMD/texture-header schemas from companion headers.
- **Integration role:** Main FE compute method map for Blackwell in Nouveau; this is what command emitters target to configure execution, synchronization, caches, and profiling.
- **Risks:**  
  Bitfield overlap/order errors in method words can silently alter engine behavior.  
  Cache invalidate + no-WFI variants can introduce ordering hazards if used incorrectly.  
  QMD/texture header version negotiation must match data encoded by `clcdc0qmd.h`/`clce97tex.h`.
- **Study notes:**  
  Group methods functionally in emitter code (setup, launch, sync, cache, profiling) to reduce misuse.  
  Treat semaphore/reduction option sets as shared utility encoding logic to avoid duplicated bugs.  
  Validate compute-class version and QMD version early in context init to fail fast on incompatibility.

