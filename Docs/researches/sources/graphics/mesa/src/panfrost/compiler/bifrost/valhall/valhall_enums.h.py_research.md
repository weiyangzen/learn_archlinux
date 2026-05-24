# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/valhall_enums.h.py

Source group: `group-021725-e98b91c818c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_perf.c`

- **Purpose**: Per-instruction performance/statistics accounting for Valhall IR (`bi_instr`) into `va_stats`.
- **Important symbols/config**:
  - `va_count_instr_stats(...)`: main accumulator.
  - `bi_count_write_registers`, `bi_count_read_registers`, `bi_writemask`: register footprint estimation.
  - `valhall_opcodes[I->op].unit`: dispatches stat bucket (`VA_UNIT_FMA/CVT/SFU/V/LS/T/VT/NONE`).
  - FAU uniform tracking via `BIR_FAU_UNIFORM` and `stats->nr_fau_uniforms`.
- **Dependencies**: `bi_builder.h`, `va_compiler.h`, `valhall.h`; opcode metadata table generated elsewhere.
- **Integration role**: Feeds backend heuristics/reporting for instruction mix, register pressure mask, FAU uniform usage.
- **Risks**:
  - Assumes register mask fits `uint64_t`; large register indices/counts could make shifts fragile if invariants change.
  - `words = bi_count_write_registers(I, 0)` scales ALU cost from dest0 semantics; unusual ops may be imperfectly modeled.
  - VT path hardcodes varying load cost (`2 * 2`), intentionally approximate.
- **Study notes**: Pair with `struct va_stats` definition and scheduling/cost consumers to understand how these counters affect codegen decisions.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_validate.c`

- **Purpose**: Validates and optionally repairs FAU access legality per Valhall encoding constraints.
- **Important symbols/config**:
  - `struct fau_state { uniform_slot; buffer[2]; }`: tracks 64-bit uniform slot + distinct FAU/immediate words.
  - `can_use_two_fau_indices`, `can_run_on_message_unit`: opcode-class gating.
  - `valid_src(...)`: core rule engine (FAU page match, immediate/special/uniform constraints).
  - `va_validate_fau`, `va_repair_fau`, `va_validate`: validate one instruction, auto-repair by inserting `mov`, and whole-shader fatal validator.
- **Dependencies**: `bi_opcode_props`, `va_select_fau_page`, `va_fau_page`, `bi_replace_src`, `bi_mov_i32`, shader/instruction printers.
- **Integration role**: Safety net before final encoding; `va_repair_fau` preserves correctness when legal encoding limits are exceeded.
- **Risks**:
  - Validator exits process on errors in `va_validate`, so callers must control when this is enabled.
  - Repair inserts extra moves; can affect performance/register pressure.
  - Special-page and `WARP_ID` restrictions are opcode-path sensitive; future opcode additions must update these helpers.
- **Study notes**: Cross-read with FAU encoding/selection code to verify page-selection assumptions and repair frequency in real shaders.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/valhall.c.py`

- **Purpose**: Code generator emitting C tables (`valhall_opcodes`, `valhall_immediates`) from ISA XML.
- **Important symbols/config**:
  - `SKIP`: explicit blacklist of opcodes not emitted (unsupported/special/deprecated/TODO).
  - Mako template emits `struct va_opcode_info` entries keyed by `BI_OPCODE_*`.
  - `exact_op(op)`: combines opcode subfields into fixed-bit pattern.
  - Special remap: `BRANCHZ` -> `BRANCHZ.i16`.
- **Dependencies**: `valhall_parse_isa` from `valhall.py`, `mako`.
- **Integration role**: Primary metadata source consumed by encoder/validator/perf code (`valhall_opcodes[...]` lookups).
- **Risks**:
  - Skiplist drift can silently omit instructions as ISA evolves.
  - Contains duplicated `"IMULD.u64"` entry (harmless but hints maintenance debt).
  - Template/runtime failures are printed but not strongly structured for build tooling.
- **Study notes**: Verify generated output diffs when ISA XML changes; this file is schema-to-runtime contract glue.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/valhall.h`

- **Purpose**: Public Valhall compiler metadata/types/utilities shared across backend components.
- **Important symbols/config**:
  - Core enums: `va_size`, `va_unit`, `va_shader_output`.
  - Metadata structs: `va_src_info`, `va_opcode_info`.
  - Globals: `valhall_immediates[32]`, `valhall_opcodes[BI_NUM_OPCODES]`.
  - Helpers: `va_swap_12`, `va_src_info`, const-table validators/folders, output-location classifier.
- **Dependencies**: `bi_opcodes.h`, `valhall_enums.h`, `shader_enums.h`, utility macros.
- **Integration role**: ABI-like header for generated tables and encoding interpretation across compile passes.
- **Risks**:
  - Bitfield packing/width assumptions are compiler/ABI sensitive.
  - `va_is_valid_const_table(unsigned table)` includes `table >= 0` (redundant for unsigned), minor clarity issue.
  - `va_swap_12` requires manual opcode list maintenance.
- **Study notes**: Keep in sync with generator outputs (`valhall.c.py`, `valhall_enums.h.py`) and ISA XML semantics.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/valhall.py`

- **Purpose**: ISA XML parser/model builder used by codegen scripts for Valhall metadata.
- **Important symbols/config**:
  - Data model classes: `Instruction`, `Source`, `Dest`, `Staging`, `Modifier`, `Enum`, `Immediate`, `Opcode`.
  - Builders: `build_instr`, `build_group`, `build_opcode`, `build_modifier`, `build_source`.
  - `MODIFIERS`: hardcoded mapping from XML tags to bitfield layouts.
  - `valhall_parse_isa(xmlfile)`: top-level parse and validation entry.
- **Dependencies**: `xml.etree.ElementTree`; consumed by generator scripts.
- **Integration role**: Single parser-of-record translating XML ISA into Python objects used to emit C headers/tables.
- **Risks**:
  - Uses global mutable state (`instructions`, `MODIFIERS`, `enums`, `immediates`); repeated parse calls in one process can accumulate state unless carefully controlled.
  - Several XML boolean-like attributes are read via `el.get(..., False)` without `xmlbool`; relies on attribute presence conventions.
  - Hardcoded modifier map can diverge from ISA schema updates.
- **Study notes**: Best entry point for understanding encoding bit positions and operand semantics before touching generators.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/valhall_enums.h.py`

- **Purpose**: Generates `valhall_enums.h` C enum definitions from parsed ISA enum data.
- **Important symbols/config**:
  - Iterates sorted parsed enums; emits `enum va_<name>`.
  - Skips `reserved` values.
  - Uses `safe_name(...)` normalization for C-safe identifiers.
- **Dependencies**: `valhall_parse_isa` from `valhall.py`.
- **Integration role**: Produces enum constants referenced by generated opcode metadata and backend code.
- **Risks**:
  - Name normalization collisions are not explicitly guarded here.
  - Enum value ordering is positional; XML reorder can change numeric ABI expectations.
- **Study notes**: Treat generated header as derived artifact; review alongside XML diffs to catch semantic renumbering.

