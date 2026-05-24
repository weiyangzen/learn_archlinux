# Research: sources/graphics/xserver/hw/xfree86/os-support/linux/int10/vm86/linux_vm86.c

Source group: `group-022401-4487473beea3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/int10/vm86/linux_vm86.c`

**Purpose**
- Linux-specific vm86 execution backend for Xorg `int10` BIOS calls.
- Initializes vm86 CPU state, runs vm86 syscall loop, and emulates selected privileged/IO opcodes when vm86 exits with GP/unknown traps.
- Acts as the bridge between generic `xf86int10` flow and Linux `vm86` kernel interface.

**Important symbols / configuration**
- Compile guards:
  - `#ifdef _VM86_LINUX`: file is active only for Linux vm86 path.
  - `#ifdef HAVE_XORG_CONFIG_H`: optional project config include.
- Global/static:
  - `static struct vm86_struct vm86_s;` shared vm86 register/state storage.
- Setup:
  - `xf86Int10ExecSetup(...)`: assigns `pInt->cpuRegs = &vm86_s`, sets CPU type `CPU_586`, initializes interrupt revector bitmaps to `0xff`.
- Execution core:
  - `xf86ExecX86int10(...)`: `setup_int` -> `int_handler` -> loop `do_vm86` -> `finish_int`.
  - `do_vm86(...)`: calls `vm86_rep`, dispatches on `VM86_TYPE(retval)` (`VM86_UNKNOWN`, `VM86_INTx`, `VM86_SIGNAL`, etc.).
- Fault emulation:
  - `vm86_GP_fault(...)`: decodes prefixes (`0x66`, `0x67`, segment overrides, `rep`) and emulates IN/OUT/INS/OUTS instruction family plus error handling paths.
- Syscall wrapper:
  - `vm86_rep(...)`: inline asm `int $0x80`, syscall number `113` (`vm86old`-style ABI), with PIC/non-PIC variants and errno normalization.

**Dependencies**
- Internal Xorg int10 stack:
  - `xf86int10.h`, `int10Defines.h`, macros like `X86_*`, `MEM_RB`, `SEG_ADR`, `SEG_EADR`.
  - Helpers: `setup_int`, `finish_int`, `int_handler`, `dump_registers`, `dump_code`, `stack_trace`.
- Port IO helpers:
  - `x_inb/x_inw/x_inl`, `x_outb/x_outw/x_outl`, `port_rep_*`.
- Logging/error infra:
  - `xf86DrvMsg`, `DebugF`.
- Linux ABI assumption:
  - direct `int 0x80` syscall convention, register constraints, `vm86_struct` layout.

**Integration role**
- This file is the Linux backend implementation of executing BIOS real-mode interrupts for graphics initialization paths.
- It plugs into higher-level `xf86Int10` logic by providing:
  - state initialization (`xf86Int10ExecSetup`)
  - actual vm86 stepping/execution (`xf86ExecX86int10` + `do_vm86`)
  - fallback/emulation for trapped instructions (`vm86_GP_fault`).

**Risks / limitations**
- Uses legacy syscall ABI (`int 0x80`, hardcoded syscall `113`), tightly coupled to older x86 Linux behavior.
- Several explicit warnings in code:
  - no SI/DI wrapping checks in string IO ops (`ins*`/`outs*`).
  - limited prefix/register-width handling assumptions in real mode.
- Global static `vm86_s` suggests non-reentrant/shared state behavior.
- On unknown traps/opcodes, flow is fail-stop with error logs and abort of continuation.
- `VM86_SIGNAL` is intentionally ignored/continued due to historical signal noise; could mask meaningful signal-driven issues.

**Study notes**
- Start from call chain: `xf86ExecX86int10` -> `do_vm86` -> `vm86_rep` / `vm86_GP_fault`.
- Trace how `X86_IP/EIP`, segment overrides, and `rep` count (`LWECX`) are advanced/reset during emulation.
- Compare with non-Linux or non-vm86 int10 backends to understand portability boundaries and fallback strategies.
- Verify where `vm86_struct` and `VM86_*` macros are defined to confirm ABI expectations and return-code interpretation.

