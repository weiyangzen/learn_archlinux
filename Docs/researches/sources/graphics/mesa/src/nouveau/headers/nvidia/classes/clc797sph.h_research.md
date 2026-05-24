# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc797sph.h

Source group: `group-021682-6a9560553e43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc6c0qmd.h`

- **Purpose:** Auto-generated bitfield map for NVIDIA compute Queue Meta Data (QMD) layouts for class `C6C0`, covering versions `02_03`, `02_04`, and `03_00`.
- **Important symbols/config:**
  - Core queue pointers/counters: `OUTER_PUT/GET`, `INNER_PUT/GET`, overflow/sticky bits.
  - Scheduling/dependency controls: `QMD_GROUP_ID`, `REQUIRE_SCHEDULING_PCAS`, `DEPENDENT_QMD*`, `DEPENDENCE_COUNTER`, `SELF_COPY_ON_COMPLETION`.
  - Cache/memory behavior: invalidate flags, membar types, shared-memory config fields, CTA raster/thread dimensions.
  - Launch/program binding: `PROGRAM_ADDRESS_*`, `PROGRAM_PREFETCH_*`, constant-buffer address/size/valid arrays.
  - Sync/release semaphores: `RELEASE0/1` in v02; expanded `RELEASE0/1/2` with richer payload/interrupt/structure controls in v03.
  - `HW_ONLY_*` fields indicate scheduler/runtime-owned state not for normal software writes.
- **Dependencies:** Relies on `MW(x:y)` multi-word field convention and downstream helpers (e.g., `DRF_VAL_MW`-style extract/set logic); no local functions/types.
- **Integration role:** Acts as ABI contract between Nouveau command submission code and firmware/hardware QMD parser; packing must follow exact versioned layout.
- **Risks:**
  - Version drift (`02_03` vs `02_04` vs `03_00`) can silently corrupt submission semantics.
  - Writing reserved/HW-only bits can cause undefined scheduling behavior.
  - Many similarly named fields changed position/meaning between versions (especially dependency and release sections).
- **Study notes:** Track per-version deltas explicitly; when debugging compute launch issues, first confirm selected QMD version and semaphore/dependency encoding.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc76f.h`

- **Purpose:** Register/method definitions for `AMPERE_CHANNEL_GPFIFO_B` (`0xC76F`), including channel control structure, pushbuffer methods, semaphore ops, memory ops, and GPFIFO entry formats.
- **Important symbols/config:**
  - Class ID/type: `AMPERE_CHANNEL_GPFIFO_B`, `NVC76F_TYPEDEF`.
  - MMIO control block: `Nvc76fControl` (`Put/Get/PutHi/GetHi/GPGet/GPPut/...`).
  - Pushbuffer methods: `SET_OBJECT`, semaphore A/B/C/D, `NON_STALL_INTERRUPT`, `WFI`, `YIELD`, `CLEAR_FAULTED`.
  - Memory/TLB ops: `MEM_OP_A/B/C/D` with invalidate scope, replay mode, ack type, PDB aperture/address, operation selector.
  - GPFIFO entry encoding: `GP_ENTRY0/1` fetch/get/length/sync/opcode.
  - DMA method packet formats: incrementing, non-incrementing, one-increment, immediate, subdevice-mask controls, end-segment.
- **Dependencies:** Includes `nvtypes.h` for `NvU32`; depends on shared bitfield macro conventions (`x:y`) used throughout NVIDIA class headers.
- **Integration role:** Defines low-level command-stream ABI for channel submission and synchronization; used by driver command emitters and channel management paths.
- **Risks:**
  - `MEM_OP_D` ordering requirement (“must be preceded by A-C”) is easy to violate.
  - Deprecated/legacy aliases can confuse intent (`FB_FLUSH`, old MEM_OP semantics).
  - Incorrect opcode/field packing in DMA/GPFIFO entries can desynchronize engines or fault channels.
- **Study notes:** Build a method sequencing checklist (object bind → semaphore/membar/mem-op ordering → WFI/yield/fault clear) and keep separate decode tables for GPFIFO vs DMA packet formats.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc797sph.h`

- **Purpose:** Auto-generated bitfield definitions for Shader Program Header (SPH) state, version 4, types `T1` and `T2` for class `C797`.
- **Important symbols/config:**
  - Common header identity: `SPH_TYPE`, `VERSION`, `SHADER_TYPE`, `SASS_VERSION`.
  - Execution/resource fields: local memory low/high size, thread/topology metadata, output vertex/store request ranges.
  - Attribute/system-value mappings:
    - `T1`: mostly boolean presence maps (`IMAP/OMAP/VMAP`, generic and texture channels).
    - `T2`: richer interpolation mode encoding (`UNUSED/CONSTANT/PERSPECTIVE/SCREEN_LINEAR`) per component.
  - Pixel-specific outputs in `T2`: color component omap bits, depth/sample mask/interlock/coverage flags.
  - Extended map bits (`*_EXT`) expand mapping ranges beyond base blocks.
- **Dependencies:** Uses `MW(...)` multi-word bitfield encoding and external helpers for field extraction/insertion; no executable logic in file.
- **Integration role:** Hardware-facing schema for shader header packing at pipeline compile/emit time (vertex/tess/geom/pixel stages).
- **Risks:**
  - Mixing T1/T2 encodings yields wrong interpolation/output routing.
  - Mis-set system-value maps can produce subtle stage I/O corruption without immediate faults.
  - Reserved/padding bits should remain controlled to avoid future incompatibilities.
- **Study notes:** Treat `T1` and `T2` as different semantic models, not just different offsets; validate stage-specific IMAP/OMAP/VMAP against compiler-generated shader IO signatures.

