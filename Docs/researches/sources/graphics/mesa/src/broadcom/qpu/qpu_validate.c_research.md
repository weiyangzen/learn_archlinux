# Research: sources/graphics/mesa/src/broadcom/qpu/qpu_validate.c

Source group: `group-020823-38e07a28e557`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/broadcom/qpu/meson.build`
- **Purpose**: Defines the Broadcom QPU static library build (`libbroadcom_qpu`) and a disassembler test target.
- **Important symbols/config**:
  - `libbroadcom_qpu_files`: `qpu_disasm.c`, `qpu_instr.c`, `qpu_pack.c`.
  - `static_library('broadcom_qpu', [.., v3d_xml_pack])`.
  - `gnu_symbol_visibility: 'hidden'`, `build_by_default: false`.
  - Test executable `qpu_disasm` under suite `broadcom`.
- **Dependencies**: `dep_libdrm`, `dep_valgrind`, generated/auxiliary `v3d_xml_pack`, and `idep_mesautil` for test.
- **Integration role**: Produces a non-default static lib appended to `v3d_libs`; used by driver/tooling and test coverage for disassembly.
- **Risks**: `build_by_default: false` can hide regressions unless explicitly enabled in CI/test jobs.
- **Study notes**: Good entry point for understanding which source files are considered the core QPU encode/decode/disasm unit.

---

### `sources/graphics/mesa/src/broadcom/qpu/qpu_disasm.c`
- **Purpose**: Converts unpacked QPU instructions (or raw 64-bit words via unpack) into readable assembly strings.
- **Important symbols/config**:
  - Public APIs: `v3d_qpu_decode()`, `v3d_qpu_disasm()`.
  - Formatting state: `struct disasm_state`, `append()`, `pad_to()`.
  - Version split for operand decoding: `v3d42_qpu_disasm_raddr()` vs `v3d71_qpu_disasm_raddr()`.
  - ALU/branch printers: `v3d_qpu_disasm_add()`, `..._mul()`, `..._sig()`, `..._branch()`.
- **Dependencies**: `qpu_instr.h` helpers (`*_op_name`, `*_num_src`, small-imm unpack, flag names), `v3d_device_info`, `ralloc`.
- **Integration role**: Human-facing debug/inspection layer over `v3d_qpu_instr_unpack`; likely used by tests and developer diagnostics.
- **Risks**:
  - Heavy `assert()` usage for invariants; malformed inputs may abort in debug builds.
  - Formatting alignment is hand-managed (`pad_to`) and could drift as syntax evolves.
- **Study notes**: Read alongside `qpu_pack.c` to map binary fields to final textual mnemonics.

---

### `sources/graphics/mesa/src/broadcom/qpu/qpu_disasm.h`
- **Purpose**: Public interface for QPU disassembly.
- **Important symbols/config**:
  - `v3d_qpu_decode(devinfo, instr)` for already-unpacked instructions.
  - `v3d_qpu_disasm(devinfo, uint64_t inst)` for raw encoded words.
- **Dependencies**: Requires `v3d_device_info`; forward-declares `struct v3d_qpu_instr`.
- **Integration role**: Boundary between instruction model/packing internals and callers needing string disassembly.
- **Risks**: Returned strings are heap-owned (via ralloc in implementation); misuse can leak.
- **Study notes**: Contract is minimal; memory ownership behavior is documented in `qpu_disasm.c` comments.

---

### `sources/graphics/mesa/src/broadcom/qpu/qpu_instr.c`
- **Purpose**: Semantic helper layer for unpacked instructions: names, operand metadata, hazard/resource usage queries, and classification predicates.
- **Important symbols/config**:
  - Name mappers: `v3d_qpu_*_name()` for ops/flags/pack/unpack/waddr.
  - Arity/destination metadata via `add_op_args[]`, `mul_op_args[]` and `*_has_dst`, `*_num_src`.
  - Hardware-usage predicates: TMU/TLB/VPM/SFU/accumulator/flags readers-writers.
  - Version-aware behavior through `devinfo->ver` and `has_accumulators`.
- **Dependencies**: `qpu_instr.h`, `v3d_device_info`, macros (`UNREACHABLE`, `ARRAY_SIZE`).
- **Integration role**: Shared logic used by packing/disassembly/scheduling/validation-like code to reason about side effects and legality.
- **Risks**:
  - Correctness depends on exhaustive enum table coverage; missing entries can become silent `NULL`/assert paths.
  - Version-conditional aliasing (`UNIFA` vs `TMU`, `R5` vs `QUAD/REP`) is easy to regress.
- **Study notes**: Treat this as the instruction semantics reference; especially useful for dependency/hazard analysis.

---

### `sources/graphics/mesa/src/broadcom/qpu/qpu_instr.h`
- **Purpose**: Core data model and API declarations for unpacked QPU instructions and related enums.
- **Important symbols/config**:
  - Data structures: `v3d_qpu_sig`, `v3d_qpu_flags`, `v3d_qpu_input`, `v3d_qpu_alu_instr`, `v3d_qpu_branch_instr`, `v3d_qpu_instr`.
  - Large enum sets for add/mul ops, conditions, pack/unpack modes, muxes, branch modes, magic write addresses.
  - Function declarations for pack/unpack and semantic predicates.
- **Dependencies**: `util/macros.h`, stdint/stdbool, `v3d_device_info` forward declaration.
- **Integration role**: Central contract shared by encoder/decoder/disassembler and any optimizer/scheduler logic.
- **Risks**:
  - ABI/layout sensitivity: bitfield signal struct and enum growth require synchronized updates across pack/unpack tables.
  - Mixed-version encoding in one model increases complexity and edge-case surface.
- **Study notes**: Start here to understand what each packed bitstream field ultimately maps to in C structures.

---

### `sources/graphics/mesa/src/broadcom/qpu/qpu_pack.c`
- **Purpose**: Bidirectional conversion between packed 64-bit QPU instructions and `v3d_qpu_instr` structures, including signals/flags/immediates/op decoding.
- **Important symbols/config**:
  - Bitfield macros and field definitions (`QPU_SET_FIELD`, `V3D_QPU_*_SHIFT/MASK`).
  - Signal maps: `v3d42_sig_map[]`, `v3d71_sig_map[]`.
  - Opcode descriptor tables per generation/pipeline: `v3d42_add_ops`, `v3d42_mul_ops`, `v3d71_add_ops`, `v3d71_mul_ops`.
  - Entry points: `v3d_qpu_sig_pack/unpack`, `v3d_qpu_flags_pack/unpack`, `v3d_qpu_small_imm_pack/unpack`, `v3d_qpu_instr_pack/unpack`.
- **Dependencies**: `qpu_instr.h` semantics/helpers, `v3d_device_info`, bit/macro utilities.
- **Integration role**: Canonical serializer/deserializer used by assembler/disassembler and any codegen path emitting binary QPU instructions.
- **Risks**:
  - High complexity and table-driven ambiguity resolution (operand-order disambiguation) make regressions subtle.
  - Contains explicit `UNREACHABLE("pending v3d71 update")` paths (e.g., some VFMUL/VFMIN handling), signaling incomplete/guarded areas.
  - Version branching is pervasive; mistakes can encode legal instructions differently across gens.
- **Study notes**: Validate changes with round-trip tests (`pack -> unpack -> compare`) across both `<71` and `>=71` devices.

---

### `sources/graphics/mesa/src/broadcom/qpu/qpu_validate.c`
- **Purpose**: No implementation content in provided file (empty).
- **Important symbols/config**: None present.
- **Dependencies**: None visible.
- **Integration role**: Likely placeholder for validation logic, but currently non-functional.
- **Risks**: If build system expects validation features here, they are absent; potential gap between intended and actual safety checks.
- **Study notes**: Confirm whether validation moved elsewhere or file is intentionally stubbed in this snapshot.

