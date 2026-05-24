# Research: sources/base-system/glibc/sysdeps/mach/i386/syscall.S

Source group: `group-002807-b0656d373959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/i386/Implies`

- **Purpose:** Declares that the `mach/i386` sysdeps layer inherits additional implementation files from `mach/x86`.
- **Important symbols/configuration:** Single entry `mach/x86`; this is a sysdeps resolution directive, not executable code.
- **Dependencies:** Depends on glibc’s sysdeps directory-selection mechanism during configure/build.
- **Integration role:** Ensures i386 Mach builds reuse shared x86 Mach code instead of duplicating per-arch files.
- **Risks:** If `mach/x86` layout or assumptions change, `mach/i386` can silently pick up incompatible behavior at build time.
- **Study notes:** Follow-up should inspect `sysdeps/mach/x86/*` to see exactly which low-level syscall/ABI helpers are inherited.

## `sources/base-system/glibc/sysdeps/mach/i386/syscall.S`

- **Purpose:** Implements the i386 Mach variant of libc’s `syscall` entry point in assembly.
- **Important symbols/configuration:** Uses `ENTRY(syscall)`/`END(syscall)` from `sysdep.h`; pops return address and syscall number, places syscall number in `%eax`, performs a far call via raw bytes (`lcall $7,$0` encoding), then restores stack shape by pushing a dummy `0` as the consumed syscall-number slot.
- **Dependencies:** Relies on `sysdep.h` macro definitions, i386 cdecl stack convention, and Mach/x86 kernel call-gate ABI (`selector 7`, offset `0` as encoded).
- **Integration role:** Bridges high-level `syscall(...)` API to the Mach i386 kernel transition path, handling argument/stack adaptation so callers remain ABI-compatible.
- **Risks:** Hardcoded gate selector and raw opcode are fragile and architecture/toolchain-specific; stack/register choreography is easy to break and would cause subtle ABI corruption; 32-bit only.
- **Study notes:** Validate against adjacent Mach/x86 syscall conventions and historical GNU Mach docs for call-gate semantics; compare with other glibc arch `syscall.S` files to understand what is Mach-specific vs generic ABI maintenance.

