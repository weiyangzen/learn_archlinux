# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla197tex.h

Source group: `group-021673-2bb6cd948b66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla197tex.h`
- **Purpose:** Auto-generated register/bitfield map for NVIDIA texture descriptors and sampler state (`NVA197_*`), covering legacy header and header v2 layouts.
- **Important symbols/config:**  
  `NVA197_TEXHEAD0_COMPONENT_SIZES` (format enum), per-channel `*_DATA_TYPE`, swizzle `X/Y/Z/W_SOURCE`, address split (`OFFSET_LOWER/UPPER`), layout controls (`TEXTURE_TYPE`, `MEMORY_LAYOUT`, `GOBS_PER_BLOCK_*`), dimensions/mips (`WIDTH/HEIGHT/DEPTH/MAX_MIP_LEVEL`), anisotropy/LOD (`TEXHEAD3/6`), and sampler knobs (`NVA197_TEXSAMP*`).
- **Dependencies:** Pure macro header; consumed by code that packs texture/sampler descriptors. No local structs/functions.
- **Integration role:** Shared constant source for Nouveau/Mesa code emitting texture header pool and sampler pool entries for this class generation.
- **Risks:** Header v1/v2 confusion (`USE_TEXTURE_HEADER_VERSION2`), wrong blocklinear/pitch + GOB geometry combination, misuse of reserved bits, and swizzle/data-type mismatches causing silent rendering errors.
- **Study notes:** Treat as descriptor ABI; map each high-level API format/sampler mode to exact enum/bitfield once, then reuse centrally.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla1c0.h`
- **Purpose:** Auto-generated method list for `KEPLER_COMPUTE_B` class (`0xA1C0`) pushbuffer programming.
- **Important symbols/config:**  
  Class/method control (`SET_OBJECT`, `NO_OPERATION`, `WAIT_FOR_IDLE`), launch/copy path (`LAUNCH_DMA`, inline data, dst geometry/layout), cache invalidation methods, texture/sampler pool bindings (`SET_TEX_*_POOL_*`), program/QMD version checks, PCAS submission (`SEND_PCAS_*`), semaphore/report methods, perf counter programming blocks.
- **Dependencies:** Includes `nvtypes.h`; logically paired with QMD definitions in `cla1c0qmd.h` and texture headers referenced via pool bindings.
- **Integration role:** Main compute command interface used by driver command emitters to configure state and submit work to Kepler compute engine.
- **Risks:** Incorrect method sequencing (especially invalidations and WFI/no-WFI variants), address upper/lower packing mistakes, version mismatches (`SET/CHECK_*_VERSION`), and semaphore reduction misconfiguration.
- **Study notes:** Group methods by pipeline stage (setup, cache maintenance, submission, sync) when tracing command streams.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla1c0qmd.h`
- **Purpose:** Bitfield schema for compute Queue Meta Data (QMD) structures, versions `00_06` and `01_07`, using multi-word bit addressing.
- **Important symbols/config:**  
  `MW(x:y)` fields for invalidate flags, `PROGRAM_OFFSET`, CTA raster/thread dimensions, shared memory/L1 config, constant buffer descriptors, semaphore release blocks (`RELEASE0/1_*`), register/local-memory sizing, and debug IDs.
- **Dependencies:** Relies on MW-field extraction helpers (comment references `DRF_VAL_MW()` in `nvmisc.h` conventions). Consumed by code building QMD payloads for `A1C0`.
- **Integration role:** Defines exact binary layout of work descriptors submitted through compute queue scheduling methods.
- **Risks:** High risk of off-by-word/bit bugs, writing reserved/HW-only fields, and mixing `00_06` vs `01_07` semantics (queue/circular-queue and scheduling fields differ).
- **Study notes:** Build per-version packing tables/tests; never share one packer blindly across QMD versions.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla26f.h`
- **Purpose:** Class definition for `KEPLER_CHANNEL_GPFIFO_C` (`0xA26F`): channel control registers plus DMA pushbuffer/GPFIFO packet formats.
- **Important symbols/config:**  
  MMIO control struct (`NvA26FControl`: `Put/Get/Reference/GPGet/GPPut`), method opcodes (`SET_OBJECT`, semaphore, `MEM_OP_A/B`, `WFI`, `YIELD`), and packet encoding macros (`GP_ENTRY*`, `DMA_*` sec/tert op formats).
- **Dependencies:** Includes `nvtypes.h`; comments reference `dev_pbdma.ref`/`dev_ram.ref` as hardware spec sources.
- **Integration role:** Core FIFO submission ABI used by command transport layer before engine-specific class methods execute.
- **Risks:** Packet encoding errors (opcode/subchannel/count), alignment issues (`OFFSET_LOWER` fields), semaphore op misuse, and confusion from legacy/ignored fields.
- **Study notes:** Decode real pushbuffers against these macros to validate parser/encoder correctness.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cla297tex.h`
- **Purpose:** Newer texture/sampler descriptor header (`NVA297_*`) with extended compressed-format support and an added header v3.
- **Important symbols/config:**  
  Same core layout families as `A197` plus added formats (`ETC2`, `EAC`) and `TEXHEADV3` ASTC block enums; `USE_COMPONENT_SIZES_EXTENDED` replaces prior reserved behavior; includes v1/v2/v3 + sampler blocks.
- **Dependencies:** Macro-only ABI header; consumed by descriptor emit code for newer GPU classes.
- **Integration role:** Enables newer format capabilities while preserving familiar texture/sampler field model across generations.
- **Risks:** Wrong header-version selection (v2 vs v3), invalid compressed-format enum/header pairing, and subtle normalization/swizzle/layout mismatches.
- **Study notes:** Compare directly with `cla197tex.h` to isolate generational deltas (new formats + v3 path).

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clb06f.h`
- **Purpose:** `MAXWELL_CHANNEL_GPFIFO_A` (`0xB06F`) channel/packet ABI, analogous to `A26F` but with Maxwell-era method changes.
- **Important symbols/config:**  
  Control struct (`Nvb06FControl`) and standard submission methods; semaphore gains reduction op/format; memory ops moved to `MEM_OP_C/D` (commented replacement for `A/B`); `WFI` adds scope; richer `YIELD` modes.
- **Dependencies:** Includes `nvtypes.h`; same FIFO packet macro families as Kepler channel headers.
- **Integration role:** Transport-layer command channel for Maxwell, feeding engine classes with updated synchronization/memory-control semantics.
- **Risks:** Porting bugs from `A26F` due to `MEM_OP` renaming/bitfield changes, incorrect semaphore reduction encoding, and wrong `WFI` scope causing ordering bugs.
- **Study notes:** When supporting both Kepler and Maxwell channels, keep per-class method maps explicit instead of assuming binary compatibility.

