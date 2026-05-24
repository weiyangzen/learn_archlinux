# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/gm107_texture.xml.h

Source group: `group-021086-4fa601ad46e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/cla0c0qmd.h`
- **Purpose:** Auto-generated Queue Meta Data (QMD) bitfield definitions for class `A0C0`, covering QMD versions `00_06`, `01_06`, and `01_07`.
- **Important symbols/config:**
  - Core launch fields: `PROGRAM_OFFSET`, `CTA_RASTER_*`, `CTA_THREAD_DIMENSION*`, `REGISTER_COUNT`, `BARRIER_COUNT`, `SHARED_MEMORY_SIZE`.
  - Sync/memory ordering: `SEMAPHORE_RELEASE_ENABLE*`, `RELEASE*_ADDRESS_*`, `RELEASE*_REDUCTION_*`, `RELEASE_MEMBAR_TYPE`, `CWD_MEMBAR_TYPE`.
  - Cache controls: `INVALIDATE_*_CACHE` flags.
  - Resource binding metadata: `CONSTANT_BUFFER_VALID(i)`, `CONSTANT_BUFFER_ADDR_*`, `CONSTANT_BUFFER_SIZE(i)`.
- **Dependencies:** Relies on `MW(x:y)` multiword bitfield convention and consumers that decode/encode via helpers like `DRF_VAL_MW` (mentioned in comments).
- **Integration role:** Hardware ABI contract for constructing compute queue entries; driver code must pick the exact QMD layout matching GPU class/version.
- **Risks:** High risk of silent GPU misbehavior if wrong QMD version is used or reserved bits are touched; bit offsets differ across versions.
- **Study notes:** Track evolution `00_06 -> 01_06 -> 01_07` (scheduler/dependency fields and HW-only fields become richer).

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/clc0c0qmd.h`
- **Purpose:** Auto-generated QMD layouts for class `C0C0`, versions `01_07`, `02_00`, `02_01`.
- **Important symbols/config:**
  - Newer control fields: `SM_GLOBAL_CACHING_ENABLE`, `RUN_CTA_IN_ONE_SM_PARTITION`, `IS_QUEUE`, dependent-QMD scheduling fields.
  - Versioned layout shifts: `CONSTANT_BUFFER_SIZE_SHIFTED4(i)` in `02_xx`; some fields move significantly in `02_01`.
  - Launch/runtime controls: queue sizing, CTA shape, barriers, local memory, semaphores/reductions, SM disable masks.
- **Dependencies:** Same MW bitfield machinery; used by command/QMD builders targeting `C0C0` compute engine generations.
- **Integration role:** Defines per-generation binary layout for compute dispatch metadata on newer chips than `A0C0`.
- **Risks:** `02_00/02_01` are not drop-in compatible with `01_07`; field relocations make copy-paste programming unsafe.
- **Study notes:** Build a per-version mapping table before touching QMD emit paths; `02_01` notably repacks early words.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/clc3c0qmd.h`
- **Purpose:** Auto-generated QMD definitions for class `C3C0`, version `02_02`.
- **Important symbols/config:**
  - Keeps `02_0x` style structure but adds/clarifies SM shared-memory tuning fields:
    - `MIN_SM_CONFIG_SHARED_MEM_SIZE`, `MAX_SM_CONFIG_SHARED_MEM_SIZE`,
    - `TARGET_SM_CONFIG_SHARED_MEM_SIZE`, `FREE_CTA_SLOTS_EMPTY_SM`,
    - `REGISTER_COUNT_V`.
  - Includes explicit `PROGRAM_ADDRESS_{LOWER,UPPER}` fields (vs older `PROGRAM_OFFSET`-only patterns).
- **Dependencies:** MW bitfield encode/decode helpers in low-level Nouveau/NVIDIA-style register packing code.
- **Integration role:** QMD ABI for later compute class; likely selected by chipset/class-specific dispatch code.
- **Risks:** Program address semantics differ from older layouts; wrong assumptions can break code location resolution.
- **Study notes:** Compare against `clc0c0qmd.h` `02_01` to isolate what changed at `02_02` for scheduler/SM config behavior.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/gm107_texture.xml.h`
- **Purpose:** Auto-generated texture image control (TIC2) descriptor bitfields for GM107.
- **Important symbols/config:**
  - Descriptor size/layout: `GM107_TIC2__SIZE` and words `0..7`.
  - Format encoding: `COMPONENTS_SIZES_*` (color, compressed, depth/stencil, ASTC/BC/ETC/EAC families).
  - Swizzle/type control: per-channel data types and `X/Y/Z/W_SOURCE`.
  - Addressing/layout: base address bits, header version, pitch/blocklinear/tile/GOB controls.
  - Sampling behavior in descriptor: anisotropy, LOD bias/clamp, multisample count, texture type, sRGB.
- **Dependencies:** Used with texture state emit code that packs TIC entries and binds them through TIC tables.
- **Integration role:** Hardware-facing contract for sampling resources on Maxwell (GM107) in graphics/compute paths.
- **Risks:** Incorrect format/layout bits can produce subtle corruption (wrong swizzle, wrong block geometry, invalid sampling).
- **Study notes:** When debugging texture issues, inspect word-0 format/sources, word-2 header mode, and word-3/4 tiling/type first.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_3d.xml.h`
- **Purpose:** Large auto-generated register map for the NVC0-family 3D engine (plus many NVE4/NVC8/TU102/GV100 aliases/extensions).
- **Important symbols/config:**
  - Core pipeline controls: depth/stencil/blend/rasterization/multisample/viewport/scissor.
  - Resource/state binding: RT/ZETA surfaces, vertex arrays/formats, TIC/TSC binding, constbuf binding, image slots.
  - Draw control: `VERTEX_BEGIN_GL`, index formats/limits, primitive restart, instancing/divisors.
  - Cache/flush and synchronization registers: `TIC_FLUSH`, `TSC_FLUSH`, `WRCACHE_FLUSH`, barriers/query ops.
  - Many `UNK*` registers indicate reverse-engineered or partially understood fields.
- **Dependencies:** Consumed by pushbuffer emission macros (`NVC0_3D(...)`) across the nvc0 Gallium driver.
- **Integration role:** Central hardware ABI constants for all 3D state programming and draw dispatch.
- **Risks:** Unknown (`UNK`) fields and cross-generation aliases can cause regressions if changed without chipset gating.
- **Study notes:** Treat as authoritative offsets/enums; pair with callsites in state emit code to understand actual used subset.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_compute.c`
- **Purpose:** Implements compute setup, state validation, resource binding/invalidation, and grid launch for NVC0-class compute.
- **Important symbols/config flow:**
  - `nvc0_screen_compute_setup`: one-time CP object binding and baseline hardware setup (MP limit, global/local/shared/code/TIC/TSC/aux constbuf).
  - Validation pipeline `validate_list_cp` + `nvc0_state_validate_cp`: ordered dirty-bit driven state emit.
  - Resource validators:
    - samplers/textures: `nvc0_validate_tsc/tic`, flushes, then 3D-side invalidation due to aliasing.
    - constbufs: uploads user constbuf(0) into `uniform_bo` or binds BO-backed buffers; flushes CB.
    - buffers/globals/surfaces: pushes aux metadata, buffer context refs, surface invalidation.
  - `nvc0_launch_grid`: validates state, uploads input, sets program/local/shared/GPR/barrier/block/grid params, launches direct or indirect.
- **Dependencies:** `nvc0_context.h`, `nvc0_compute.xml.h`, push macros (`BEGIN_NVC0`, `PUSH_DATA*`), bufctx/resource helpers, Gallium `pipe_grid_info`.
- **Integration role:** Bridge between Gallium compute API and Nouveau pushbuffer commands for CP engine.
- **Risks:**
  - Explicit TODO notes unresolved CP/3D aliasing issues (SSBO/atomic counters especially).
  - Heavy reliance on ordering/flush correctness; missing invalidation can cause stale reads/writes.
  - Indirect launch path uses macro/IB packet mechanics; offset/domain mistakes would be hard to diagnose.
- **Study notes:** Read alongside dirty-bit definitions and `nvc0_validate_*` helpers; aliasing policy between stage `5` (compute) and 3D stages is the key maintenance hotspot.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_compute.xml.h`
- **Purpose:** Auto-generated register/bitfield definitions for the NVC0 compute engine object/class.
- **Important symbols/config:**
  - Dispatch controls: `GRIDDIM_*`, `BLOCKDIM_*`, `CP_START_ID`, `LAUNCH`, `COMPUTE_BEGIN/END`.
  - Memory spaces: `LOCAL_BASE`, `SHARED_BASE/SIZE`, temp/local alloc registers.
  - Resource tables: `TSC/TIC address+limit`, `CB_*`, `IMAGE(i)` descriptors.
  - Sync/cache: `FLUSH` bits (`CODE`, `GLOBAL`, `CB`), `TIC_FLUSH`, `TSC_FLUSH`, `MEM_BARRIER`.
  - Global address windowing: `GLOBAL_BASE` (index/high/read/write flags).
- **Dependencies:** Used by compute emit paths via `NVC0_CP(...)` register macros.
- **Integration role:** Hardware command ABI consumed directly by `nvc0_compute.c` and related compute state code.
- **Risks:** Contains many unknown fields (`UNK*`); using undocumented bits without strict chipset validation is unsafe.
- **Study notes:** Cross-reference every register write in `nvc0_compute.c` to this header to separate required state from legacy/unknown setup writes.

