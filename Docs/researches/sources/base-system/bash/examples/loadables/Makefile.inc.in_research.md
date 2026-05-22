# Research: sources/base-system/bash/examples/loadables/Makefile.inc.in

## Purpose
Reusable makefile fragment installed with Bash loadables to help external developers compile custom builtins with matching flags.

## Important Symbols/Config
- Captures `@...@` configure substitutions for compilers, flags, include paths, and shared-object linker settings.
- Minimal include path set points at installed Bash headers: `-I$(headersdir) -I$(headersdir)/include -I$(headersdir)/builtins`.

## Dependencies
- Generated from configure-time values; consumed by user makefiles (for example via `include .../Makefile.inc`).

## Integration Role
Bridges core Bash build configuration into downstream module projects.

## Risks
- Stale installed fragment can mismatch upgraded Bash ABI or toolchain settings.
- Assumes installed headers are complete for module build scenarios.

## Study Notes
Treat this as the supported starting point for out-of-tree loadable builds instead of reverse-engineering `Makefile.in`.
