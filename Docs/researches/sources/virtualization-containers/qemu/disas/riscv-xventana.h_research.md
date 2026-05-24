# Research: sources/virtualization-containers/qemu/disas/riscv-xventana.h

Source group: `group-036157-c6efd07b36f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/disas/microblaze.c`
- **Purpose:** Full MicroBlaze disassembler backend: opcode catalog + instruction decode/formatting for GNU `disassemble_info`.
- **Important symbols/config:**
  - Large `opcodes[]` table (`MAX_OPCODES 280`) drives mnemonic matching and operand formatting.
  - `enum microblaze_instr` / `enum microblaze_instr_type` classify ops.
  - Bitfield masks (`RD_MASK`, `RA_MASK`, `RB_MASK`, `IMM_MASK`, opcode mask variants) define decode layout.
  - `print_insn_microblaze()` is the main entrypoint; `read_insn_microblaze()` reads 4-byte words and finds matching opcode.
  - `get_special_name()` maps special register IDs; PVR regs are handled specially.
- **Dependencies:** `qemu/osdep.h`, `disas/dis-asm.h`, and `disassemble_info` callbacks (`read_memory_func`, `fprintf_func`, symbol/address hooks).
- **Integration role:** Architecture-specific disassembler implementation plugged into QEMU/binutils-style disassembly pipeline.
- **Risks:**
  - Linear opcode lookup on every instruction (older/simple, not fastest).
  - Uses static state (`prev_insn_addr`, `prev_insn_vma`) for `imm` prefix pairing; could be fragile under re-entrant/multi-stream usage.
  - Very large hand-maintained table; copy/paste drift risk (some entries appear alias-like by design).
- **Study notes:** Focus on how `inst_type` drives printing, and how `imm` prefix combines high 16 bits for symbolized address comments.

### `sources/virtualization-containers/qemu/disas/objdump.c`
- **Purpose:** Emits raw bytes in a script-friendly text format (`OBJD-H`/`OBJD-T` prefixes), not mnemonic disassembly.
- **Important symbols/config:** `print_insn_objdump()`, wrappers `print_insn_od_host()` and `print_insn_od_target()`.
- **Dependencies:** `qemu/osdep.h`, `disas-internal.h`, `disassemble_info` memory read/print callbacks, GLib alloc helpers (`g_malloc`, `g_autofree`).
- **Integration role:** Diagnostic/export path for `scripts/disas-objdump.pl` processing.
- **Risks:** Output is hex-only; if memory read fails, it prints a message but still returns `n` (caller may treat as consumed bytes).
- **Study notes:** Useful for tooling/debug trace correlation where stable byte dumps matter more than decode semantics.

### `sources/virtualization-containers/qemu/disas/riscv-xlrbr.c`
- **Purpose:** Decoder + opcode metadata for unratified RISC-V `xlrbr` CRC32/CRC32C extension variant.
- **Important symbols/config:**
  - `rv_xlrbr_opcode_data[]` maps op IDs to mnemonic/codec/format.
  - `decode_xlrbr()` matches fixed bit patterns in opcode/funct3/immediate fields.
- **Dependencies:** `disas/riscv.h`, `disas/riscv-xlrbr.h` (`rv_decode`, `rv_opcode_data`, formatting enums).
- **Integration role:** Extension decoder module used by generic RISC-V disassembler framework.
- **Risks:** `isa` argument is unused; decode is strict to specific v0.93 encodings (future spec drift risk).
- **Study notes:** Pattern is “table for presentation + manual switch decoder for recognition.”

### `sources/virtualization-containers/qemu/disas/riscv-xlrbr.h`
- **Purpose:** Public interface for `xlrbr` disassembler module.
- **Important symbols/config:** `extern rv_xlrbr_opcode_data[]`, `decode_xlrbr(rv_decode *, rv_isa)`.
- **Dependencies:** `disas/riscv.h`.
- **Integration role:** Lets central RISC-V disassembler register/call this extension decoder.
- **Risks:** Minimal; API stability tied to shared `riscv.h` types.
- **Study notes:** Thin declaration header; behavior is entirely in `.c`.

### `sources/virtualization-containers/qemu/disas/riscv-xthead.c`
- **Purpose:** Decoder + opcode metadata for multiple T-Head custom RISC-V extensions (`XTheadBa/Bb/Bs/Cmo/...`).
- **Important symbols/config:**
  - Large enum `rv_xthead_op` and parallel `xthead_opcode_data[]`.
  - Separate decode functions per subextension (`decode_xtheadba`, `decode_xtheadbb`, etc.).
  - Decoders are nested bitfield switches over custom-0 encoding space.
- **Dependencies:** `qemu/osdep.h`, `disas/riscv.h`, `disas/riscv-xthead.h`.
- **Integration role:** Pluggable extension decoders feeding op IDs to shared RISC-V formatting logic.
- **Risks:**
  - High maintenance burden from many hardcoded constants.
  - `isa` currently unused across decoders.
  - Potential enum/table ordering drift hazards; e.g., MAC op enum order vs mnemonic table order should be verified carefully.
- **Study notes:** Best reviewed by subextension; confirm every decode case maps to the intended opcode index and print format.

### `sources/virtualization-containers/qemu/disas/riscv-xthead.h`
- **Purpose:** Interface declarations for all `xthead*` decoders plus opcode data table.
- **Important symbols/config:** `extern xthead_opcode_data[]`; prototypes for 11 decode entrypoints.
- **Dependencies:** `disas/riscv.h`.
- **Integration role:** Contract between extension module and core RISC-V disassembler dispatch.
- **Risks:** Low by itself; mismatch risk if declarations and implementation diverge.
- **Study notes:** Good map of supported T-Head extension families.

### `sources/virtualization-containers/qemu/disas/riscv-xventana.c`
- **Purpose:** Decoder + opcode metadata for Ventana conditional ops extension subset.
- **Important symbols/config:**
  - `ventana_opcode_data[]` for `vt.maskc` / `vt.maskcn`.
  - `decode_xventanacondops()` matches custom opcode and combined funct field.
- **Dependencies:** `qemu/osdep.h`, `disas/riscv.h`, `disas/riscv-xventana.h`.
- **Integration role:** Small extension plug-in to RISC-V disassembler decode chain.
- **Risks:** Very narrow matcher; unused `isa` and hardcoded field composition can miss future encoding changes.
- **Study notes:** Compact example of extension-specific decode logic with combined bit slices.

### `sources/virtualization-containers/qemu/disas/riscv-xventana.h`
- **Purpose:** Header for Ventana extension disassembler hooks.
- **Important symbols/config:** `extern ventana_opcode_data[]`, `decode_xventanacondops(rv_decode*, rv_isa)`.
- **Dependencies:** `disas/riscv.h`.
- **Integration role:** Exposes Ventana decoder to central extension dispatch.
- **Risks:** Minimal; mostly declaration maintenance.
- **Study notes:** Straightforward mirror of `.c` API.

