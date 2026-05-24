# Research: sources/virtualization-containers/qemu/target/hexagon/reg_fields_def.h.inc

Source group: `group-036699-6155a3b3ceb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/hexagon/genptr.c`
- **Purpose:** Main TCG IR emitter for Hexagon instruction semantics; implements register/predicate/control access, memory/logged-store behavior, branch/call/loop flow, saturating arithmetic, HVX vector/qreg plumbing, and opcode-to-generator dispatch.
- **Important symbols/config:** `get_result_gpr/get_result_pred` (commit-aware destinations), `reg_immut_masks`, `gen_read/write_ctrl_reg(_pair)`, LL/SC (`gen_load_locked*`, `gen_store_conditional*`), packeted branches (`gen_write_new_pc_*`), loop helpers (`gen_endloop*`), vector store/load helpers, `opcode_genptr[]`, inclusion of `tcg_funcs_generated.c.inc`.
- **Dependencies:** `DisasContext`, global TCG vars (`hex_gpr`, `hex_pred`, store/llsc buffers), `reg_field_info`, `macros.h` (`CHECK_NOSHUF`, field macros), helper calls (`gen_helper_*`), generated opcode lists.
- **Integration role:** Called by translation path to materialize per-instruction semantics into TCG; central bridge between decoded `Insn` metadata and execution-time helpers/state commit model.
- **Risks:** High semantic density; easy regressions around packet commit ordering, predicated writes, multi-COF behavior, loop-end corner cases, and LL/SC correctness. Saturation helpers use bit-shift arithmetic that is sensitive to width assumptions.
- **Study notes:** Read alongside `translate.c`, `gen_tcg.h`, and generated `tcg_funcs_generated.c.inc`; track “old/new” register semantics and packet fields (`need_commit`, `part1`, `pkt_has_multi_cof`) first.

## `sources/virtualization-containers/qemu/target/hexagon/genptr.h`
- **Purpose:** Public interface for `genptr.c` helpers used by generated and handwritten translation code.
- **Important symbols/config:** Store logging APIs (`gen_store*`), register/predicate accessors, USR field setters, saturation helpers, byte/half extraction/deposit helpers, `opcode_genptr[]`, `reg_immut_masks`.
- **Dependencies:** `insn.h`, `tcg/tcg.h`, `translate.h`.
- **Integration role:** Shared contract for generated TCG emitters and macro layer (`macros.h`) to call into common primitives.
- **Risks:** Signature drift with `genptr.c` can silently break generated code build.
- **Study notes:** Treat as the stable API surface for translation-time helper composition.

## `sources/virtualization-containers/qemu/target/hexagon/helper.h`
- **Purpose:** Declares TCG helper entrypoints used by translated code.
- **Important symbols/config:** `DEF_HELPER*` list including exceptions, store commit/probe, gather/scatter, FP ops, histogram ops, and generated helper prototypes include.
- **Dependencies:** `internal.h`, `helper_protos_generated.h.inc`, QEMU helper macro system.
- **Integration role:** Connects TCG-generated calls to C helper implementations (`op_helper.c` + generated helper funcs).
- **Risks:** Prototype mismatch between declaration and implementation is critical.
- **Study notes:** Cross-check against `op_helper.c` and `helper_funcs_generated.c.inc`.

## `sources/virtualization-containers/qemu/target/hexagon/hex_arch_types.h`
- **Purpose:** Defines architecture-library-compatible scalar/vector typedefs.
- **Important symbols/config:** `size1u_t..size16s_t`, `mmvector_t`, `mmvector_pair_t`, `mmqret_t`.
- **Dependencies:** `mmvec/mmvec.h`, `qemu/int128.h`.
- **Integration role:** Shared type vocabulary for imported Hexagon semantic/helper code.
- **Risks:** Width/sign mismatches would corrupt semantics broadly.
- **Study notes:** Small file, but foundational for generated/imported code compatibility.

## `sources/virtualization-containers/qemu/target/hexagon/hex_common.py`
- **Purpose:** Core Python metadata engine used by multiple generators (helpers, TCG funcs, decode/attrib artifacts).
- **Important symbols/config:** Global semantic/attrib maps, regex parsers (`regre`, `immre`), macro attribute expansion, attribute inference (`calculate_attribs`), register model class hierarchy, helper-arg construction, parser bootstrap (`parse_common_args`).
- **Dependencies:** Semantics/override input files, generated/imported defs, Python `eval` on semantics lines.
- **Integration role:** Canonical logic layer that determines register/immediate interpretation, implicit operands, predication, and helper signature generation across build-time scripts.
- **Risks:** Heavy global mutable state and `eval`-based ingestion; subtle logic bugs affect many generated outputs at once.
- **Study notes:** Understand `get_register`, `helper_args`, and register classes first; most generator scripts depend on these abstractions.

## `sources/virtualization-containers/qemu/target/hexagon/hex_regs.h`
- **Purpose:** Enumerates Hexagon scalar/control register numbers and aliases.
- **Important symbols/config:** `HEX_REG_*` indices, aliases (`SP/FP/LR`), QEMU-private counters (`HEX_REG_QEMU_*`).
- **Dependencies:** Used widely by translator/helpers/macros.
- **Integration role:** Single source of register index truth for CPU state arrays.
- **Risks:** Index changes are high-impact ABI-like breaks within target backend.
- **Study notes:** Keep handy when reading control-register paths and special handling logic.

## `sources/virtualization-containers/qemu/target/hexagon/iclass.c`
- **Purpose:** Resolves allowable instruction execution slots from iclass plus exception rules.
- **Important symbols/config:** `iclass_info[]` table from `imported/iclass.def`; `find_iclass_slots()` precedence chain for per-opcode/per-attribute overrides.
- **Dependencies:** `attribs.h` macros (`GET_ATTRIB`), opcode enums.
- **Integration role:** Packetization/decoder scheduling constraint logic.
- **Risks:** Rule ordering matters; incorrect precedence yields illegal packet acceptance/rejection.
- **Study notes:** Audit exception branches before touching base iclass table behavior.

## `sources/virtualization-containers/qemu/target/hexagon/iclass.h`
- **Purpose:** Declares iclass enum, slot mask enum, and slot lookup API.
- **Important symbols/config:** `SlotMask` bitmasks (`SLOTS_0/1/2/3/01/23/0123`), `ICLASS_FROM_TYPE`.
- **Dependencies:** `attribs.h`, `imported/iclass.def`.
- **Integration role:** Shared type definitions for decode/packet logic.
- **Risks:** Enum generation depends on imported def consistency.
- **Study notes:** Read with `iclass.c` and packet decode path.

## `sources/virtualization-containers/qemu/target/hexagon/insn.h`
- **Purpose:** Defines decoded instruction and packet structures consumed by translation/disassembly.
- **Important symbols/config:** `Instruction` fields (`generate`, `opcode`, `regno[]`, `immed[]`, `slot`, `part1`, flags), `Packet` fields for COF/store/HVX/write-conflict metadata.
- **Dependencies:** `cpu.h`; used across decoder, translator, disassembler.
- **Integration role:** Core decoded IR representation before TCG emission.
- **Risks:** Bitfield/flag semantics are subtle (e.g., `part1` split compare/jump); misuse breaks control-flow semantics.
- **Study notes:** Map packet flags to branches in `genptr.c` and `macros.h`.

## `sources/virtualization-containers/qemu/target/hexagon/internal.h`
- **Purpose:** Internal target-local declarations for gdb register access and debug utilities.
- **Important symbols/config:** `hexagon_gdb_*`, `hexagon_hvx_gdb_*`, debug dump helpers, `hexagon_regnames[]`.
- **Dependencies:** `target/hexagon/cpu.h`.
- **Integration role:** Bridges backend internals to debugging and gdbstub support.
- **Risks:** Register numbering/name mismatches impact tooling correctness.
- **Study notes:** Pair with `gdbstub.c` and print/disasm code.

## `sources/virtualization-containers/qemu/target/hexagon/macros.h`
- **Purpose:** Central macro DSL implementing Hexagon semantic primitives for both translated (`QEMU_GENERATE`) and helper-runtime modes.
- **Important symbols/config:** Dual-mode load/store macros, USR field access macros, saturate/shift/bitfield ops, branch primitives, no-shuffle handling (`CHECK_NOSHUF*`), lock/store macros, type-dispatch macro wrappers.
- **Dependencies:** `cpu.h`, `hex_regs.h`, `reg_fields.h`, TCG APIs, helper functions.
- **Integration role:** Semantic compatibility layer used by generated C/TCG code; encodes architecture behavior in reusable macros.
- **Risks:** Macro side effects/order-of-evaluation, mode-dependent behavior divergence, and silent type pitfalls.
- **Study notes:** Always identify whether path is `QEMU_GENERATE` or runtime helper when tracing behavior.

## `sources/virtualization-containers/qemu/target/hexagon/meson.build`
- **Purpose:** Full build/generation pipeline for Hexagon target artifacts.
- **Important symbols/config:** Multi-step generation: semantics -> attrib/opcode/print tables -> decode trees -> trans funcs -> helper/tcg/analyze funcs; optional idef-parser flow with flex/bison.
- **Dependencies:** Python generators, C helper binaries (`gen_semantics`, `gen_dectree_import`), QEMU `decodetree.py`, imported defs.
- **Integration role:** Defines reproducible generation of most backend tables and emitted code.
- **Risks:** Dependency ordering is complex; stale/generated mismatch can produce hard-to-debug semantic drift.
- **Study notes:** Follow step numbers in file; they mirror data flow accurately.

## `sources/virtualization-containers/qemu/target/hexagon/op_helper.c`
- **Purpose:** Runtime C helper implementations for exceptions, store commit/probing, FP ops, special arithmetic, histogram/HVX ops, and inclusion of generated helper bodies.
- **Important symbols/config:** `HELPER(raise_exception)`, `commit_store`, `commit_hvx_stores`, `probe_*`, many FP conversion/compare/fma helpers, `helper_funcs_generated.c.inc`.
- **Dependencies:** QEMU CPU load/store/probe APIs, softfloat, arch-specific helper routines, macros/type aliases, `CPUHexagonState`.
- **Integration role:** Execution-time backend for TCG helper calls declared in `helper.h`.
- **Risks:** Exception/FP flag semantics and memory side-effect ordering are correctness-critical; helper behavior must match ISA corner cases.
- **Study notes:** Store commit/probe logic is key for packet semantics; FP helpers systematically wrap `arch_fpop_start/end`.

## `sources/virtualization-containers/qemu/target/hexagon/op_helper.h`
- **Purpose:** Declares non-generated helper utility functions used externally.
- **Important symbols/config:** `log_store32`, `log_store64`.
- **Dependencies:** `CPUHexagonState`, target types.
- **Integration role:** Small header exposing scalar store logging API to other translation/runtime components.
- **Risks:** Minimal; mostly declaration hygiene.
- **Study notes:** Read with `op_helper.c` store logging/commit code.

## `sources/virtualization-containers/qemu/target/hexagon/opcodes.c`
- **Purpose:** Defines opcode name/encoding/attribute runtime tables and initialization.
- **Important symbols/config:** `opcode_names[]`, `opcode_encodings[]`, bitmap `opcode_attribs`, `opcode_init()` from generated attrib include.
- **Dependencies:** Generated `opcodes_def_generated.h.inc`, `op_attribs_generated.h.inc`, imported `encode.def`.
- **Integration role:** Canonical opcode metadata consumed by decode/translate/disasm logic.
- **Risks:** Generated data consistency is essential; bad attrib bitmaps distort behavior globally.
- **Study notes:** Attribute assignment is centralized via varargs `init_attribs`.

## `sources/virtualization-containers/qemu/target/hexagon/opcodes.h`
- **Purpose:** Public opcode/encoding-class type definitions and metadata declarations.
- **Important symbols/config:** `Opcode` enum, `EncClass` enum, `OpcodeEncoding`, `opcode_init()`.
- **Dependencies:** Generated opcode list include.
- **Integration role:** Shared API across decoder, translator, printer, and metadata consumers.
- **Risks:** Enum order must match generated tables.
- **Study notes:** EncClass values align with decode-tree generation classes.

## `sources/virtualization-containers/qemu/target/hexagon/printinsn.c`
- **Purpose:** Packet disassembly string formatting for decoded Hexagon instructions.
- **Important symbols/config:** `snprintinsn()` switch via generated print table, `snprint_a_pkt_disas()` packet formatting, endloop suffix handling, subinsn paired-print behavior.
- **Dependencies:** `printinsn_generated.h.inc`, opcode attribute checks, register name table.
- **Integration role:** Debug/disassembly presentation layer for decoded instructions.
- **Risks:** Display correctness depends on generated format arguments and opcode support filtering.
- **Study notes:** Packet formatting logic mirrors Hexagon packet syntax (`{ ... } :endloopX`).

## `sources/virtualization-containers/qemu/target/hexagon/printinsn.h`
- **Purpose:** Declares packet disassembly formatter API.
- **Important symbols/config:** `snprint_a_pkt_disas(...)`.
- **Dependencies:** `cpu-qom.h`, `insn.h`.
- **Integration role:** Public interface for disassembly output calls.
- **Risks:** Minimal.
- **Study notes:** Pair with `printinsn.c` for behavior details.

## `sources/virtualization-containers/qemu/target/hexagon/reg_fields.c`
- **Purpose:** Defines runtime table of register field offsets/widths.
- **Important symbols/config:** `reg_field_info[]` populated via `reg_fields_def.h.inc`.
- **Dependencies:** generated-ish include and `reg_fields.h`.
- **Integration role:** Backing data for USR and other bitfield extraction/insertion macros/helpers.
- **Risks:** Wrong offsets/widths break status/exception/control semantics.
- **Study notes:** Referenced heavily by `macros.h` and `genptr.c`.

## `sources/virtualization-containers/qemu/target/hexagon/reg_fields.h`
- **Purpose:** Declares register field descriptor type, field enum, and table extern.
- **Important symbols/config:** `RegField {offset,width}`, enum from `reg_fields_def.h.inc`.
- **Dependencies:** include-generated definitions.
- **Integration role:** Type-safe field indexing contract across translator/helper code.
- **Risks:** Enum/table mismatch if include changes incorrectly.
- **Study notes:** USR bits are named here via included defs.

## `sources/virtualization-containers/qemu/target/hexagon/reg_fields_def.h.inc`
- **Purpose:** Declarative source of register field definitions (currently USR fields).
- **Important symbols/config:** `DEF_REG_FIELD(USR_OVF,...)`, FP flags/modes, `USR_LPCFG`.
- **Dependencies:** Consumed by both enum and table generation via macro redefinition.
- **Integration role:** Single-source field metadata used compile-time in multiple translation units.
- **Risks:** Field width/offset edits are architecture-visible changes.
- **Study notes:** Keep synchronized with ISA spec revisions.

## `sources/virtualization-containers/qemu/target/hexagon/tag_rev_info.c.inc`
- **Purpose:** Opcode-to-architecture-version availability table.
- **Important symbols/config:** `struct tag_rev_info {introduced, removed}`, large `tag_rev_info[XX_LAST_OPCODE]` designated initializer mapping tags to Hexagon versions.
- **Dependencies:** Opcode enum symbols, `HexagonVersion` constants.
- **Integration role:** Feature gating/ISA-version filtering for instruction support.
- **Risks:** Incomplete or wrong entries cause false-valid/false-invalid instruction handling by CPU model version.
- **Study notes:** Table is data-heavy; edits should be spec-driven and ideally tool-generated/validated.

