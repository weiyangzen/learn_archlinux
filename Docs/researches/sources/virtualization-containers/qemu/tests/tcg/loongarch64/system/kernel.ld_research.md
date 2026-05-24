# Research: sources/virtualization-containers/qemu/tests/tcg/loongarch64/system/kernel.ld

Source group: `group-036927-83b2c4e58ef0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/loongarch64/system/boot.S`

- **Purpose**
  - Minimal bare-metal LoongArch64 boot/runtime shim for QEMU TCG system tests.
  - Provides startup entry (`_start`), poweroff path (`_exit`), and a UART-like output routine (`__sys_outc`).

- **Important symbols / configuration**
  - `_start`: initializes `sp` to `stack_end` (64 KiB static stack in `.data`), then branches to `main`.
  - `_exit`: writes byte `0x34` to MMIO address `0x100e001c` (commented as QEMU ACPI poweroff), then idles/loops forever.
  - `__sys_outc`: polling transmit routine with timeout (`t1 = 1,000,000`), checks status bit `0x20` at `0x1fe001e5`, writes byte to `0x1fe001e0`.
  - Local stack object:
    - `stack: .space 65536`
    - `stack_end` label used as top-of-stack.

- **Dependencies**
  - Includes `regdef.h` for register aliases (`sp`, `ra`, `t0`, `a0`, etc.).
  - Assumes external `main` symbol exists and follows expected calling convention.
  - Assumes specific Loongson/QEMU MMIO map for poweroff and serial output.
  - Relies on LoongArch ISA instructions/macros (`la.local`, `jirl`, `idle`, etc.) and assembler support.

- **Integration role**
  - Acts as test harness glue between linker image entry and C test logic.
  - Supplies minimal platform services required by tests: boot stack, shutdown, character output.

- **Risks**
  - Hard-coded MMIO addresses are platform/emulator-specific; non-portable and fragile across machine models.
  - No exception handling/relocation/runtime init; only suitable for tightly controlled test images.
  - Stack is fixed-size static buffer with no guard; overflow is silent.
  - `__sys_outc` timeout behavior still falls through to write path, so it may write even if ready bit never appears.

- **Study notes**
  - Good example of smallest viable system bootstrap for architecture bring-up tests.
  - `_exit` loop pattern indicates tests expect deterministic “poweroff request then halt” behavior, not return-to-firmware.

---

### `sources/virtualization-containers/qemu/tests/tcg/loongarch64/system/kernel.ld`

- **Purpose**
  - Linker script for a standalone LoongArch test kernel/image, defining fixed load/layout and exported section boundary symbols.

- **Important symbols / configuration**
  - `ENTRY(_start)` sets image entrypoint.
  - Base load address: `. = 0x200000` (comment references Linux kernel legacy start).
  - Section ordering:
    - `.text`, `.rodata`
    - align to `8192`
    - `.got`, `.data` (including `*(.sdata)`), `.bss`
  - Exported markers: `_text`, `_etext`, `_data`, `_edata`, `_end`.

- **Dependencies**
  - Requires `_start` symbol from assembly startup (`boot.S`).
  - Consumed by linker during image build; section symbols may be referenced by runtime/test code.

- **Integration role**
  - Enforces deterministic memory map for QEMU system tests.
  - Ensures code/data placement and alignment expected by minimal boot/runtime code.

- **Risks**
  - Fixed physical/virtual address and alignments may break on alternate machine configs.
  - No explicit handling for init arrays, TLS, or complex runtime sections; intentional minimalism may exclude future needs.
  - `.bss` inclusion does not imply zeroing routine exists at runtime unless done elsewhere.

- **Study notes**
  - The 8 KiB alignment before data likely reflects page/segment expectations in this test environment.
  - Presence of `.got` suggests toolchain may emit GOT even for mostly static test binaries.

---

### `sources/virtualization-containers/qemu/tests/tcg/loongarch64/system/regdef.h`

- **Purpose**
  - Register and ELF symbol-type macro definitions for LoongArch assembly sources in this test subtree.

- **Important symbols / configuration**
  - ABI-style aliases:
    - `zero`, `ra`, `sp`, `a0..a7`, `t0..t8`, `fp`, `s0..s8`.
  - Raw aliases:
    - `gr0..gr31` for direct register-number naming.
  - ELF type constants:
    - `STT_NOTYPE` .. `STT_TLS`.
  - `ASM_NL` defined as `;` for asm macro formatting convenience.

- **Dependencies**
  - Included by assembly files like `boot.S`.
  - Depends on LoongArch register naming syntax (`$rN`) supported by assembler.

- **Integration role**
  - Provides shared naming conventions and portability layer across local asm files.
  - Reduces magic register numbers and aligns code with calling-convention intent.

- **Risks**
  - If toolchain ABI conventions differ, aliases could mislead or conflict with external code expectations.
  - Dual aliasing (`v0/a0` both `$r4`, `v1/a1` both `$r5`) is intentional but can confuse readers if not ABI-aware.

- **Study notes**
  - This header is a foundational readability aid; understanding it is prerequisite for tracing control/data flow in `boot.S`.
  - Reserved comment on `$r21` hints at convention awareness even in minimal test code.

