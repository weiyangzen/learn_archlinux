# Research: sources/base-system/bluez/acinclude.m4

## Purpose
Custom autoconf macro library for compiler capability probing and BlueZ compile/link flag composition.

## Important symbols/config
- Probe macros: `AC_PROG_CC_PIE`, `AC_PROG_CC_ASAN`, `AC_PROG_CC_LSAN`, `AC_PROG_CC_UBSAN`.
- `COMPILER_FLAGS` macro adds strict warnings and GLib deprecation bounds- `COMPILER_FLAGS` macro adds strict warnings and GLib deprecation bounds- `COMPILER_FLAGS` macro adds strict warnings and GLib deprec include optional `_FORTIFY_SOURCE=3`, `-ffunction-sections`, and linker `--gc-sections`.

## Dependencies
- Depends on autoconf m4 processing and libc/toolchain capabilities.
- Output variables (`WARNING_CFLAGS`, `MISC_CFLAGS`, `MISC_LDFLAGS`) are consumed by `Makefile.am`.

## Integration role
Central feature-to-compiler flag translation layer for configure-time build profiles.

## Risks
- Compiler/linker compatibility varies across platforms; probes are critical but can still miss edge cases.
- Aggressive maintainer warnings can break builds with newer toolchains.

## Study notes
Important for diagnosing why configure toggles produce particular CFLAGS/LDFLAGS.
