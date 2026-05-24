# Research: sources/graphics/xserver/hw/xfree86/x86emu/validate.c

Source group: `group-022414-b240f5a111f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/x86emu/sys.c`

- **Purpose**
  - Implements the emulator’s default system-facing layer: memory reads/writes, programmed-I/O stubs, interrupt hook table setup, and software interrupt state preparation.
  - Acts as a pluggable boundary between core instruction execution and host/platform behavior.

- **Important symbols/configuration**
  - Global state/hook points: `_X86EMU_env`, `_X86EMU_intrTab[256]`.
  - Default memory accessors: `rdb/rdw/rdl`, `wrb/wrw/wrl` with bounds checks against `M.mem_size`.
  - Default PIO handlers: `p_inb/p_inw/p_inl`, `p_outb/p_outw/p_outl` (no real hardware access; read returns `0`).
  - Active function pointers used by emulator core: `sys_rdb/sys_rdw/sys_rdl/sys_wrb/sys_wrw/sys_wrl`, `sys_in*/sys_out*`.
  - Setup APIs: `X86EMU_setupMemFuncs`, `X86EMU_setupPioFuncs`, `X86EMU_setupIntrFuncs`.
  - Interrupt flow helper: `X86EMU_prepareForInt(int num)` pushes FLAGS/CS/IP, clears `IF`/`TF`, loads vector from IVT (`num*4`).

- **Dependencies**
  - Headers: `x86emu.h`, internal `x86emui.h`, `regs.h`, `debug.h`, `prim_ops.h`.
  - Uses global machine/register macro `M` and stack/flag helpers (`push_word`, `CLEAR_FLAG`, `mem_access_word`).
  - Endianness/unaligned handling via `__BIG_ENDIAN__` and `__GNUC__`-specific packed access helpers (`ldw_u`, `ldl_u`, `stw_u`, `stl_u`), fallback to `memmove`.

- **Integration role**
  - Core decode/execute code can call `sys_*` indirection, letting embedding code override memory/PIO behavior without patching instruction logic.
  - Interrupt hook table allows selective host interception of software interrupts while preserving emulator reflection path.

- **Risks**
  - Underflow-prone range checks (`addr > M.mem_size - N`) can misbehave if `mem_size < N` and unsigned math wraps.
  - Setup APIs blindly assign function pointers; null callbacks can crash later.
  - Default PIO no-ops can silently hide missing integration (emulated code reads zeros/writes discarded).
  - Global mutable hooks/state are not thread-safe.

- **Study notes**
  - Track callsites of `sys_*` to confirm all memory/IO passes through override layer.
  - Verify how `mem_access_word` maps IVT reads and whether real-mode segment semantics are faithfully preserved.
  - Compare `HALT_SYS()` behavior in debug vs non-debug builds for failure diagnostics.

---

## `sources/graphics/xserver/hw/xfree86/x86emu/validate.c`

- **Purpose**
  - Standalone validation harness comparing emulator primitive operations against real CPU behavior (via `*_asm` reference helpers), including flag correctness.

- **Important symbols/configuration**
  - Flag mask: `ALL_FLAGS` (`CF,PF,AF,ZF,SF,OF`).
  - Massive macro framework (`VAL_*`) generates repetitive test loops for unary/binary/ternary ops, rotates/shifts, mul/div families.
  - `main` initializes `M`, captures baseline flags with `get_flags_asm() & ~ALL_FLAGS`, then runs a long fixed battery (`add/adc/sub/...`, shifts/rotates, mul/div, adjust ops).
  - Trace mode enabled by any CLI arg (`trace = true`) for verbose per-case printing.
  - `printk` wraps `vfprintf(stdout, ...)`; `print_flags` renders human-readable flag sets.

- **Dependencies**
  - Public emulator API/state via `x86emu.h` and global `M`.
  - Assembly reference layer from `x86emu/prim_asm.h` (e.g., `add_byte_asm`, `get_flags_asm`).
  - C runtime: `stdio`, `stdlib`, `string`, `stdarg`.

- **Integration role**
  - Not runtime emulator logic; it is a correctness regression tool for arithmetic/logic primitive implementation and FLAGS behavior.
  - Useful when porting compiler/architecture or modifying `prim_ops` internals.

- **Risks**
  - Heavy macro metaprogramming is brittle; correctness depends on hidden variable names (`def_flags`, `trace`, `M`) existing in expansion scope.
  - Test-space sampling is sparse for many 16/32-bit ops (coarse increments), so edge cases may be missed.
  - Commented known discrepancy (`das_byte` fail at `0x9A`) indicates known imperfection/compat nuance.
  - Division tests skip synchronous interrupt cases, reducing coverage of trap behavior.

- **Study notes**
  - Map each `VAL_*` call to corresponding primitive function definitions to identify untested ops.
  - If extending tests, prefer explicit helper functions over additional macros for maintainability.
  - Confirm expected behavior for undefined/implementation-specific flags to avoid false failures across CPUs/toolchains.

---

## `sources/graphics/xserver/hw/xfree86/x86emu/x86emu.h`

- **Purpose**
  - Public API header for embedders of the real-mode x86 emulator: types, callback interfaces, setup functions, debug flags, and top-level execution controls.

- **Important symbols/configuration**
  - Calling convention abstraction: `X86API`, `X86APIP`; `SCITECH` branch changes ABI/type definitions (`X86EMU_pioAddr`).
  - Callback structs:
    - `X86EMU_pioFuncs` (`inb/inw/inl/outb/outw/outl`)
    - `X86EMU_memFuncs` (`rdb/rdw/rdl/wrb/wrw/wrl`)
  - Exposed default memory functions: `rdb`, `rdw`, `rdl`, `wrb`, `wrw`, `wrl`.
  - Interrupt callback type/table: `X86EMU_intrFuncs`, `_X86EMU_intrTab[256]`.
  - Setup/entry APIs: `X86EMU_setupMemFuncs`, `X86EMU_setupPioFuncs`, `X86EMU_setupIntrFuncs`, `X86EMU_prepareForInt`, `X86EMU_exec`, `X86EMU_halt_sys`.
  - Debug controls: `HALT_SYS()` macro and `DEBUG_*` bit flags (`DEBUG_MEM_TRACE_F`, `DEBUG_IO_TRACE_F`, etc.).

- **Dependencies**
  - Includes `x86emu/types.h` and `x86emu/regs.h` (or `scitech.h` under `SCITECH`).
  - Consumers are expected to link with implementation units that define globals/functions declared here.

- **Integration role**
  - Primary contract between emulator core and host application.
  - Enables host-defined memory/IO/interrupt behavior while keeping core CPU emulation generic.

- **Risks**
  - API exposes global mutable state patterns (interrupt table, hook setters), which can complicate reentrancy/threaded use.
  - Conditional ABI macros (`SCITECH`, packing pragmas) can cause subtle compatibility issues across toolchains.
  - Minimal safety guarantees in interface (no null-check contracts documented for callback setup).

- **Study notes**
  - Treat this file as the canonical embedding surface; cross-check each declaration against implementation files (`sys.c`, decode/trace units).
  - When integrating, define callback lifetimes and initialization order early (before `X86EMU_exec`) to avoid default no-op IO behavior.

