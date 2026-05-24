# Research: sources/virtualization-containers/qemu/disas/riscv.c

Source group: `group-036158-70220d985309`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/disas/riscv.c`

- **Purpose:** Implements QEMU’s RISC-V disassembler core: opcode identification, operand extraction, compressed/decompressed handling, pseudo-instruction lifting, and final text formatting for `print_insn_riscv{32,64,128}`.
- **Key symbols/data:**
  - `rv_op` enum: massive opcode ID table covering base ISA, compressed, vector, crypto, Zc/Zcmp/Zcmop/Zicfiss, shadow-stack, and vendor/custom ops.
  - Register/constant tables: `rv_ireg_name_sym`, `rv_freg_name_sym`, `rv_vreg_name_sym`, `rv_fli_name_const`.
  - Pseudo machinery: `rvc_constraint` arrays (`rvcc_*`), pseudo maps `rvcp_*`, `check_constraints()`, `decode_inst_lift_pseudo()`.
  - Opcode metadata: `rvi_opcode_data[]` maps mnemonic -> codec/format/pseudo/decompress behavior.
  - Decoder pipeline: `decode_inst_opcode()` -> `decode_inst_operands()` -> `decode_inst_decompress()` -> `decode_inst_lift_pseudo()` -> `format_inst()`.
  - Entry path: `print_insn_riscv()` reads variable-length instruction packets, calls `disasm_inst()`, prints opcode bytes + formatted asm.
- **Configuration-sensitive behavior:**
  - Uses `RISCVCPUConfig` flags heavily (`ext_zcmp`, `ext_zcmt`, `ext_zcmop`, `ext_zicfiss`, `ext_zimop`, `ext_zfinx`, `ext_zicfilp`, vendor guards).
  - ISA width (`rv32/rv64/rv128`) changes decode choices for compressed ops, shift semantics, and decompression targets.
  - Vendor extension dispatch table in `disasm_inst()` conditionally tries T-Head, Ventana, and XLRBR decoders.
- **Dependencies:**
  - Internal headers: `disas/dis-asm.h`, `disas/riscv.h`, `target/riscv/cpu_cfg.h`, plus vendor decoder headers.
  - QEMU/GLib utilities: `GString`, `g_autoptr`, bit extract helpers (`extract32`, `deposit32`, `sextract32`), BFD read/print callbacks.
- **Integration role:**
  - Acts as the primary RISC-V textual decode layer used by QEMU disassembly interfaces/debug output.
  - Bridges raw instruction words to canonical/pseudo mnemonics with ABI register names and extension-aware syntax.
- **Risks/maintenance hotspots:**
  - Large table-driven + switch-driven logic risks silent decode drift when new ISA extensions are added.
  - Many overlapping encodings and config gates increase chance of precedence/order bugs.
  - Pseudo/decompress transformations can hide original encodings; correctness depends on tight constraint logic.
  - `csr_name()` is static mapping; stale entries may produce raw hex CSR output rather than names.
- **Study notes:**
  - Best mental model: decode is staged and data-driven; inspect `rv_opcode_data.format` + codec to understand printed operands.
  - For bugs, trace one instruction through `decode_inst_opcode`, `decode_inst_operands`, then pseudo/decompress passes.
  - Vendor decoding is “first non-illegal wins”; ordering in `decoders[]` is behavior-critical.

## `sources/virtualization-containers/qemu/disas/riscv.h`

- **Purpose:** Defines shared RISC-V disassembler types, enums, decode structures, and format string grammar consumed by `riscv.c` and extension decoders.
- **Key symbols/config:**
  - Core types: `rv_inst`, `rv_opcode`, `rv_isa`.
  - Decode enums: `rv_rm`, `rv_fence`, `rv_ireg`, `rvc_constraint`, and large `rv_codec` taxonomy.
  - Metadata structs:
    - `rv_comp_data` for pseudo mapping with constraints.
    - `rv_opcode_data` for instruction descriptors (name/codec/format/pseudo/decompress fields).
    - `rv_decode` runtime decode state (operands, immediates, flags, cfg pointer).
  - Format macros `rv_fmt_*`: mini-DSL tokens interpreted by `format_inst()` (`O`, `0..7`, `i`, `o`, `c`, `v`, `m`, etc.).
  - Flags/constants: `rv_op_illegal`, `rvcd_imm_nz`.
- **Dependencies:**
  - Includes `target/riscv/cpu_cfg.h` for `RISCVCPUConfig`.
  - Assumes standard integer types are already available via including translation units.
- **Integration role:**
  - Contract layer between opcode tables/decoders and formatter; changes here ripple across all RISC-V disassembly logic.
  - Encodes the canonical operand-format language used to print assembly consistently.
- **Risks/maintenance hotspots:**
  - `rv_codec` and `rv_fmt_*` must stay synchronized with decode and formatting switch statements; mismatch causes wrong output.
  - `rv_decode` field semantics are broad; stale/uninitialized fields are possible when adding new codecs.
  - Macro-driven format grammar is compact but non-obvious, making regressions easy without focused tests.
- **Study notes:**
  - Read this header first to understand codec categories and format tokens before diving into decode switches.
  - Treat `rv_opcode_data` + `rv_codec` + `rv_fmt_*` as the disassembler’s schema; most behavior is schema interpretation.

