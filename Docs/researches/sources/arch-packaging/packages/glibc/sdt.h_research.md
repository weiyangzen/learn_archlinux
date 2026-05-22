# Research: sources/arch-packaging/packages/glibc/sdt.h

## Purpose
Public-domain SystemTap static probe macro header (`<sys/sdt.h>`) used by user-space code to emit probe nop sites and note metadata.

## Important symbols/config
- Main macro families:
  - `STAP_PROBE`, `STAP_PROBE1`..`STAP_PROBE12`
  - optional variadic `STAP_PROBEV` (`SDT_USE_VARIADIC`)
  - ASM variants `STAP_PROBE_ASM`, `STAP_PROBE_ASM_TEMPLATE`, `STAP_PROBE_ASM_OPERANDS`
  - DTrace-compatible aliases `DTRACE_PROBE*`
- Core internals:
  - `_SDT_ASM_BODY` builds `.note.stapsdt` payload and base marker.
  - `_SDT_ARG*` macros encode argument size/sign/location conventions.
  - arch-specific templates for operand formatting (`powerpc`, `i386`, LP64 address widths).
- Configuration hook:
  - includes `sdt-config.h`; uses `_SDT_ASM_SECTION_AUTOGROUP_SUPPORT` to pick autogroup strategy.

## Dependencies
- Compiler support for inline asm and GNU extensions.
- Assembler/linker semantics for note/comdat sections.
- Consumers: gdb/systemtap/uprobes tooling that decodes emitted metadata.

## Integration role
- Installed by `glibc` package so other libraries (e.g., libstdc++) can expose trace probes without bundling custom probe headers.

## Risks
- Macro complexity and architecture conditionals can produce hard-to-debug compile/link failures.
- Constraint defaults (`STAP_SDT_ARG_CONSTRAINT`) may cause impossible reloads under certain optimization/operand patterns.

## Study notes
- Header comments explain tuning path: simplify probe args or override constraints (e.g., `g`) when compiler rejects default constraints.
