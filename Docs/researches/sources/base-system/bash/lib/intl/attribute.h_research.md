# Research: sources/base-system/bash/lib/intl/attribute.h
- Purpose: Public macro layer mapping gnulib private attribute macros to stable names.
- Important symbols/config: Defines many wrappers (`DEPRECATED`, `ATTRIBUTE_FORMAT`, `ATTRIBUTE_NONNULL`, `NODISCARD`, `ATTRIBUTE_COLD`, `ATTRIBUTE_PACKED`, etc.) onto `_GL_ATTRIBUTE_*`.
- Dependencies: Expects `_GL_ATTRIBUTE_*` family from gnulib attribute infrastructure.
- Integration role: Normalizes compiler attributes across C/C++ and toolchains for diagnostics/optimization intent.
- Risks: If backing `_GL_ATTRIBUTE_*` macros are absent/mismatched, these aliases lose effect or miscompile.
- Study notes: This file is policy/abstraction, not implementation; follow includes to find actual compiler-conditional definitions.
