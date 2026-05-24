# Research: sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json/chunk-ddfba92456c4-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json/chunk-ddfba92456c4-00002-of-00003_research.md` |
| 3 | 524288-633310 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json/chunk-ddfba92456c4-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ddfba92456c4-00001-of-00003`

## CHUNK Research Notes: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json` (chunk `00001/00003`)

- **Purpose**
  - Declarative PM4 packet schema for AMD GFX12 command processor programming.
  - Encodes packet layouts (bitfields per dword) plus enum value maps for legal field values.
  - Appears to be table data used by tooling/codegen/validation rather than executable logic.

- **Important symbols/configuration in this chunk**
  - Top-level keys: `legal_notices`, `pm4_types`, `pm4_packets`.
  - `pm4_types` defines generic header formats by engine: `pfp`, `meg`, `mec`.
  - Packet body schema pattern: `word` -> `"1"`, `"2"`, ... with variant views (`a`, `b`, `c`, `d`) for alternative interpretations of same dword.
  - Frequent control packets covered here include: `ACQUIRE_MEM`, `RELEASE_MEM`, `WAIT_REG_MEM`, `WAIT_REG_MEM64`, `COPY_DATA`, `DMA_DATA`, `WRITE_DATA`, `EVENT_WRITE`, `INDIRECT_BUFFER`, `EXECUTE_INDIRECT`, `EXECUTE_INDIRECT_V2`, many draw/dispatch variants, and register load/set families.
  - Many enums model cache policy/temporal hints (`rt/nt/ht/lu`), engine routing (`micro_engine` vs `prefetch_parser`), synchronization/interrupt behavior, and indirect execution modes.

- **Dependencies and coupling**
  - Strongly coupled to GFX12 PM4 hardware spec and engine-specific packet semantics.
  - Coupled to consumers that interpret this JSON schema (likely Mesa AMD packet encode/decode helpers or generators).
  - Address field encodings rely on alignment conventions (`addr_lo` often starts at bit 2/3/4), so callers must pre-align addresses.

- **Integration role**
  - Serves as a central source-of-truth for packet structure metadata in the AMD backend.
  - Enables consistent packing/unpacking, validation, and possibly documentation emission across many packet types without hardcoding bitfields everywhere.
  - Bridges higher-level draw/dispatch/sync logic to low-level PM4 command streams.

- **Risks / sharp edges observed in this partial chunk**
  - High reserved-bit density: accidental nonzero writes can trigger undefined behavior on hardware.
  - Enum aliasing/overlap exists in places (e.g., multiple names mapping to same value), which can cause semantic ambiguity in tooling.
  - Inconsistent naming patterns (`num_dword` vs `num_dwords`, mixed `reserved` numbering) can cause parser assumptions to break if they expect strict naming.
  - Some fields share identical bit locations with different labels in alternate interpretations (expected but risky if consumer ignores variant context).
  - Chunk ends mid-`WRITE_DATA`; packet coverage is incomplete in this view, so conclusions are partial.

- **Study notes**
  - Treat `word[1]` as the PM4 type-3 header anchor almost everywhere; operation-specific payload starts at `word[2]`.
  - For each packet, decode path should be: select opcode -> select engine variant -> select dword variant (`a/b/c/...`) by mode bits (`src_sel`, `dst_sel`, etc.).
  - Sync/memory ordering behavior is spread across `ACQUIRE_MEM`, `RELEASE_MEM`, `WAIT_*`, `DMA_DATA`, and `COPY_DATA`; these should be studied together for barrier correctness.
  - Indirect execution packets (`INDIRECT_BUFFER`, `EXECUTE_INDIRECT*`, draw/dispatch indirect variants) are key for command processor-driven work amplification and deserve focused tracing in later chunks.

### Chunk 2: `chunk-ddfba92456c4-00002-of-00003`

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

### Chunk 3: `chunk-ddfba92456c4-00003-of-00003`

## Chunk Notes: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json` (chunk 3/3)

### Purpose
This tail chunk defines GFX12 PM4 packet layouts (Type-3 commands) and the `execute_indirect_v2_structures` formats for both `pfp` and `mec`. It is a schema-style hardware interface map: per-command enums plus exact bit ranges for each dword/word variant.

### Important symbols and configuration
- **Synchronization / signaling packets**
  - `RELEASE_MEM`: richest control surface here (`event_type`, `event_index`, `gcr_cntl`, `dst_sel`, `int_sel`, `data_sel`, MES-related fields, optional compare/int context payload paths).
  - `WAIT_REG_MEM` and `WAIT_REG_MEM64`: polling predicates (`function`), source (`mem_space`), op mode (`operation`), ref/mask/poll interval.
  - `FENCE_WAIT_MULTI`: multi-fence polling with engine/cache policy.
- **Command stream control**
  - `INDIRECT_BUFFER`: IB base/size, chaining, VMID, privilege, temporal policy.
  - `REWIND`, `NOP`.
- **Register programming packets**
  - `SET_CONFIG_REG`, `SET_SH_REG`, `SET_SH_REG_INDEX`, `SET_UCONFIG_REG`, plus `*_PAIRS` / packed forms.
  - `LOAD_SH_REG_INDEX` for memory-driven shader-reg loading.
- **Memory/cache/TLB operations**
  - `WRITE_DATA`, `INVALIDATE_TLBS`, `PRIME_UTCL2`, `HDP_FLUSH`.
- **Instrumentation**
  - `PERF_COUNTER_WINDOW`, `PERFMON_CONTROL`, `TIMESTAMP`.
- **Indirect execution structure tables**
  - `execute_indirect_v2_structures` for `pfp` and `mec` include `InitMemcpy`, `UpdateMemcpy`, `Dispatch`, `Dispatch_TaskMesh`, and userdata/draw-related formats (with engine-specific differences).

### Dependencies
- Depends on PM4/GFX12 naming conventions and shared header semantics (`PM4_TYPE_3_HEADER`).
- Data dependency for packet-building/parsing layers that must match these bitfield definitions exactly.
- Cross-coupled with engine-specific paths (`pfp` vs `mec`) and indirect execution logic.

### Integration role
This chunk is the low-level contract between higher-level driver command emission and GPU firmware/hardware decode. It centralizes packet metadata so emit/validation/generation paths can remain table-driven instead of hardcoding bit positions in multiple places.

### Risks
- **Bitfield correctness risk:** many reserved bits and split address forms (`*_lo` with low-bit reservation) make off-by-one/shift bugs likely.
- **Semantic mismatch risk:** `WAIT_REG_MEM` vs `WAIT_REG_MEM64`, and `RELEASE_MEM` mode combinations (`dst_sel`/`int_sel`/`data_sel`) are easy to misuse.
- **Engine divergence risk:** `execute_indirect_v2` structs differ between `pfp` and `mec`; mixing layouts can corrupt indirect execution.
- **Forward-compat risk:** reserved values/fields may become meaningful later; writers must preserve defined reserved behavior.

### Study notes
- Read commands by functional clusters: sync/fence, register writes, memory/cache ops, indirect execution.
- For each packet, map:
  1. enum value space,
  2. word index,
  3. bit slices,
  4. mutually exclusive word variants (`a`/`b`/`c` paths).
- Pay special attention to address alignment encodings (`bits 31:2` / `31:3`) and to `temporal`/cache policy fields that can affect performance and ordering.
