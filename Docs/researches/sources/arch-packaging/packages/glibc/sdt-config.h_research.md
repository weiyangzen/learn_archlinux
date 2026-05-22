# Research: sources/arch-packaging/packages/glibc/sdt-config.h

## Purpose
Configuration header for SystemTap static probe macros (`sys/sdt.h`) indicating assembler feature support.

## Important symbols/config
- Defines `_SDT_ASM_SECTION_AUTOGROUP_SUPPORT 1`.
- Comment states it is generated from `sdt-config.h.in` by configure.

## Dependencies
- Included by `sdt.h` to decide whether to use `?` in `.pushsection` grouping for COMDAT friendliness.

## Integration role
- Controls probe-note section emission strategy and compatibility with C++ COMDAT code.

## Risks
- Wrong value can trigger assembler/linker issues for probe-instrumented code.

## Study notes
- Packaged into `/usr/include/sys/sdt-config.h` by `PKGBUILD`.
