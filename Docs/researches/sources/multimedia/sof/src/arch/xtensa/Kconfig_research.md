# Research: sources/multimedia/sof/src/arch/xtensa/Kconfig

Source group: `group-025723-e582eeea7a4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/arch/xtensa/Kconfig`

### Purpose
Defines Xtensa-architecture-specific build configuration for SOF, currently exposing a single architecture flag related to secondary-core ROM/reset behavior.

### Important Symbols / Configuration
- `config NO_SECONDARY_CORE_ROM`
  - Type: `bool`
  - Default: `n`
  - Intent from help text: signals whether secondary cores lack ROM and therefore require an alternate reset vector path.
  - The wording suggests the option controls startup/reset handling for multi-core Xtensa targets.

### Dependencies
- Implicitly depends on Linux-style `Kconfig` infrastructure used by the SOF build/config system.
- No explicit `depends on`/`select` clauses in this snippet.
- Functional dependency likely exists in downstream startup/boot code that checks this symbol, but not visible in this file.

### Integration Role
- Acts as an architecture-level feature gate.
- Provides a compile-time switch likely consumed by Xtensa boot/reset code, linker/startup paths, or platform-specific init logic for secondary cores.

### Risks / Edge Cases
- Help text is grammatically ambiguous (`have rom ... needed if not`), which may cause misconfiguration.
- Default `n` could be wrong for platforms where secondary cores truly lack ROM, potentially causing incorrect reset-vector behavior.
- No visible constraints (e.g., multi-core-only guard), so misuse is possible unless enforced elsewhere.

### Study Notes
- Next step to complete understanding: locate references to `NO_SECONDARY_CORE_ROM` in code (`#ifdef`/Kconfig conditionals) to confirm exact reset-vector behavior.
- Validate whether platform Kconfig fragments override this default for affected Xtensa SoCs.

