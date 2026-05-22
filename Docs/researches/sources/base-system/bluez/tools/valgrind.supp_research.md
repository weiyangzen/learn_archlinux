# Research: sources/base-system/bluez/tools/valgrind.supp

## Purpose
Defines Valgrind suppression rules for known/accepted memory-report noise encountered when running BlueZ tools/tests.

## Important Symbols / Config
- Suppression entries with tool/type filters and stack-pattern match blocks.
- Rule granularity tuned to specific library/runtime call paths.
- Small file footprint indicates focused suppression scope rather than broad masking.

## Dependencies
- Valgrind Memcheck execution of BlueZ binaries/tests.
- Stable enough symbol/backtrace patterns to keep suppressions effective.

## Integration Role
- Improves signal-to-noise ratio in memory diagnostics during CI and local debugging.
- Prevents recurring third-party/runtime artifacts from obscuring actionable defects.

## Risks
- Over-broad suppressions can hide real leaks/regressions.
- Symbol/backtrace drift across toolchain versions can stale suppressions.
- Lack of ownership/provenance comments can make cleanup difficult.

## Study Notes
- Periodically retest suppressions with latest toolchain and prune obsolete entries.
- Tie each suppression to an issue/reference if possible.
- Keep rules as narrow as possible (specific stacks/objects).
