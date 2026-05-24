# Research: sources/virtualization-containers/qemu/tests/tcg/arm/system/test-armv6m-undef.ld

Source group: `group-036917-583eb6dba225`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/arm/system/boot.S`
- **Purpose**: Minimal Armv7 system bootstrap for QEMU TCG system tests: sets vectors, stack, MMU, semihosting I/O/exit, and exception handling glue before calling `main`.
- **Important symbols/config**:
  - Semihosting ABI: `semihosting_call` (`svc 0x123456`), `SYS_WRITEC`, `SYS_WRITE0`, `SYS_EXIT`.
  - Entry/flow: `__start` -> set `VBAR` -> set `sp` -> `mmu_setup` -> `main`.
  - Exit path: `_exit` maps return code to `ADP_Stopped_ApplicationExit` vs `ADP_Stopped_InternalError`.
  - MMU: `ttb` first-level short-descriptor table (4096 entries), identity maps two 1MB sections (`.text` RO+X, `.data` RW+XN), sets `DACR`, `TTBCR`, `TTBR0`, `SCTLR`.
  - Exception vectors/handlers: `vector_table`, `reset/undef/software_intr/prefetch_abort/data_abort/IRQ/FIQ` -> `exception_handler` (print + semihost exit).
  - Test runtime helpers: `__sys_outc` (single char output), `raise` stub (always fatal).
- **Dependencies**:
  - Arm CP15 system register access (`mcr`, `isb`) and AArch32 privilege mode.
  - Linker-provided section symbols/placement (`.text`, `.data`, `ttb`, `stack_end`).
  - Semihosting support enabled in emulator.
  - External `main` and `minilib`-style runtime expectations.
- **Integration role**: Acts as shared low-level runtime for Arm system-mode tests that need deterministic boot and host-visible I/O/termination.
- **Risks**:
  - Hardcoded minimal MMU map (only two sections) can break if code/data grow into new 1MB regions.
  - `SCTLR`/table attributes are simplified for QEMU; may not match strict hardware behavior.
  - Exception handling always exits, so it is good for tests but poor for debugging continuation.
- **Study notes**:
  - Good reference for “smallest viable” Armv7 bare-metal+MMU bring-up in test harnesses.
  - Pay attention to AP/XN bits and section-index computation (`lsr #(20-2)`) for table slot addressing.

### `sources/virtualization-containers/qemu/tests/tcg/arm/system/kernel.ld`
- **Purpose**: Linker script for Arm `virt` machine test kernel image layout.
- **Important symbols/config**:
  - `ENTRY(__start)`.
  - Load base set to `1 << 30` (1 GiB RAM start on virt machine).
  - Sections: `.text`, `.rodata`, then align to `2 MiB` before `.data`, then `.bss`.
  - Discards `.ARM.attributes`.
- **Dependencies**:
  - Boot code expects `__start` and coherent `.text/.data` placement.
  - MMU setup in `boot.S` assumes section-based identity mapping for these regions.
- **Integration role**: Ensures deterministic virtual addresses/segment boundaries compatible with bootstrap/MMU assumptions.
- **Risks**:
  - If section placement crosses extra 1MB boundaries, current MMU setup may not map all needed pages.
  - Discarding attributes is fine for tests but drops metadata useful for some tooling.
- **Study notes**:
  - The 2MB alignment for writable region simplifies coarse-grained mapping and isolation in test setups.

### `sources/virtualization-containers/qemu/tests/tcg/arm/system/semiconsole.c`
- **Purpose**: Functional semihosting console test: read chars from host, echo them, exit when `X` is entered.
- **Important symbols/config**:
  - `__semi_call(type, arg0)` inline asm wrapper using `r0/r1`.
  - Uses `svc 0xab` in Thumb, `svc 0x123456` in ARM mode.
  - `SYS_READC` (`0x7`) for input; output via external `__sys_outc`.
  - `main`: prints prompts via `ml_printf`, loops until `'X'`.
- **Dependencies**:
  - `minilib.h` (`ml_printf`), boot/runtime assembly providing `__sys_outc`.
  - Semihosting-enabled emulator.
  - Correct ISA mode handling (`__thumb__`) for trap immediate.
- **Integration role**: End-to-end validation that semihosting input/output paths work in system-mode tests.
- **Risks**:
  - Blocks waiting for input; unsuitable for unattended runs unless harness feeds input.
  - ABI assumptions in inline asm are minimal; clobber constraints are intentionally narrow for this tiny call shim.
- **Study notes**:
  - Useful example of mode-dependent semihost trap encoding in a single source file.

### `sources/virtualization-containers/qemu/tests/tcg/arm/system/test-armv6m-undef.S`
- **Purpose**: Validates ARMv6-M decoder/exception behavior: specific 32-bit Thumb encodings must HardFault; selected legal 32-bit instructions must execute cleanly.
- **Important symbols/config**:
  - `.cpu cortex-m0`, `.thumb`, custom vector table at address 0.
  - `exc_reset_thumb` entry; `exc_hard_fault_thumb` handler.
  - UNDEFINED instruction cases encoded with `.short` pairs and guarded by `b not_reached`.
  - HardFault handler patches stacked PC (`[sp, 0x18] += 6`) to skip 3-halfword test case.
  - Success/failure via semihosting `SYS_EXIT`; success code uses `0x20026`.
- **Dependencies**:
  - Cortex-M exception stack frame layout (PC at offset `0x18`).
  - Semihosting via `bkpt 0xab`.
  - Emulator launched with semihosting support.
- **Integration role**: Regression test for QEMU TCG ARMv6-M instruction legality and fault-path correctness.
- **Risks**:
  - Assumes fixed instruction/test-case width (3 halfwords); edits to pattern layout can silently invalidate skip logic.
  - Strongly tied to M-profile exception ABI; portability to other profiles is low by design.
- **Study notes**:
  - Nice pattern for negative ISA tests: execute illegal opcode, require fault, auto-resume to next case.

### `sources/virtualization-containers/qemu/tests/tcg/arm/system/test-armv6m-undef.ld`
- **Purpose**: Linker script for the ARMv6-M undefined-instruction test image.
- **Important symbols/config**:
  - `ENTRY(exc_reset_thumb)`.
  - Base address `. = 0x0` so vector table is at required M-profile reset location.
  - Standard section ordering: `.text`, `.data`, `.rodata`, `.bss`.
  - Discards `.ARM.attributes`.
- **Dependencies**:
  - Assembly test expects reset/vector table at low memory.
  - Thumb entry symbol must remain valid (`+1` LSB semantics already handled in assembly symbol).
- **Integration role**: Enforces M-profile boot memory map assumptions for deterministic test startup.
- **Risks**:
  - Any relocation away from `0x0` breaks vector fetch semantics for this test.
- **Study notes**:
  - Minimal script intentionally mirrors microcontroller-like flat map for exception-focused tests.

