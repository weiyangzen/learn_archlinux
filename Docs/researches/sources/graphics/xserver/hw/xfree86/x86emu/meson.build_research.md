# Research: sources/graphics/xserver/hw/xfree86/x86emu/meson.build

Source group: `group-022413-dc5404ea2bfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/x86emu/debug.c`

- **Purpose:** Debug/trace support for the x86 real-mode emulator: register dumps, decoded instruction printing, memory dump, and an interactive single-step console.
- **Important symbols/config:**
  - `X86EMU_trace_regs`, `X86EMU_trace_xregs`, `x86emu_single_step`, `X86EMU_trace_on/off`
  - Decode buffer helpers: `x86emu_decode_printf`, `x86emu_inc_decoded_inst_len`, `x86emu_end_instr`
  - Built under `#ifdef DEBUG`; behavior controlled by debug flag bits in `M.x86.debug`.
- **Dependencies:** Global CPU state `M`, memory fetch helpers (`fetch_data_*`), opcode table dispatch (`x86emu_optab`), low-level read callback `sys_rdb`, and `printk`.
- **Integration role:** Called from opcode execution macros (`TRACE_REGS`, stepping paths) to surface decode/trace info without changing execution handlers.
- **Risks/quirks:**
  - `disassemble_forward()` copies `M` into `tregs` but fetch/dispatch still references `M`; likely not isolating state as intended.
  - `x86emu_decode_printf()` uses `sprintf` into shared decode buffer without explicit bounds checks.
  - `parse_line()` can overrun `ps[10]` on many tokens.
  - `x86emu_print_int_vect()` checks `iv > 256` (edge case `iv == 256` still invalid for IVT).
- **Study notes:** Debug flow is flag-driven and tightly coupled to execution macros; safest way to extend tracing is to preserve `START/TRACE/END` macro patterns.

---

## `sources/graphics/xserver/hw/xfree86/x86emu/decode.c`

- **Purpose:** Core execution loop + instruction-stream decoding/memory access glue (fetch immediate values, decode ModRM/SIB addressing, segment selection).
- **Important symbols/config:**
  - Execution/control: `X86EMU_exec`, `X86EMU_halt_sys`, `x86emu_intr_raise`, `x86emu_intr_handle`
  - Decode helpers: `fetch_decode_modrm`, `fetch_{byte,word,long}_imm`
  - Addressing/segment logic: `get_data_segment`, `decode_rm{00,01,10}_address`, `decode_sib_address`
  - Access APIs: `fetch_data_*`, `store_data_*` and `_abs` variants.
- **Dependencies:** Global state `M`, callbacks `sys_rd*`/`sys_wr*`, opcode table `x86emu_optab`, interrupt hook table `_X86EMU_intrTab`, and debug hooks in `debug.c`.
- **Integration role:** This is the decode/runtime backbone used by opcode handlers in `ops.c`, `ops2.c`, and `fpu.c`.
- **Risks/quirks:**
  - `decode_sib_address()` appears to use `R_ESP` for `[EBP]` path (`sib base=5, mod!=0`) which is suspicious.
  - `decode_rm10_address()` sets `SYSMODE_SEG_DS_SS` for `[EDX+disp]` in 32-bit path (unexpected; SS default usually tied to EBP/ESP addressing).
  - Segment/mode-bit correctness depends on timely `DECODE_CLEAR_SEGOVR()` by opcode handlers.
- **Study notes:** Most semantic bugs in emulator cores come from addressing/segment-default corner cases; this file is the first place to verify against ISA docs.

---

## `sources/graphics/xserver/hw/xfree86/x86emu/fpu.c`

- **Purpose:** Decoding and optional execution of x87 escape opcodes (`0xD8`–`0xDF`).
- **Important symbols/config:**
  - Entry points: `x86emuOp_esc_coprocess_d8` … `x86emuOp_esc_coprocess_df`
  - Debug decode tables (`x86emu_fpu_op_*_tab`) under `#ifdef DEBUG`
  - Runtime execution gated by `#ifdef X86EMU_FPU_PRESENT`.
- **Dependencies:** Common decode macros (`FETCH_DECODE_MODRM`, `decode_rmXX_address`), global state `M`, and backend `x86emu_fpu_*` routines.
- **Integration role:** Plugged into main opcode dispatch (in other source files) for x87 instruction family.
- **Risks/quirks:**
  - If `X86EMU_FPU_PRESENT` is off, handlers decode but effectively do not execute x87 semantics (compatibility tradeoff).
  - Correctness is split across this dispatcher and external `x86emu_fpu_*` backend; mismatches are hard to diagnose.
- **Study notes:** The modrm split pattern is consistent and reusable; debugging fidelity depends heavily on the mnemonic tables.

---

## `sources/graphics/xserver/hw/xfree86/x86emu/meson.build`

- **Purpose:** Build definition for the x86 emulator static library.
- **Important symbols/config:**
  - Source set `srcs_xorg_x86emu` (`debug.c`, `decode.c`, `fpu.c`, `ops2.c`, `ops.c`, `prim_ops.c`, `sys.c`)
  - Target `xorg_x86emu = static_library('x86emu', ...)`
  - Includes `inc`, `xorg_inc`; dependency `common_dep`.
- **Dependencies:** Meson project-level include variables and dependency objects.
- **Integration role:** Produces `x86emu` static lib consumed by Xorg’s `hw/xfree86` stack.
- **Risks/quirks:** New opcode/engine files must be manually added to `srcs_xorg_x86emu`; omission silently drops functionality.
- **Study notes:** This file is the single source-of-truth for compilation units in this directory.

---

## `sources/graphics/xserver/hw/xfree86/x86emu/ops2.c`

- **Purpose:** Implements selected two-byte opcode (`0x0F xx`) handlers plus dispatch table `x86emu_optab2[256]`.
- **Important symbols/config:**
  - Implemented handlers include: `RDTSC`, near `Jcc`, `SETcc`, `BT/BTS/BTR/BTC`, `SHLD/SHRD`, `IMUL r,rm`, `LSS/LFS/LGS`, `MOVZX/MOVSX`, `BSF/BSR`, `BSWAP`, FS/GS push/pop, `CPUID`.
  - Many entries intentionally map to `x86emuOp2_illegal_op`.
- **Dependencies:** Decode/address helpers from `decode.c`, primitive ops from `prim_ops.c`, stack/data access helpers, and `cpuid()` implementation.
- **Integration role:** Secondary opcode dispatcher reached from primary opcode logic when `0x0F` prefix is seen.
- **Risks/quirks:**
  - `SETNL` (`0x9D`) condition appears to match `SETL` (likely missing negation).
  - `SHRD` handlers print mnemonic `"SHLD"` in decode string.
  - Signed `IMUL` overflow detection logic is simplistic in some paths.
  - `BSF/BSR` write destination even when source is zero (x86 leaves destination undefined).
  - Large unsupported opcode surface (`illegal`) limits compatibility.
- **Study notes:** File follows repetitive modrm-case templates; useful for adding opcodes, but easy to copy/paste subtle semantic bugs.

---

## `sources/graphics/xserver/hw/xfree86/x86emu/prim_ops.c`

- **Purpose:** Arithmetic/logic/shift/rotate/mul/div/string-I/O primitives with x86 flag semantics; foundational execution helpers.
- **Important symbols/config:**
  - Flag math helpers: `x86emu_parity_tab`, `PARITY`, `XOR2`
  - ALU families: `add/adc/sub/sbb/cmp/and/or/xor/test/neg/not` for byte/word/long
  - Shift/rotate: `rol/ror/rcl/rcr/shl/shr/sar/shld/shrd`
  - Multiply/divide: `mul/imul/div/idiv` plus `imul_long_direct`
  - Runtime helpers: `push/pop_{word,long}`, `mem_access_word`, `ins`, `outs`, `cpuid`.
- **Dependencies:** Global machine state `M`, flag/register macros, memory/IO callbacks (`sys_rd*`, `sys_wr*`, `sys_in*`, `sys_out*`), and interrupt raiser `x86emu_intr_raise`.
- **Integration role:** Core semantic engine used broadly by opcode handlers in `ops.c`/`ops2.c`.
- **Risks/quirks:**
  - Extremely flag-sensitive code; small mistakes cause broad ISA divergence.
  - Potential signed-overflow check issues (e.g., `imul_word/imul_long` sign-extension comparisons look suspicious).
  - Software fallback divide paths are complex and hard to validate.
  - `outs()` uses `ES:SI` as source in this snippet; architectural expectation is typically `DS:SI` unless override.
  - Shift-count edge behavior is sometimes hard-coded where ISA marks flags undefined.
- **Study notes:** Highest-value verification target is differential testing vs real x86 (especially flags, shifts/rotates, and divide exceptions).

