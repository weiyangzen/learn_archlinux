# Research: sources/graphics/mesa/src/freedreno/registers/adreno/a6xx.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/registers/adreno/a6xx.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx.xml/chunk-0177c848f1b8-00001-of-00002_research.md` |
| 2 | 262144-279250 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx.xml/chunk-0177c848f1b8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0177c848f1b8-00001-of-00002`

## CHUNK Notes: `sources/graphics/mesa/src/freedreno/registers/adreno/a6xx.xml` (bytes 0–262144)

### Purpose
- XML register database for Freedreno Adreno GPUs, centered on `domain name="A6XX"` but carrying per-generation mappings for `A6XX`, `A7XX`, and `A8XX`.
- Defines register addresses, bitfields, enums, arrays, and variant-specific layouts used to generate/validate driver-facing register headers and packet programming.
- Encodes intended usage lifecycle via `usage="init|cmd|draw|compute|blit|resolve"` to separate IB1-style setup state from per-pass/per-draw state.

### Important symbols and configuration
- Top-level imports: common enums/PM4/descriptors/perf counters (`adreno_common.xml`, `adreno_pm4.xml`, `a6xx_enums.xml`, `a7xx_enums.xml`, `a8xx_*`).
- Core interrupt/fault masks:
  - `A6XX_RBBM_INT_0_MASK`, `A6XX_CP_INT`
  - `A8XX_CP_GLOBAL_INT_MASK`, `A8XX_CP_INTERRUPT_STATUS_MASK_PIPE`, `A8XX_CP_HW_FAULT_STATUS_MASK_PIPE`
- Major hardware blocks covered in this chunk:
  - CP (ringbuffers, ROQ, context switch, preemption, protection, crashdump/debug)
  - RBBM/DBGC (status, interrupt control, perf counters, debug bus)
  - UCHE/GBIF/VBIF (cache and fabric configuration)
  - GRAS/RB/VPC/PC/VFD/SP/TPL1 pipeline programming
  - Resolve/blit paths (`CCU_RESOLVE`, `A2D`, RB/TPL1/SP 2D controls)
- Repeated generation remaps are explicit (same logical reg names at different offsets per `variants`), especially dense in A8XX where unslice/slice + LPAC/BV paths appear.

### Dependencies and coupling
- Strong type coupling to external enum/type defs from imported XML files (e.g., `a6xx_format`, `a6xx_tile_mode`, `adreno_compare_func`, PM4/event enums).
- Consumed by codegen/parsing tools that understand this schema (`rules-fd.xsd`) and variant expressions.
- Semantic coupling with command emission logic: many comments tie fields to packet handlers (`CP_SET_DRAW_STATE`, `CP_SET_BIN_DATA`, `CP_EVENT_WRITE7`, visibility stream, multiview, LRZ behavior).

### Integration role in driver stack
- Acts as hardware contract for:
  - Command stream setup and validation.
  - Register packing/unpacking with correct bit widths/shifts.
  - Per-stage state programming for graphics/compute/blit/resolve.
  - Perf/debug tooling (perf counters, fault status, debug bus trace, crashdump scripting).
- The `usage` tags provide practical guidance for state-bucket partitioning and command buffer layering (init/cmd vs renderpass/blit overwrite state).

### Risks and sharp edges
- Variant drift risk: same register name with different offsets/bit layouts across gens can cause silent misprogramming if variant guards are wrong.
- Duplicate/aliased naming and overlapping offsets exist by design (generation-dependent reuse); tooling must honor `variants` strictly.
- Numerous `UNKNOWN_*`, tentative docs, and “guess” comments indicate reverse-engineered uncertainty; behavior can differ on specific SKUs/firmware.
- Mixed-width and alignment-sensitive addresses (`reg64`, `waddress`, `align`) are easy failure points for buffer base programming.
- `usage` appears partial (“each register actually used by driver should have usage defined”): absence is not equivalent to unused.

### Study notes
- Start by tracing one path end-to-end: CP submission (`CP_RB_*`) -> draw state (`GRAS/RB/VPC/PC/SP`) -> resolve/blit (`RB_RESOLVE_*`, `GRAS_A2D_*`, `TPL1_A2D_*`).
- Treat A8XX as a structural fork (pipe/slice/global splits, LPAC/BV additions), not just offset changes.
- LRZ/VRS sections are heavily documented and central to correctness/perf; worth focused reading.
- This chunk ends mid-definition (`SP_CS_WGE_CNTL`), so compute-state coverage is incomplete in this partial view.

### Chunk 2: `chunk-0177c848f1b8-00002-of-00002`

## [sources/graphics/mesa/src/freedreno/registers/adreno/a6xx.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/registers/adreno/a6xx.xml) (chunk-0177c848f1b8-00002-of-00002)

**Purpose**
- This chunk defines late-file register metadata for Adreno A6XX/A7XX/A8XX in Freedreno XML: mainly compute dispatch control (`SP_CS_*`), state invalidation/update paths (`SP_UPDATE_CNTL`), event sequencing (`CP_EVENT_*`), and CX/PDC debug/power-control domains.
- It is declarative hardware interface data used to generate/drive pack/unpack macros and command stream programming consistency.

**Important symbols and configuration**
- Compute NDRange and launch control:
  - `SP_CS_NDRANGE_0..7` (`A7XX-`): local sizes (minus-one encoding), global sizes, global offsets, last workgroup size.
  - `SP_CS_WGE_CNTL` (`A7XX-`): `LINEARLOCALIDREGID`, `THREADSIZE`, `WORKGROUPRASTORDERZFIRSTEN`, `WGTILEWIDTH/HEIGHT`.
  - `SP_CS_KERNEL_GROUP_{X,Y,Z}` appear for both `A6XX` and `A7XX-`, noted as unused by Vulkan blob.
- State initiators and event hooks:
  - `SP_DRAW_INITIATOR`, `SP_KERNEL_INITIATOR`, `SP_EVENT_INITIATOR` for both A6XX and A7XX+ offset spaces.
  - `CP_EVENT_START/END`, `CP_2D_EVENT_START/END` with comments describing required event sequence ordering.
- Load-state invalidation/reset:
  - `SP_UPDATE_CNTL` defined separately for `A6XX`, `A7XX`, `A8XX`; bit layouts differ (notably bindless/UAV/shared-const fields).
  - `SP_CS_BINDLESS_INVALIDATE`, `SP_GFX_BINDLESS_INVALIDATE`.
- Bindless/shared-const mirrors:
  - `HLSQ_CS_BINDLESS_BASE` mirrors `SP_CS_BINDLESS_BASE`.
  - `HLSQ_BINDLESS_BASE` mirrors `SP_GFX_BINDLESS_BASE`.
  - `HLSQ_SHARED_CONSTS` (`A6XX`) documents shared-constant mode behavior and unit changes (dword vs vec4 semantics).
- Low-level platform domains:
  - `A6XX_PDC` + `A6XX_PDC_GPU_SEQ`: GPU power/sequence controller registers.
  - `A6XX_CX_DBGC` / `A7XX_CX_DBGC`: debug bus select/control, with A7XX bitfield shift change for `PING_BLK_SEL`.
  - `A6XX_CX_MISC`: cache controls, fuse/value/status flags (`FASTBLEND`, `LPAC`, `RAYTRACING`, freq limit fields).

**Dependencies and cross-links**
- Depends on enums/types declared elsewhere in XML: `a3xx_regid`, `a6xx_threadsize`, `a6xx_bindless_descriptor_size`, `a6xx_const_ram_mode`, `vgt_event_type`, `a5xx_address_mode`.
- Multiple fields explicitly require consistency with other registers (example: `THREADSIZE` must match `SP_CS_CTRL`).
- Mirrors imply synchronization between SP and HLSQ programming paths.

**Integration role**
- This data underpins Freedreno/Turnip command emission for compute dispatch geometry, shader/resource state updates, and event/context-roll control.
- Variant-tagged definitions (`A6XX`, `A7XX-`, `A8XX`) are critical for generation-time/runtime selection across GPU generations.

**Risks**
- Variant mismatch risk: same logical register names at different offsets/field layouts across gens can cause silent misprogramming.
- Encoding traps: local size fields are “value minus one”; incorrect handling causes wrong workgroup dimensions.
- State invalidation hazards: wrong `SP_UPDATE_CNTL` bits may leave stale `CP_LOAD_STATE6` state.
- Several `TODO`/`UNKNOWN` notes indicate partially reverse-engineered behavior (`KERNELDIM`, `HLSQ_UNKNOWN_*`, undiscovered valid range `0xbe20..0xbe33`).

**Study notes**
- Verify how this XML is consumed by generated headers and pack macros in Freedreno to confirm field-name usage.
- Compare `SP_UPDATE_CNTL` usage paths between A6XX/A7XX/A8XX drivers to catch generation-specific bit assumptions.
- Trace event emission code against the documented `CP_EVENT_*` sequence comments; ordering appears semantically significant.
- Prioritize follow-up on `KERNELDIM` and tiled dispatch fields (`WGTILEWIDTH/HEIGHT`) since they affect compute scheduling behavior.
