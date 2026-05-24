# Research: sources/graphics/mesa/src/freedreno/qrisc/meson.build

Source group: `group-020939-44a07e24be40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/qrisc/README.rst`
- **Purpose:** In-repo technical spec for QRisc microcode architecture, ISA, register model, packet dispatch, and generation differences (a5xx/a6xx/a7xx, SQE/BR/BV/LPAC).
- **Important symbols/config:** `$data/$addr/$usraddr/$memdata/$regdata/$rem`, control/sqe/pipe register spaces, modifiers `(rep)/(xmovN)/(sdsN)/(peek)`, `waitin` + delay-slot packet ABI, jump table bootstrap.
- **Dependencies:** Conceptually tied to `adreno_control_regs.xml`, PM4 packet model, and assembler/disassembler behavior.
- **Integration role:** Canonical mental model for understanding `qrisc.xml`, assembler grammar, disassembler annotations, and emulator semantics.
- **Risks:** Contains explicit TODO/unknowns (call depth, some behaviors), so parts are empirical and may lag newer firmware quirks.
- **Study notes:** Use this first, then cross-check exact encodings in `qrisc.xml` and runtime behavior in `emu*.c`.

## `sources/graphics/mesa/src/freedreno/qrisc/asm.c`
- **Purpose:** CLI assembler (`qrisc-asm`) from textual QRisc asm to firmware dwords.
- **Important symbols/config:** global `gpuver`, instruction buffer, label table, `decl_jumptbl()`, `next_section()`, pseudo-op expansion (`OPC_BREQ/BRNE/JUMP/RAW_LITERAL/JUMPTBL`), label resolution.
- **Dependencies:** `parser.y`/`lexer.l` (`yyparse`), generated `encode.h` from `qrisc.xml`, util mappings (`qrisc_util_init`, pm4 ids, nop literal helper).
- **Integration role:** Writes first dummy dword, encodes sections, emits jump table literals for packet dispatch.
- **Risks:** Fixed-size static arrays (`instructions`, `labels`), minimal I/O error handling for `write()`, branch offset correctness depends on parser-generated instruction ordering.
- **Study notes:** The meta-op lowering pass in `emit_instructions()` is key to understanding assembly semantics.

## `sources/graphics/mesa/src/freedreno/qrisc/asm.h`
- **Purpose:** Shared assembler interface and parse helpers.
- **Important symbols/config:** `struct asm_label`, `gpuver`, `parse_reg/parse_literal/parse_bit` inline parsers and register aliases (`$rem/$addr/$usraddr/$data/$sp/$lr`).
- **Dependencies:** `qrisc.h` enums/regs, libc string/number parsing.
- **Integration role:** Used by lexer/parser semantic actions to convert token text into numeric fields.
- **Risks:** Inline parsers hard-exit on malformed input; no range validation beyond parse success.
- **Study notes:** Alias mapping here must stay consistent with `qrisc.xml` display names and emulator special-reg semantics.

## `sources/graphics/mesa/src/freedreno/qrisc/disasm.c`
- **Purpose:** CLI disassembler (`qrisc-disasm`) with optional emulator-driven bootstrap and interactive execution mode.
- **Important symbols/config:** `verbose`, `emulator`, decode callbacks (`field_cb`, `post_instr_cb`, `no_match`), jump-table detection, `.section BV/LPAC` handling, `-r/-e/-g/-v/-u`.
- **Dependencies:** generated `qrisc-isa`, `isaspec`, PM4 helpers, util register-name maps, emulator subsystem (`emu.*`).
- **Integration role:** Reconstructs assembly text suitable for reassembly, including packet entrypoints and appended BR/BV/LPAC firmware regions.
- **Risks:** Heuristic jump-table search and bootstrap assumptions can fail on unusual firmware layouts; emulator support restricted to a6xx-a7xx.
- **Study notes:** `disasm()` path (not `disasm_raw`) shows how packet tables and multi-processor blobs are inferred.

## `sources/graphics/mesa/src/freedreno/qrisc/emu-ds.c`
- **Purpose:** Emulates draw-state-specific control register side effects (`CP_SET_DRAW_STATE` family).
- **Important symbols/config:** `DRAW_STATE_SET_HDR/SEL/ACTIVE_BITMASK/HDR/BASE/SDS_*`, `emu_draw_state` state slots.
- **Dependencies:** `emu.h` register helper API.
- **Integration role:** Supplements generic control-reg emulation so firmware paths manipulating draw-state groups behave plausibly.
- **Risks:** Marked TODO/approximate behavior; may miss hardware subtleties.
- **Study notes:** Focus on `emu_set_draw_state_reg()` for selection/save-restore logic across groups.

## `sources/graphics/mesa/src/freedreno/qrisc/emu-regs.c`
- **Purpose:** Central register access layer for emulator (GPR/control/SQE/pipe/GPU + special FIFO regs).
- **Important symbols/config:** side-effectful writes (`PACKET_TABLE_WRITE`, `REG_WRITE`, `NRT_DATA`, BV/LPAC thread-sync hacks), `data_mode`, pipe-reg address detection, `$data/$memdata/$regdata` streaming behavior.
- **Dependencies:** util name-to-offset helpers, memory helpers in `emu.c`, draw-state hooks.
- **Integration role:** Encodes most “hardware behavior” when firmware reads/writes special registers.
- **Risks:** Contains deliberate hacks and simplified queue models; behavior may diverge for edge synchronization/privileged address cases.
- **Study notes:** `emu_get_fifo_reg()` and `emu_set_fifo_reg()` explain most packet and register IO semantics.

## `sources/graphics/mesa/src/freedreno/qrisc/emu-ui.c`
- **Purpose:** Interactive TTY UI for stepping/running emulator, injecting packets, and inspecting/writing state.
- **Important symbols/config:** raw-char menu loop, commands `(s/r/d/w/p/h/q)`, register/memory dump with change highlighting.
- **Dependencies:** `emu.h` APIs, util naming printers, PM4 header builders.
- **Integration role:** Human debugging surface for firmware behavior and state transitions.
- **Risks:** Input parsing is permissive/minimal; assumes interactive terminal behavior.
- **Study notes:** `emu_packet_prompt()` is useful to understand how synthetic PM4 packets are fed into ROQ.

## `sources/graphics/mesa/src/freedreno/qrisc/emu.c`
- **Purpose:** Instruction-level QRisc emulator core (decode, execute, delay slots, bootstrap run).
- **Important symbols/config:** `emu_alu()`, `emu_instr()` opcode dispatch, `(rep)/(xmov)/(sds)` behavior, branch/waitin handling, call/ret stack via SQE regs, memory map and bounds checks.
- **Dependencies:** generated decoder (`qrisc_isa_decode`), `emu-regs`/`emu-ui`, PM4 helpers, util math.
- **Integration role:** Enables disassembler bootstrap analysis and optional live emulation for firmware investigation.
- **Risks:** Partial implementation (`SETSECURE` TODO, approximations), exits on unhandled opcodes/invalid packets, hardcoded fw-specific init values.
- **Study notes:** `emu_step()` precisely models delay-slot ordering and packet dispatch after `waitin`.

## `sources/graphics/mesa/src/freedreno/qrisc/emu.h`
- **Purpose:** Emulator data model and API contract.
- **Important symbols/config:** register bank sizes, `emu_queue`, `emu_draw_state`, memory constants (`EMU_MEMORY_SIZE`, `EMU_INSTR_BASE`), `struct emu` runtime flags and processor mode.
- **Dependencies:** bitset utilities, `qrisc.h`.
- **Integration role:** Shared state definition across execution, register handling, UI, and disassembler bootstrap.
- **Risks:** Large fixed arrays imply memory cost; queue semantics and state flags are simplistic by design.
- **Study notes:** Macro accessors (`EMU_CONTROL_REG`, etc.) are key for lazy name→offset lookups.

## `sources/graphics/mesa/src/freedreno/qrisc/isa.h`
- **Purpose:** Small helper for decoder object construction.
- **Important symbols/config:** `__instruction_create()` maps immediate opcode variants (`OPC_*I`) back to base ALU opcode and sets `has_immed`.
- **Dependencies:** `qrisc.h`, isaspec-generated decode flow.
- **Integration role:** Normalizes decoded instruction representation for downstream tools/emulator.
- **Risks:** Mapping list must stay synced with opcode enum/spec.
- **Study notes:** Minimal file but critical glue between generated decoder and internal instruction struct.

## `sources/graphics/mesa/src/freedreno/qrisc/lexer.l`
- **Purpose:** Flex lexer for QRisc assembler syntax.
- **Important symbols/config:** tokenization of registers, control/sqe refs (`@`,`%`), labels (`#name`), literals (`[hex]`), modifiers `(rep)/(xmovN)/(sdsN)/(peek)`, directives (`.align/.jumptbl/.section`), opcodes.
- **Dependencies:** parser token definitions (`parser.h`), asm parse helpers (`asm.h`).
- **Integration role:** Front-end text scanner feeding Bison grammar.
- **Risks:** Unknown tokens terminate parse; ordering-sensitive regexes; numeric parsing delegated to C library.
- **Study notes:** The lexer hardcodes full opcode vocabulary; additions require lexer + parser + enum/spec updates.

## `sources/graphics/mesa/src/freedreno/qrisc/meson.build`
- **Purpose:** Build graph for QRisc assembler/disassembler tools and tests.
- **Important symbols/config:** generated parser/lexer and ISA encode/decode artifacts, executables `qrisc-asm`/`qrisc-disasm`, 64-bit guard for disasm (`sizeof(size_t) > 4`), test diff targets.
- **Dependencies:** `bison`, `flex`, `isaspec` generators, freedreno/rnn libs, mesautil.
- **Integration role:** Wires source + generated files into toolchain and CI tests against reference firmware/asm traces.
- **Risks:** Tool availability and platform width affect target presence; test coverage limited to reference fixtures.
- **Study notes:** Generated headers (`encode.h`, `qrisc-isa.[ch]`) are central and must match `qrisc.xml`.

## `sources/graphics/mesa/src/freedreno/qrisc/parser.y`
- **Purpose:** Bison grammar + semantic actions for QRisc assembly.
- **Important symbols/config:** instruction builders (`new_instr`, `dst/src/immed/...`), grammar for ALU/control/load-store/branch/other ops, directives/labels/sections, modifiers and preincrement.
- **Dependencies:** `asm.h` APIs, lexer tokens, `qrisc_instr` fields.
- **Integration role:** Produces populated instruction stream consumed by assembler emission pass.
- **Risks:** Semantic correctness depends on action-side field assignment; limited validation for illegal combinations beyond grammar.
- **Study notes:** Pseudo behavior (e.g., `mov` as `OPC_OR` with `src1=0`) is encoded here and later canonicalized in encoding.

## `sources/graphics/mesa/src/freedreno/qrisc/qrisc.h`
- **Purpose:** Core shared ISA types/constants.
- **Important symbols/config:** `qrisc_opc` enum (real + pseudo opcodes), special register enum (`REG_*`), `struct qrisc_instr`, `qrisc_nop_literal()`.
- **Dependencies:** consumed by assembler, disassembler, emulator, generated ISA glue.
- **Integration role:** Single source of truth for internal instruction representation and special-reg identities.
- **Risks:** Enum evolution must stay synchronized with grammar and XML encoding patterns.
- **Study notes:** Distinction between real opcodes and pseudo opcodes (`OPC_JUMP`, `OPC_JUMPTBL`, etc.) is fundamental.

## `sources/graphics/mesa/src/freedreno/qrisc/qrisc.xml`
- **Purpose:** Machine-readable ISA specification used to generate encoder/decoder.
- **Important symbols/config:** bitset layouts, gen-conditional opcode patterns (a5/a6/a7), display overrides, branch/call encodings, control/sqe/load-store formats, modifiers and custom fields.
- **Dependencies:** isaspec codegen tools; custom field printers in `disasm.c`; opcode enum consistency in `qrisc.h`.
- **Integration role:** Authoritative encoding/decoding contract bridging text asm and binary firmware.
- **Risks:** Spec drift from real hardware or C enums causes silent mis-encode/decode bugs; generation-specific overlaps are complex.
- **Study notes:** Compare `<gen min/max>` splits and opcode overlaps to understand cross-generation behavior changes.

## `sources/graphics/mesa/src/freedreno/qrisc/util.c`
- **Purpose:** Register/packet name-resolution utilities and firmware/generation initialization.
- **Important symbols/config:** RNN DB loading (`adreno.xml`), domain selection by `fw_id`, name↔offset helpers for control/sqe/pipe/gpu/gpr regs, pm4 enum mapping, colored output.
- **Dependencies:** `rnn/rnndec`, `util.h` fw id enum, global decode context.
- **Integration role:** Shared lookup backbone for assembler parsing, disassembler annotation, emulator prompts/behavior.
- **Risks:** Runtime dependency on XML database correctness; unknown names often hard-exit.
- **Study notes:** `qrisc_util_init()` is the generation switchboard; it determines many downstream decode/print semantics.

## `sources/graphics/mesa/src/freedreno/qrisc/util.h`
- **Purpose:** Public declarations for QRisc utility layer.
- **Important symbols/config:** fw-id enum (`QRISC_A530`…`QRISC_A750`), `qrisc_get_fwid()` extraction from firmware header, name mapping APIs, color print enum.
- **Dependencies:** included across asm/disasm/emu code.
- **Integration role:** Stable interface boundary for all tooling helpers.
- **Risks:** New firmware ids must be added here and in `util.c` init logic together.
- **Study notes:** `qrisc_get_fwid()` (bits 12-24 of first dword) underpins automatic GPU version inference.

