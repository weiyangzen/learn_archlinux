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
