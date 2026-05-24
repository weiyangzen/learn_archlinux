# Research: sources/virtualization-containers/qemu/tests/tcg/i386/system/kernel.ld

Source group: `group-036925-c051fdfa5de7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/qemu/tests/tcg/i386/system/boot.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/i386/system/boot.S)

- **Purpose**
  - Minimal 32-bit system-mode bootstrap for QEMU TCG i386 tests.
  - Provides a Multiboot header, sets up execution environment, calls `main`, then exits/powers off QEMU.

- **Important symbols/configuration**
  - `multiboot_st`: Multiboot magic/flags/checksum plus load/entry fields wired to linker symbols (`__load_st`, `__load_en`, `__bss_en`, `_start`).
  - `_start`: Initializes stack (`stack_end`), loads GDT/segment registers, builds IDT gate layout, loads IDTR, calls `main`.
  - IDT table `idt_00`..`idt_1F`: 32 entries (CPU exceptions range), each 8 bytes.
  - `gdt`/`gdtr`: GDT descriptor and two flat segments (`0x8` code, `0x10` data).
  - `__sys_outc`: debug output via `out %al,$0xE9` (QEMU debug console port).
  - Exit/poweroff I/O: `0xF4` (`isa-debug-exit`) and `0x604` + `0x2000` (QEMU ACPI poweroff).
  - `stack`: 64 KiB static BSS stack.

- **Dependencies**
  - External `main` symbol (from C/test code).
  - Linker-provided symbols from `kernel.ld`.
  - Multiboot-capable loader environment.
  - QEMU-specific I/O devices/ports for debug and termination behavior.

- **Integration role**
  - Acts as the low-level runtime shim for system tests: deterministic boot, optional debug chars, deterministic guest termination signaling.

- **Risks**
  - IDT handlers are zero-initialized in this file; any taken exception would jump to null unless another object patches entries.
  - Hardcoded ports (`0xE9`, `0xF4`, `0x604`) are environment-specific.
  - GDT/GDTR layout is compact/non-obvious; easy to break during refactors.
  - Exit check uses `AL` (`test %al,%al`), so only low 8 bits of return code control debug-exit path.

- **Study notes**
  - IDT “fixup” converts packed handler dword form into legacy 32-bit gate layout in-place.
  - `lidt 2(%esp)` uses a stack-crafted 6-byte pseudo-descriptor (limit/base) trick.
  - No interrupt controller/paging setup: intentionally minimal test harness, not a general kernel boot path.

## FILE: [sources/virtualization-containers/qemu/tests/tcg/i386/system/kernel.ld](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/i386/system/kernel.ld)

- **Purpose**
  - Defines a simple flat kernel image layout for the i386 system tests.

- **Important symbols/configuration**
  - Base address: `. = 0x100000` (link/load at 1 MiB).
  - Section order: `.head` then `.text`, then `.rodata`, `.data`, `.bss`.
  - Exported symbols:
    - `__load_st`: start of loadable image (at `.text` start, including `.head`).
    - `__load_en`: end of `.data` (end of non-BSS loaded bytes).
    - `__bss_en`: end of `.bss`.

- **Dependencies**
  - Consumed directly by `boot.S` Multiboot header fields.
  - Relies on object files placing bootstrap header in `.head`.

- **Integration role**
  - Ensures bootstrap header and code are contiguous/early in image and provides boundaries used during early boot metadata.

- **Risks**
  - No explicit alignment policy per output section beyond defaults; layout may vary with input object alignment.
  - No explicit handling for extra metadata sections (`.eh_frame`, etc.), which could affect image size/content if present.
  - No `__bss_st` symbol; zeroing strategy must not require it (or must infer start another way).

- **Study notes**
  - This script models “loadable bytes” as `.text + .rodata + .data`; `.bss` is excluded from load range and tracked separately by `__bss_en`.
  - Keeping `.head` first in `.text` is critical for boot header discoverability.

