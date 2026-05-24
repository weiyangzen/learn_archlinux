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
