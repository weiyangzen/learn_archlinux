## `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json` (chunk 2/3)

### Purpose
This chunk is a schema table for GFX12 PM4 packet layouts, focused on `meg` and `mec` command streams. It defines:
- Per-packet enums (symbolic values for control fields).
- Per-word bitfield maps (`word` -> `a`/`b`/`c` variants with `bits` ranges).
- Hardware-facing packet structure for command processor programming.

### Important symbols/configuration in this chunk
- Repeated packet framing: `word 1` is almost always `PM4_TYPE_3_HEADER`.
- Major `meg` packets shown: `ACQUIRE_MEM`, `ATOMIC_MEM`, `COND_WRITE`, `COPY_DATA`, dispatch/draw packets, `DMA_DATA`, `EVENT_WRITE`, `RELEASE_MEM`, `WAIT_REG_MEM`, `WAIT_REG_MEM64`, `WRITE_DATA`, and register load/set families (`LOAD_*`, `SET_*`).
- Major `mec` packets shown: overlapping command set with compute/ACE-specific variants like `DISPATCH_TASKMESH_*_ACE`, plus differences in enum options and control bits.
- Key control families:
  - Synchronization/cache: `ACQUIRE_MEM`, `RELEASE_MEM`, `WAIT_*`, `INVALIDATE_TLBS`, `HDP_FLUSH`.
  - Memory/data movement: `COPY_DATA`, `DMA_DATA`, `WRITE_DATA`, atomics.
  - Dispatch/draw/task-mesh launch controls and initiator words.
  - Register programming: `LOAD_*`, `SET_*`, `REG_RMW`, `CONTEXT_REG_RMW`.
- Bitfield discipline is explicit, with many `reserved*` fields and aligned address low bits (`31:2` / `31:3`) indicating alignment requirements.

### Dependencies and integration role
- This JSON is a data dependency for AMD packet handling in Mesa (table-driven packet encode/decode/validation/generation workflows).
- It encodes hardware contract details (field widths, enum values, packet-word layouts) that higher-level command submission logic depends on.
- `meg` and `mec` coexistence indicates engine-specific packet dialects must be selected correctly by queue/engine type.

### Risks and sharp edges
- Engine divergence risk: similarly named packets differ between `meg` and `mec` (field presence, enum options, reserved regions).
- Reserved-bit handling risk: writing nonzero to `reserved*` fields can cause undefined behavior.
- Address alignment risk: low bits reserved in many address fields; incorrect alignment can silently corrupt packet semantics.
- Semantic aliasing/overlap risk: some fields share bit positions under different naming contexts (for example in DMA flags), requiring exact per-packet interpretation.
- Chunk-boundary risk: this is a partial view; beginning and end are truncated (e.g., starts mid-structure, ends mid-`EXECUTE_INDIRECT_V2`), so full packet inventory and cross-references require other chunks.

### Study notes
- Read packet families comparatively (`meg` vs `mec`) before implementing helpers; do not assume identical layouts.
- Treat enum blocks as authoritative symbolic constants; avoid hardcoding magic numbers elsewhere.
- For validation tooling, prioritize checks for:
  - Reserved bits zeroed.
  - Address alignment constraints.
  - Engine-appropriate packet variant selection.
  - Mutual consistency across `word` variants (`a`/`b`/`c`) for shared packet names.
