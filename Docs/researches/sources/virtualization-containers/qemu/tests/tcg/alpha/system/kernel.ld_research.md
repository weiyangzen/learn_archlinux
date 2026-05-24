# Research: sources/virtualization-containers/qemu/tests/tcg/alpha/system/kernel.ld

Source group: `group-036914-ba2d077a04ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/alpha/system/boot.S`

- **Purpose**
  - Minimal Alpha EV6 system boot/runtime support for QEMU TCG system tests.
  - Sets up stack, PAL exception vectors, serial output, and libc-like division helpers so test kernels can run without full OS/runtime.

- **Important symbols / configuration**
  - Entry/exit: `_start`, `_exit`.
  - Exception entry labels: `entInt`, `entArith`, `entMM`, `entIF`, `entUna`, `entSys` (all funnel to `log_exit`).
  - Serial helpers: `__sys_outc`, `__sys_outs`.
  - Division/remainder helpers: `__divqu`, `__remqu`, `__divqs`, `__remqs`, `__divlu`, `__remlu`, `__divls`, `__remls`.
  - PAL calls: `PAL_halt` (0), `PAL_wrent` (52), `PAL_wrkgp` (55).
  - UART constants for COM1 (`0x3f8`-`0x3ff`) and `load_pci_io` macro computing Typhoon PCI I/O base (`0xfffffd01fc000000`).
  - Local stack object: `stack` with 64 KiB reservation (`.skip 65536`), top symbol `$stack_end`.

- **Dependencies**
  - Alpha ISA/PAL environment (`call_pal`, exception vector semantics).
  - Typhoon chipset/QEMU machine mapping assumptions in `load_pci_io`.
  - A `main` symbol is expected and called via `bsr $26, main`.
  - Linker GP-rel relocation support (`!gpdisp!`, `!gprelhigh`, `!gprellow`), matching linker script placement.

- **Integration role**
  - Acts as the low-level runtime glue for Alpha system-mode TCG tests: bootstraps execution, provides panic path via serial, and supplies arithmetic routines often pulled from libc/compiler runtime.
  - Exception handlers intentionally terminate test runs with deterministic message (`"Terminated by exception.\n"`), aiding test diagnostics.

- **Risks / edge cases**
  - Hardware mapping is hardcoded to Typhoon/COM1 assumptions; portability to other Alpha board models is limited.
  - Divide-by-zero is explicitly not signaled; behavior is silent fallback (documented in comments), which can hide logic bugs.
  - Serial transmit loops busy-wait forever on LSR bit `0x20`; if UART path is broken, code can hang.
  - Custom div/rem routines use non-standard calling convention (`$24/$25` args, `$27` result, `$28` remainder scratch), so callers must match exactly.

- **Study notes**
  - The unsigned 64-bit divider (`__divqu`) is classic shift-subtract long division with shared remainder in `$28`; all other variants normalize signs/widths around it.
  - GP setup at `_start` and PAL `wrkgp` installation is central for exception handlers to access global data (`$errormsg`) safely.
  - Exception vector setup order maps indices 0..5 to specific trap classes through repeated `PAL_wrent`.

---

## FILE: `sources/virtualization-containers/qemu/tests/tcg/alpha/system/kernel.ld`

- **Purpose**
  - Linker script for the Alpha test kernel image, fixing virtual load address and section layout expected by this boot code and QEMU test environment.

- **Important symbols / configuration**
  - Entry point: `ENTRY(_start)`.
  - Base address: `. = 0xfffffc0000310000` (commented as Linux legacy kernel start).
  - Exported boundaries: `_text`, `_etext`, `_data`, `_edata`, `_end`.
  - Section order: `.text` → `.rodata` → align 8192 → `.got` → `.data` (including `*(.sdata)`) → `.bss`.

- **Dependencies**
  - Requires startup symbol `_start` from `boot.S`.
  - Must be compatible with GP-relative addressing and data accesses emitted by Alpha code.
  - Consumed by QEMU Alpha system test build flow (tcg test kernel link stage).

- **Integration role**
  - Provides deterministic in-memory layout for boot/runtime code and data, ensuring exception/serial/runtime helpers in `boot.S` resolve addresses correctly.
  - 8 KiB alignment before data/GOT likely supports Alpha ABI/layout expectations and keeps code/data boundaries stable for tests.

- **Risks / edge cases**
  - Hardcoded high virtual address is environment-specific; mismatched machine/firmware assumptions can prevent boot.
  - Minimal section coverage (`.text/.rodata/.got/.data/.bss`) may miss uncommon sections if future objects introduce them.
  - No explicit memory region constraints/checks; oversized additions could silently alter expected placement.

- **Study notes**
  - Useful to read together with `boot.S` GP-relative loads: linker-defined placement directly affects `!gprel*` relocations and runtime correctness.
  - `_end` marks image end and can be used by kernel/test code for simple heap or memory-bound calculations.

