# Research: sources/base-system/bash/config.h.in

## Purpose
Primary autoconf template for Bash runtime configuration header (`config.h`), declaring feature switches, system probes, type fallbacks, library/header/function availability, and including policy overlays.

## Important symbols/config
- Top-level feature switches (compile-time capabilities):
  - `JOB_CONTROL`, `ALIAS`, `BRACE_EXPANSION`, `READLINE`, `HISTORY`, `PROGRAMMABLE_COMPLETION`, `PROCESS_SUBSTITUTION`, `EXTENDED_GLOB`, `COND_COMMAND`, `DPAREN_ARITHMETIC`, `ARRAY_VARS`, etc.
- Derived-feature relationships included in template (e.g., `BRACE_COMPLETION` if brace expansion + readline).
- Type/ABI fallback declarations:
  - `off_t`, `pid_t`, `intmax_t`, `uintptr_t`, `size_t`, etc.
  - size probes (`SIZEOF_*`).
- Extensive function/header/library detection macros (`HAVE_*`, `HAVE_DECL_*`, brokenness flags).
- Platform/behavior flags:
  - endianness, stack direction, signal model, libc extensions, kernel/devfs traits.
- Includes:
  - `#include "config-top.h"` before probe additions finalization.
  - `#include "config-bot.h"` as trailing fixup phase.

## Dependencies
- Consumed by autoconf/autoheader pipeline; generated `config.h` is included broadly across Bash codebase.

## Integration role
- Single most important compile-time contract for conditional compilation across Bash.
- Serves as upstream data source for both policy header (`config-top.h`) and post-processing corrections (`config-bot.h`).

## Risks
- Macro sprawl creates high cognitive load; wrong assumption about one `HAVE_*` flag can misdiagnose runtime behavior.
- Build reproducibility and portability depend heavily on accurate configure probe results.
- Inconsistent macro use across translation units can lead to silent ABI/behavior drift.

## Study notes
- Debug workflow for feature presence should follow order:
  1. `config.h` generated value,
  2. `config-top.h` intended default,
  3. `config-bot.h` possible unset/override.
- Treat this template as schema, not runtime truth; real values are in generated `config.h` per build.
