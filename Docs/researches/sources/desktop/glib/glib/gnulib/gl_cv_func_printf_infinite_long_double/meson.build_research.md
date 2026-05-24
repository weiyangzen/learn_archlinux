# Research: sources/desktop/glib/glib/gnulib/gl_cv_func_printf_infinite_long_double/meson.build

Source group: `group-009873-0ae7134d82dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gnulib/gl_cv_func_printf_infinite_long_double/meson.build`

### Purpose
Meson feature-probe that determines `gl_cv_func_printf_infinite_long_double`: whether `printf`-family formatting of `long double` (`%Lf/%Le/%Lg`) correctly handles `+inf`, `-inf`, and `NaN` (plus optional non-IEEE edge encodings) without crashes or malformed output.

### Important symbols and configuration
- `gl_printf_safe` (user-controlled): enables extra strict checks for unsafe/non-IEEE 80-bit `long double` bit patterns.
- `check_print_safe`: C snippet appended conditionally; tests quiet/signaling/pseudo NaNs, pseudo-infinity/zero, unnormalized, pseudo-denormal values.
- `printf_infinite_long_double_test`: runtime C test program.
  - `strisnan(...)`: accepts `nan` and `nan(...)` forms, optional leading `-`.
  - `nocrash_init()`: expected helper to prevent hard-failure environments from aborting probe runs.
- Gate: only runs if `gl_cv_func_printf_long_double` is true.
- Result variable: `gl_cv_func_printf_infinite_long_double`.

### Dependencies
- Meson runtime probe APIs: `cc.run(...)`, `meson.can_run_host_binaries()`.
- Compiler/system introspection: `cc.get_id()`, `host_machine.cpu_family()`, `host_system`.
- C headers/functions: `<float.h>`, `<stdio.h>`, `<string.h>`, `sprintf`, `strcmp`, `memcmp`, `strlen`.
- Predefined macros expected in test context: `HAVE_SAME_LONG_DOUBLE_AS_DOUBLE`, `WORDS_BIGENDIAN`, architecture macros (`__x86_64__`, `__i386__`, etc.).

### Integration role
This file feeds gnulib/GLib portability decisions for formatted floating output. Downstream build logic can enable workarounds/replacements when native libc `%L[feg]` behavior is unreliable, especially in cross-platform or cross-compile scenarios.

### Risks and quirks
- Cross-compiling path uses hardcoded OS/arch heuristics; may be stale for modern libc/toolchain combinations.
- One branch sets `gl_cv_func_printf_infinite = false` (HP-UX old versions) instead of the `_long_double` variable; likely typo/legacy mismatch that can mis-propagate result.
- Test only accepts lowercase `inf/infinity` and `nan` spellings; libc variants with uppercase or localized forms could fail probe.
- `nocrash_init()` is assumed available from surrounding gnulib probe harness; isolated reuse would fail.
- 80-bit representation tests depend on exact layout assumptions and macro correctness (`WORDS_BIGENDIAN`, `HAVE_SAME_LONG_DOUBLE_AS_DOUBLE`).

### Study notes
- This is a direct Meson-port of classic Autoconf gnulib probes: runtime-first check, heuristic fallback when binaries cannot run.
- The `gl_printf_safe` branch is about safety against exotic `long double` encodings, not just normal IEEE `inf/nan`.
- If auditing portability issues, compare this probe’s guess matrix with current libc behavior on musl, modern FreeBSD, MinGW/UCRT, and clang-cl/MSVC combos.

