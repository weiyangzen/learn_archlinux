# Research: sources/graphics/xserver/hw/xfree86/x86emu/ops.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/xserver/hw/xfree86/x86emu/ops.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/xserver/hw/xfree86/x86emu/ops.c/chunk-2e7818e3a23d-00001-of-00002_research.md` |
| 2 | 262144-362953 | `Docs/researches/chunks/sources/graphics/xserver/hw/xfree86/x86emu/ops.c/chunk-2e7818e3a23d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2e7818e3a23d-00001-of-00002`

## `sources/graphics/xserver/hw/xfree86/x86emu/ops.c` (chunk `2e7818e3a23d-00001-of-00002`)

### Purpose
- Core opcode-implementation file for the real-mode x86 emulator.
- This chunk covers the instruction handlers from illegal-op handling through early/mid opcode space (roughly `0x00` to start of `0xC6`), including ALU, stack, prefixes, string ops, branches, moves, and grouped opcodes.
- Handlers are `static` per-opcode routines designed for fast dispatch via opcode tables (declared elsewhere).

### Important symbols / configuration
- Global machine state: `M.x86` (`R_*` registers, `mode`, flags, segment regs).
- Decode/trace lifecycle macros used in almost every handler:
  - `START_OF_INSTR`, `TRACE_AND_STEP`, `END_OF_INSTR`
  - `DECODE_PRINTF`, `DECODE_PRINTF2`, `DECODE_CLEAR_SEGOVR`
- Prefix/mode bits drive semantics:
  - `SYSMODE_PREFIX_DATA` (16/32-bit operand size)
  - `SYSMODE_PREFIX_ADDR` (16/32-bit address decode)
  - `SYSMODE_PREFIX_REPE`, `SYSMODE_PREFIX_REPNE`
  - `SYSMODE_SEGOVR_{ES,CS,SS,DS,FS,GS}`
- ModRM decode path:
  - `FETCH_DECODE_MODRM(mod,rh,rl)`
  - `decode_rm00_address`, `decode_rm01_address`, `decode_rm10_address`
  - `DECODE_RM_*_REGISTER`, `decode_rm_seg_register`
- Group-op dispatch tables in this chunk:
  - `opc80_*`, `opc81_*`, `opc82_*`, `opc83_*` (ALU imm groups)
  - `opcD0_*`, `opcD1_*` (rotate/shift groups)

### Dependencies
- Single include: `x86emu/x86emui.h` (brings state, helpers, flags/macros, memory/IO hooks).
- Heavy reliance on helper primitives defined elsewhere:
  - Arithmetic/logic with flag effects (`add_*`, `adc_*`, `cmp_*`, etc.)
  - Memory fetch/store (`fetch_data_*`, `store_data_*`, absolute ES variants)
  - Immediate fetch (`fetch_*_imm`)
  - Stack helpers (`push_*`, `pop_*`)
  - Port/string IO helpers (`ins`, `outs`)
  - Dispatch/IO hooks (`x86emu_optab2`, `sys_rdb`)

### Integration role
- Executes as the hot path of emulator instruction execution.
- Implements both direct opcodes and “group” opcodes whose sub-op comes from ModRM `rh`.
- Preserves prefix semantics across instruction boundaries (notably segment/prefix opcodes intentionally skip `DECODE_CLEAR_SEGOVR`).
- Bridges decode layer and execution layer: decode address/reg operands, call ALU/memory primitives, update flags/registers/memory.

### Risks / correctness concerns visible in this chunk
- High duplication across many opcode handlers increases maintenance risk and chance of per-op divergence.
- `x86emuOp_cwd` prints decode text twice (`DECODE_PRINTF("CWD\n")` appears after mode-specific print), likely a decode/logging defect.
- IMUL overflow logic appears simplistic/inconsistent for signed overflow detection (`res_hi != 0` and `res > 0xFFFF` patterns), which may mis-handle valid negative signed results.
- String-repeat loops in this chunk use `R_CX` directly; correctness depends on broader emulator design for address-size semantics.
- Illegal opcode handler behavior depends on `R_SP == 0` service-call convention; this implicit control path is fragile if caller invariants are violated.

### Study notes
- For deeper validation, trace these companion files next:
  - opcode tables (`optab.[ch]`) for dispatch mapping
  - arithmetic/flag helpers (`add_*`, `imul_*`, shift/rotate helpers)
  - ModRM/address decode helpers and prefix reset logic
- Good test focus areas:
  - IMUL signed overflow edge cases
  - REP/REPE/REPNE behavior with string ops (`MOVS/CMPS/STOS/LODS/SCAS`)
  - Segment override + memory operand interactions
  - `CALL/RET` near/far stack effects in 16/32 operand-size modes

### Chunk 2: `chunk-2e7818e3a23d-00002-of-00002`

## `sources/graphics/xserver/hw/xfree86/x86emu/ops.c` (chunk `262144-362953`)

### Purpose
Implements a large slice of single-byte opcode handlers (`0xC7`–`0xFF`) for the x86 emulator, then wires handlers into `x86emu_optab[256]` dispatch table. This chunk covers control-flow, interrupts, shifts/rotates, I/O, flag ops, string prefixes, grouped ALU ops, and indirect call/jump/push families.

### Important symbols / configuration
- Global CPU state: `M.x86.*` (registers, flags, mode bits).
- Mode gating: `SYSMODE_PREFIX_DATA` selects 16-bit vs 32-bit operand behavior.
- Decode/exec scaffolding: `START_OF_INSTR`, `FETCH_DECODE_MODRM`, `TRACE_AND_STEP`, `END_OF_INSTR`, `DECODE_CLEAR_SEGOVR`.
- Addressing helpers: `decode_rm00_address`, `decode_rm01_address`, `decode_rm10_address`.
- Register decode helpers: `DECODE_RM_BYTE_REGISTER`, `DECODE_RM_WORD_REGISTER`, `DECODE_RM_LONG_REGISTER`.
- Group-op function tables: `opcD0_byte_operation[]`, `opcD1_word_operation[]`, `opcD1_long_operation[]`.
- External hooks:
  - Interrupt hooks: `_X86EMU_intrTab[]`
  - Port I/O hooks: `sys_inb/sys_inw/sys_inl`, `sys_outb/sys_outw/sys_outl`

### Dependencies
- Relies heavily on shared arithmetic/flag helpers (`inc_*`, `dec_*`, `test_*`, `mul_*`, `div_*`, etc.).
- Stack and memory abstraction via `push_*`, `pop_*`, `fetch_data_*`, `store_data_*`, `mem_access_word`.
- i87 opcodes (`0xD8..0xDF`) are delegated to coprocessor handlers declared elsewhere.

### Integration role
- Core runtime dispatch layer: `x86emu_optab` binds opcode byte to handler function, making this file central to instruction execution.
- Prefix handlers (`LOCK`, `REPNE`, `REPE`) mutate mode state consumed by later instructions.
- Control-transfer handlers (`CALL/JMP/RET/IRET/INT`) bridge opcode decode with emulator control-flow and interrupt model.

### Risks / quirks in this chunk
- Several decode/debug strings look inconsistent/typoed (e.g., C7 path logs “opcode 8F”; D1 mod=2 16-bit path prints `"BYTE PTR"` while operating on word data).
- `AAM`/`AAD` hard-stop unless immediate base is `10`; non-decimal forms are explicitly unimplemented.
- Mixed 16/32-bit paths often mask/truncate IP/EIP (`& 0xffff`), which may be intentional for this emulator model but is a correctness hotspot.
- `FF /mod=11 /rh=2` (near call r/m in data-prefix path) casts decoded long register pointer to `u16*`, then writes `R_EIP` from `*destreg`; this looks width-unsafe.
- `FF /mod=11` marks some encodings as undefined and halts (`HALT_SYS`) instead of emulating all variants.
- Interrupt fallback path manually pushes flags/CS/IP and fetches vectors; correctness depends on external flag/stack semantics.

### Study notes
- For grouped opcodes (`F6/F7/FE/FF`, `D0..D3`), read by `(mod, rh)` matrix first; behavior branches primarily on `rh` sub-op and operand size mode.
- Validate semantics against Intel docs around:
  - `ENTER/LEAVE`, far call/jump/ret, and `IRET`
  - shift/rotate flag behavior (`CL` count paths)
  - `DIV/IDIV` exception behavior (handled in helper functions, not visible here)
- Treat `x86emu_optab` as the authoritative opcode map; comments include at least minor numbering typos around `0xAE/0xAF` labels.
