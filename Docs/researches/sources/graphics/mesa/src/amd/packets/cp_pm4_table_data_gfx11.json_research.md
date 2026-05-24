# Research: sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json/chunk-0b23199b4cf1-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json/chunk-0b23199b4cf1-00002-of-00003_research.md` |
| 3 | 524288-610784 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json/chunk-0b23199b4cf1-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0b23199b4cf1-00001-of-00003`

### CHUNK Notes — `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json` (bytes `0-262144`, chunk `chunk-0b23199b4cf1-00001-of-00003`)

- **Purpose**
  - Declarative schema for GFX11 PM4 command packets, not executable logic.
  - Encodes packet header layout (`Type-3`) and per-packet field maps/enums for multiple CP engines (`pfp`, `meg`, `mec`).
  - Likely used to generate/validate packet structs, encoders, decoders, or docs in Mesa’s AMD command submission stack.

- **Important symbols/configuration in this chunk**
  - Top-level keys: `legal_notices`, `pm4_types`, `pm4_packets`.
  - `pm4_types` defines common Type-3 header bitfields:
    - `pfp`/`meg`: include `predicated`, `shader`, `reset_filter_cam`, `it_opcode`, `count`, `type`.
    - `mec`: reduced header control fields (no `predicated`/`shader` bits shown here).
  - `pm4_packets.pfp` contains many packet specs with:
    - `enum` blocks: symbolic values for control bits.
    - `word` blocks: DWord-by-DWord bit slices (`bits`, `bits_int`, alternatives `a/b/c/d`).
  - Major packet families visible: sync/cache (`ACQUIRE_MEM`, `RELEASE_MEM`, `WAIT_REG_MEM*`, `INVALIDATE_TLBS`), memory ops (`COPY_DATA`, `DMA_DATA`, `WRITE_DATA`, atomics), state/register programming (`SET_*`, `LOAD_*`, `REG_RMW`, `CONTEXT_*`), draw/dispatch (`DRAW_*`, `DISPATCH_*`, mesh/task variants), control flow (`COND_*`, `INDIRECT_BUFFER`, `EXECUTE_INDIRECT*`), events/queries (`EVENT_WRITE*`, `OCCLUSION_QUERY`).

- **Dependencies and integration role**
  - Depends on external PM4 semantic knowledge (opcode IDs, register spaces, engine behavior) not fully present in this chunk.
  - Integrates as a source-of-truth table for CP packet ABI; downstream code must map runtime commands onto these bit layouts exactly.
  - Multi-engine duplication (`pfp` and beginning of `meg`) suggests engine-specific variants are expected, not accidental.

- **Risks / correctness traps**
  - Heavy use of `reserved*` fields: accidental writes can cause undefined hardware behavior.
  - Same bit positions used for different labels in variant views (example in `DMA_DATA` word 7: `dis_wc` and `disable_wr_confirm` both at bit 31) can confuse tooling if variant selection is wrong.
  - Address fields often omit low alignment bits (`addr_lo` as `31:2`, `31:3`, etc.); encoder must shift/align properly.
  - Many enums include `reserved*` values; caller-side validation is required.
  - Engine-specific enum differences (`engine_sel` meanings vary by packet/engine) can cause subtle bugs if reused generically.
  - Chunk is truncated mid-`meg.ACQUIRE_MEM`; analysis is partial.

- **Study notes**
  - Treat each packet as a mini ABI contract: header + word index + variant (`a/b/c/d`) + enum mapping.
  - For reverse-engineering, start with synchronization/memory packets (`ACQUIRE_MEM`, `RELEASE_MEM`, `WAIT_REG_MEM`, `COPY_DATA`) since they drive ordering/visibility.
  - Build a cross-reference table by packet: `word# -> field -> enum -> engine` to catch alias/variant differences early.

### Chunk 2: `chunk-0b23199b4cf1-00002-of-00003`

## CHUNK `chunk-0b23199b4cf1-00002-of-00003`  
Source: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json` (bytes `262144-524288`)

### Purpose
- This chunk is a middle slice of the GFX11 PM4 packet metadata table.
- It defines Type-3 packet layouts (`PM4_TYPE_3_HEADER` + per-word bitfields) for many command processor packets.
- It covers late `gfx` packet definitions and begins the `mec` section (compute engine variants).

### Important Symbols / Configuration
- Core schema pattern:
  - `enum`: symbolic values for bitfield choices.
  - `word`: per-DWORD layout (`"1"`, `"2"`, …), often with alternative interpretations (`a`/`b`/`c`/`d`/`e`) based on enum-selected mode.
  - Bit metadata uses `bits`, `bits_str`, `bits_int`.
- Major packet families in this slice:
  - Memory/atomic/sync: `ATOMIC_GDS`, `ATOMIC_MEM`, `ACQUIRE_MEM`, `RELEASE_MEM`, `WRITE_DATA`, `WAIT_REG_MEM`, `WAIT_REG_MEM64`, `FENCE_WAIT_MULTI`, `INVALIDATE_TLBS`, `HDP_FLUSH`.
  - Copy/DMA: `COPY_DATA`, `DMA_DATA`, `DMA_DATA_FILL_MULTI`.
  - Register state load/set/rmw: `LOAD_*_REG`, `LOAD_*_REG_INDEX`, `SET_*_REG`, `SET_*_REG_INDEX`, `SET_SH_REG_OFFSET`, `REG_RMW`, `CONTEXT_REG_RMW`, `CONTEXT_CONTROL`.
  - Dispatch/draw/event: `DISPATCH_*`, `DRAW_*`, `EVENT_WRITE`, `EVENT_WRITE_ZPASS`, `TIMESTAMP`, `STRMOUT_BUFFER_UPDATE`, `COND_WRITE`.
- Notable control enums:
  - Cache policy (`lru/stream/noa/bypass`) appears repeatedly.
  - Address mode/select enums (`src_sel`, `dst_sel`, `mem_space`, `write_space`, `index`, `data_format`) drive alternative word interpretation.
  - Synchronization/interrupt knobs in `RELEASE_MEM` and wait packets are richly parameterized.

### Dependencies
- Depends on shared PM4 packet semantics and opcode-to-structure mapping defined elsewhere in the same JSON and consumers.
- This chunk alone does not show consuming code, but it is clearly designed for tooling/runtime that parses or emits CP PM4 command streams.

### Integration Role
- Acts as a machine-readable contract between software command emitters/parsers and GFX11 hardware packet format.
- Provides both graphics (`gfx`) and compute (`mec`) command variants, enabling engine-specific packet emission with different legal fields/enums.

### Risks / Pitfalls
- Reserved-bit density is high; writing nonzero reserved fields can cause undefined behavior.
- Same bit labeled with two names in places (example in `DMA_DATA` word7 bit31: `dis_wc` and `disable_wr_confirm`) can confuse generators.
- Many packets overload the same word with multiple layouts (`a`/`b`/`c` variants); wrong branch selection can corrupt addresses/data.
- Alignment-sensitive address fields (`addr_lo` starting at bit2/bit3) require correct low-bit zeroing.
- `gfx` vs `mec` definitions are similar but not identical (enum sets/flags differ), so cross-engine reuse without gating is risky.

### Study Notes
- Best reading strategy: packet-by-packet, first decode word2 control bits, then select the correct downstream word variants.
- Compare `gfx` and `mec` versions of the same packet (`COPY_DATA`, `DMA_DATA`, `EVENT_WRITE`, `ATOMIC_*`) to identify engine-specific deltas.
- Pay special attention to synchronization packets (`RELEASE_MEM`, `WAIT_*`, `FENCE_WAIT_MULTI`) since they combine cache, interrupt, and ordering behavior in compact bitfields.

### Chunk 3: `chunk-0b23199b4cf1-00003-of-00003`

## CHUNK Notes — `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json` (chunk `...00003-of-00003`)

### Purpose
This chunk defines the **late portion of GFX11 PM4 packet metadata**: packet layouts (word-by-word bitfields), enum value maps, and auxiliary structure formats for `EXECUTE_INDIRECT_V2`. It is declarative schema data used to encode/decode/validate command stream packets.

### Important symbols/configuration
- Packet definitions include control/sync/memory/register operations:
  - `INDIRECT_BUFFER`, `INVALIDATE_TLBS`, `LOAD_SH_REG_INDEX`
  - `RELEASE_MEM`, `WAIT_REG_MEM`, `WAIT_REG_MEM64`, `WRITE_DATA`
  - `SET_CONFIG_REG`, `SET_SH_REG`, `SET_SH_REG_INDEX`, `SET_UCONFIG_REG`
  - `TIMESTAMP`, `PERFMON_CONTROL`, `PERF_COUNTER_WINDOW`, `PRIME_UTCL2`, `NOP`, etc.
- Common enum knobs repeatedly used:
  - `cache_policy`: `lru/stream/noa/bypass`
  - wait/compare behavior: `function`, `operation`, `mem_space`
  - destination/interrupt/data routing: `dst_sel`, `int_sel`, `data_sel`, `mes_action_id`
- Bitfield detail is explicit per dword (`word -> a/b/c...` variants), including alignment constraints like low-bit reservation in addresses (`..._addr_lo` with reserved low bits).
- `execute_indirect_v2_structures.pfp` defines packed layouts for:
  - memcpy init/update tuples
  - SRD build offsets
  - user-data formats (graphics vs compute)
  - draw/dispatch/dispatch_mesh indirect argument mapping (`*_loc`, `offset`, `*_initiator`)

### Dependencies
- Depends on shared PM4 conventions:
  - `PM4_TYPE_3_HEADER` (referenced as header for each packet).
  - Existing parser/generator logic that understands this JSON schema shape (`enum`, `word`, bit ranges, alternative layout variants `a/b/c/...`).
- Implicitly tied to GFX11 packet semantics in surrounding Mesa AMD command submission code.

### Integration role
- Acts as a **single source of truth** for packet field encoding and decode tooling on GFX11.
- `EXECUTE_INDIRECT_V2` sub-structures bridge high-level indirect execution features to low-level packed memory layout used by PFP/firmware-facing paths.

### Risks
- High sensitivity to bit positions and enum values; a one-bit mismatch can cause GPU hangs, invalid memory writes, or silent synchronization bugs.
- Multiple layout variants (`a/b/c/d`) and many reserved fields increase risk of using wrong form for a given mode.
- Ambiguous or sparsely documented fields (`reserved*`, MES-related knobs, offload flags) may be misused without cross-checking hardware docs.

### Study notes
- Trace a few critical packets end-to-end (`RELEASE_MEM`, `WAIT_REG_MEM64`, `WRITE_DATA`) in code that emits PM4 to confirm how each variant is selected.
- Build a quick field map of synchronization primitives:
  - producer signal (`RELEASE_MEM`)
  - consumer wait (`WAIT_REG_MEM*`)
  - cache/TLB maintenance (`INVALIDATE_TLBS`, `PRIME_UTCL2`)
- For indirect execution, verify how `*_loc` byte fields map to argument buffer offsets in draw/dispatch command generation.
