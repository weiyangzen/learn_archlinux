# Research: sources/graphics/mesa/src/amd/packets/parse_cp_pm4_table_data_json.py

Source group: `group-020740-ca86d9bcd463`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/packets/parse_cp_pm4_table_data_json.py`

**Purpose**  
Generates AMD PM4 packet artifacts from JSON packet tables + `pm4_it_opcodes_*.h`:
- `packets_h` mode: emits packet/field/value macros (`PKT3_*`, `S_/G_/C_`, `V_*`) with conflict suffixing across gfx versions/engines.
- `print_h` / `print_c` mode: emits packet parser declaration/implementation used to print and validate IB packets.

**Important symbols / configuration**
- `no_printer_support`: packet names intentionally excluded from auto-printer path.
- `packet_field_register_map`: maps selected fields to register dump helpers (`ac_dump_reg`).
- `address_field_map`: identifies `*_HI` fields that should call `ac_ib_handle_address`, with optional packet filters/conditions/count expressions.
- `engines_dict` (`pfp`,`meg`,`mec`) and helpers `engine_to_int`, `int_to_engine`.
- Conflict resolution functions:
  - `get_conflict_suffix` core naming/comment disambiguation.
  - `get_packet_conflict_suffix`, `get_field_conflict_suffix`, `get_value_conflict_suffix`.
- Parsing regexes:
  - `re_opcode` for `IT_* = 0x..`
  - `re_gfx_number` for `gfxNN` extraction.
- Entry modes in `__main__`: `packets_h`, `print_c`, `print_h`; otherwise assert-fail.

**Dependencies**
- Python stdlib: `sys`, `json`, `re`.
- Input contract: JSON has top-level `pm4_packets`, per-engine packet dictionaries, `word` tables, optional `enum`.
- External generated/consumed C symbols: `ac_ib_get`, `ac_print_named_value`, `ac_print_string_value`, `ac_dump_reg`, `ac_ib_handle_address`, `UNREACHABLE`, `AMD_IP_COMPUTE`, `ARRAY_SIZE`.
- Output headers/sources include `ac_debug.h`, `amdgfxregs.h`, `util/macros.h`, generated packet headers.

**Integration role**
- Bridge between architectural packet specs (JSON + opcode headers) and Mesa runtime/debug decode code.
- Ensures cross-generation/engine disambiguation by suffixing macros/comments.
- Produces parser logic that enforces invariants via assertions while printing decoded packet fields.

**Risks**
- Heavy use of `assert` means malformed/new schema or unexpected packets can hard-fail generation/runtime debug builds.
- `get_value_conflict_suffix` explicitly lacks gfx/engine-aware disambiguation; value-name collisions can be under-resolved.
- Special-case logic (e.g., variable-length handling primarily for `WRITE_DATA`, preload for `DMA_DATA`) may break with new packet forms.
- Opcode collisions exist (`COND_INDIRECT_BUFFER` vs `INDIRECT_BUFFER` both `0x3F`); currently one path is skipped via `should_skip_packet`.
- `address_field_map`/`packet_field_register_map` are manual allowlists; stale entries risk wrong decoding/printing.

**Study notes**
- Track generator outputs for one gfx target (`packets_h` + `print_c`) to understand naming mangling (`%02X%d%s` pattern).
- Verify how `ENGINE_SEL` packets branch between `pfp`/`meg`/`mec`.
- Compare emitted macros/comments across gfx11 vs gfx12 to see conflict suffix behavior in practice.

---

## `sources/graphics/mesa/src/amd/packets/pm4_it_opcodes_gfx11.h`

**Purpose**  
Defines gfx11 PM4 Type-3 opcode enum (`IT_OpCodeType`) and packet type constants (`PM4_TYPE_0/2/3`) used by generator/parser tooling and packet handling code.

**Important symbols / configuration**
- Core mapping `IT_<NAME> = 0x..` (e.g., `IT_WRITE_DATA=0x37`, `IT_DMA_DATA=0x50`).
- Notable duplicate opcode mapping: `IT_INDIRECT_BUFFER` and `IT_COND_INDIRECT_BUFFER` both `0x3F`.
- Includes gfx11-specific entries like `IT_SET_CONTEXT_REG_PAIRS_PACKED=0xB9`, `IT_SET_SH_REG_PAIRS_PACKED=0xBB`, `IT_SET_Q_PREEMPTION_MODE=0xF0`.

**Dependencies**
- Parsed by `parse_cp_pm4_table_data_json.py` via regex on enum lines.
- Must stay consistent with corresponding `cp_pm4_table_data_gfx11.json` packet definitions.

**Integration role**
- Source of truth for opcode numeric IDs feeding generated `PKT3_*` defines and switch cases in generated packet printer C.

**Risks**
- Any mismatch with JSON packet names breaks generation completeness (script emits note comments).
- Colliding opcodes require explicit conflict handling in parser generation.
- Small formatting deviations could break regex-based extraction.

**Study notes**
- Use as baseline when diffing gfx11 vs gfx12 packet surface and opcode churn.
- Pay attention to entries present here but absent in gfx12 (or renamed/repacked variants).

---

## `sources/graphics/mesa/src/amd/packets/pm4_it_opcodes_gfx12.h`

**Purpose**  
Defines gfx12 PM4 opcode enum and packet type constants, analogous to gfx11 header, for newer GPU generation packet encoding.

**Important symbols / configuration**
- Retains many shared opcodes; introduces/adds gfx12-era commands such as:
  - `IT_DISPATCH_DIRECT_INTERLEAVED=0xA7`
  - `IT_DISPATCH_INDIRECT_INTERLEAVED=0xA8`
  - `IT_SET_UCONFIG_REG_PAIRS=0xBE`
  - `IT_LOAD_BUFFER_FILLED_SIZES=0xC0`
  - `IT_SET_BUFFER_FILLED_SIZE=0xC1`
  - `IT_SAVE_BUFFER_FILLED_SIZES=0xC2`
  - `IT_STREAMOUT_STATS_QUERY=0xC3`
  - `IT_UPDATE_DB_SUMMARIZER_TIMEOUTS=0xEF`
- Also has `IT_INDIRECT_BUFFER` and `IT_COND_INDIRECT_BUFFER` both `0x3F`.

**Dependencies**
- Parsed identically by the generator script’s opcode regex.
- Expected to align with gfx12 JSON packet table for field/enum generation and parser correctness.

**Integration role**
- Drives gfx12-specific generated packet macros and decode switch cases.
- Enables cross-generation conflict suffixing when combined with other gfx opcode/table inputs.

**Risks**
- Divergence from JSON or C parser assumptions can cause missing cases or wrong disambiguation.
- Shared numeric opcodes with different semantics across generations rely on conflict-suffix logic and careful packet table data quality.

**Study notes**
- Diff against gfx11 to identify removed commands (`IT_CLEAR_STATE`, `IT_ATOMIC_GDS`, etc.) and new workflow packets.
- Validate whether added gfx12 opcodes have matching parser support or land in `no_printer_support`/skip paths.

