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
