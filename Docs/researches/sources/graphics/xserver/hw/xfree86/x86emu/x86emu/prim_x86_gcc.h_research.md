# Research: sources/graphics/xserver/hw/xfree86/x86emu/x86emu/prim_x86_gcc.h

Source group: `group-022415-e68e106a7160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/debug.h`
- **Purpose:** Compile-time debug/instrumentation control for instruction decode/trace/check paths in the emulator.
- **Important symbols/config:** `CHECK_*_F` and `DEBUG_*_F` flag tests against `M.x86.check` / `M.x86.debug`; flow macros like `TRACE_AND_STEP`, `SAVE_IP_CS`, `END_OF_INSTR`.
- **Dependencies:** Hard dependency on global emulator state macro `M` (from `regs.h`) and on debug helper functions (`x86emu_*` declarations here, implementations elsewhere); uses `_X_ATTRIBUTE_PRINTF` from `Xfuncproto.h`.
- **Integration role:** Called throughout opcode handlers to gate logging, disassembly, stepping, and runtime memory/IP/SP checks with near-zero cost when `DEBUG` is off.
- **Risks:** `#ifndef DEBUG` versions of `CHECK_*` expand to empty (not `0`), so misuse in expression contexts can break builds; macros include `goto EndOfTheInstructionProcedure` coupling control flow to label naming.
- **Study notes:** Trace where `DEBUG_*_F` bit values are defined and where `M.x86.debug/check` are set to understand runtime debug feature surfaces.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/decode.h`
- **Purpose:** Public decode/fetch/store interface for instruction execution.
- **Important symbols/config:** `FETCH_DECODE_MODRM`, `DECODE_RM_*_REGISTER`, `DECODE_CLEAR_SEGOVR()` (`M.x86.mode &= ~SYSMODE_CLRMASK`).
- **Dependencies:** Uses emulator integer types (`u8/u16/u32/uint`), global mode bits (`SYSMODE_CLRMASK` in `regs.h`), and decoder implementations.
- **Integration role:** Core boundary between opcode handlers and effective-address/data-access machinery (immediates, segment-relative accesses, ModR/M and SIB decode).
- **Risks:** Correctness is highly sensitive to segment override clearing and address-size/data-size prefix interactions; small decode bugs cascade across many opcodes.
- **Study notes:** Follow `fetch_decode_modrm` and `decode_rm{00,01,10}_address` implementations first; they are central for memory operand correctness.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/fpu.h`
- **Purpose:** Declares entry points for x87 ESC opcode groups `D8`..`DF`.
- **Important symbols/config:** `x86emuOp_esc_coprocess_d8` … `x86emuOp_esc_coprocess_df`.
- **Dependencies:** Uses `u8`; actual behavior depends on FPU decode/exec modules and optional FPU support compile flags elsewhere.
- **Integration role:** Lets main opcode table dispatch coprocessor opcodes uniformly, whether full FPU emulation is enabled or stubbed.
- **Risks:** Header mandates symbols exist “whether support compiled in or not”; missing stubs cause link failures.
- **Study notes:** Compare declarations with opcode table population (`ops` sources) to confirm all ESC groups are wired.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/fpu_regs.h`
- **Purpose:** Defines x87 register stack model and debug decode-print helpers.
- **Important symbols/config:** `union x86_fpu_reg_u`, `struct x86_fpu_reg`, `struct x86_fpu_registers`, tag constants (`X86_FPU_VALID`, `X86_FPU_*` types), `X86_FPU_STKTOP`.
- **Dependencies:** Most register structures gated by `X86_FPU_SUPPORT`; decode print macros depend on `DEBUG` and `DECODE_PRINTF` from `debug.h`.
- **Integration role:** Provides storage/tagging scheme for FPU values and instruction-name decoding index macros for i87 opcode tables.
- **Risks:** Union-based representation plus manual `tag` type tracking can desync value/type state; conversion policy is noted but not enforced here.
- **Study notes:** Inspect FPU operation implementations for how `tag` validity/type is updated after each arithmetic/load/store op.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/ops.h`
- **Purpose:** Exposes opcode dispatch tables.
- **Important symbols/config:** `x86emu_optab[0x100]` (primary opcode), `x86emu_optab2[0x100]` (`0x0F` extended opcodes).
- **Dependencies:** Requires consistent handler signatures `void handler(u8 op)` and table initialization code elsewhere.
- **Integration role:** Central dispatch indirection used by instruction fetch/decode loop.
- **Risks:** Incomplete table initialization or wrong handler signatures lead to undefined behavior at runtime.
- **Study notes:** Locate table initialization to map unsupported opcodes and default invalid-op handlers.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/prim_asm.h`
- **Purpose:** Watcom-specific inline assembly implementations for primitive ALU/shift/mul/div ops with flag fidelity.
- **Important symbols/config:** `__WATCOMC__` gate, `__HAVE_INLINE_ASSEMBLER__` (unless `VALIDATE`), many `*_asm` helpers using `#pragma aux` ABI specs.
- **Dependencies:** Compiler-specific calling convention/register constraints; assumes x86 instruction semantics and writable flags pointer (`u32 *flags`).
- **Integration role:** Performance path replacing C primitive ops so emulator can reuse host x86 instructions and exact flag results.
- **Risks:** Extremely non-portable; fragile under compiler/ABI changes; any mismatch in `parm/value/modify` declarations can corrupt state silently.
- **Study notes:** Verify which build targets still enable this path; compare one or two ops (`adc`, `shrd`, `idiv`) against C fallbacks for semantic parity.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/prim_ops.h`
- **Purpose:** Declares architecture-neutral primitive execution API used by opcode handlers.
- **Important symbols/config:** Full ALU/bit/shift/test/mul/div families, stack helpers (`push_*`, `pop_*`), I/O string ops (`ins/outs`), `cpuid`.
- **Dependencies:** Depends on global register/flag state conventions from emulator core; implementations may select C vs asm backends.
- **Integration role:** Abstraction layer that keeps opcode logic readable while centralizing arithmetic+flag semantics.
- **Risks:** Any inconsistency between function contracts and register side effects causes broad ISA correctness bugs.
- **Study notes:** Start with a single instruction path (e.g., `ADD r/m, r`) and trace through `prim_ops` call to understand side-effect boundaries.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/prim_x86_gcc.h`
- **Purpose:** GCC inline-asm helper for native `cpuid`.
- **Important symbols/config:** `hw_cpuid(u32 *a,*b,*c,*d)`; PIC/i386 variant preserves `ebx`; feature macro intended to signal hardware CPUID availability.
- **Dependencies:** Requires GCC on i386/x86-64 (`#error` otherwise); includes `x86emu/types.h`.
- **Integration role:** Optional fast path for implementing emulated `cpuid` instruction via host CPU query.
- **Risks:** Macro name inconsistency: PIC path defines `X86EMU_HAS_HW_CPUID`, non-PIC path defines `x86EMU_HAS_HW_CPUID` (lowercase `x`) which can break feature detection.
- **Study notes:** Grep for both macro spellings and normalize; confirm callers do not assume one specific variant.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/regs.h`
- **Purpose:** Defines emulator CPU state layout, flags/mode bitfields, and global environment handle.
- **Important symbols/config:** Register unions/structs (`Gen_reg_t`, `X86EMU_regs`, `X86EMU_sysEnv`), register alias macros (`R_AX`, `R_EIP`, `R_CS`, etc.), flag bits (`FB_*`, `F_*`), mode bits (`SYSMODE_*`), global `M` alias to `_X86EMU_env`.
- **Dependencies:** Uses fixed-width types and Xorg printf attribute macro; many other headers/macros assume `M.x86.*` shape from here.
- **Integration role:** Canonical shared state contract across decoder, execution core, debug, and memory/IO callbacks.
- **Risks:** Layout assumptions are critical (including endian-specific structs and optional packing pragmas); macro-heavy API can hide side effects and complicate debugging.
- **Study notes:** Treat this as the primary schema; when reading any opcode implementation, map every macro access back to this struct.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/types.h`
- **Purpose:** Provides emulator-local integer typedefs without clashing with system headers.
- **Important symbols/config:** Temporary macro remapping of `u8/u16/.../uint/sint` before typedefs; `NO_SYS_HEADERS` gate; `X86EMU_pioAddr`.
- **Dependencies:** `<stdint.h>`, optionally `<sys/types.h>`.
- **Integration role:** Base type layer used by nearly all x86emu headers/sources.
- **Risks:** Preprocessor remap trick can leak into includers if include ordering is unusual; potential namespace confusion in mixed legacy code.
- **Study notes:** Confirm whether macros are undefined elsewhere (not in this file); include-order discipline matters when integrating external headers.

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu/x86emui.h`
- **Purpose:** Internal umbrella header for emulator implementation units and system callback declarations.
- **Important symbols/config:** `_INLINE`, `X86EMU_UNUSED`, includes of all core internal headers, extern callback hooks `sys_rdb/sys_wrb/...` and `sys_inb/sys_outb/...`.
- **Dependencies:** Depends on `x86emu.h` for `X86APIP` and public interfaces; pulls in `regs/debug/decode/ops/prim/fpu` internals.
- **Integration role:** Bridge between platform-provided memory/IO backends and core emulator logic; central include for implementation files.
- **Risks:** High coupling: changing one included header propagates broadly; callback signature mismatch can break runtime memory/port semantics.
- **Study notes:** Locate where `sys_*` function pointers/macros are bound by host code to understand emulator-host integration boundaries.

