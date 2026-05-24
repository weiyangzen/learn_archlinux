# Research: sources/gaming/wine/libs/compiler-rt/LICENSE.TXT

Source group: `group-020029-f40fce719da6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/compiler-rt/LICENSE.TXT`

### Purpose
Defines licensing terms for the bundled `compiler_rt` code used in this Wine tree.

### Important Symbols / Configuration
- Dual-license statement: users may choose **University of Illinois/NCSA BSD-like** or **MIT** terms.
- Contributor condition: contributions are accepted for use under both licenses.
- Third-party notice clause: code under LLVM may include separate per-directory `LICENSE.TXT` files.

### Dependencies
- References `CREDITS.TXT` for contributor attribution.
- Interacts with any third-party subcomponents that carry their own local license files.

### Integration Role
- Legal compliance anchor for distributing `libcompiler-rt` sources/binaries with Wine.
- Sets redistribution conditions (copyright retention, disclaimer carry-through, non-endorsement).

### Risks
- Compliance risk if binary/source redistributions omit required notices/disclaimers.
- Branding/legal risk if LLVM/UIUC names are used for endorsement.
- Audit risk if third-party subdirectory licenses are not tracked alongside this top-level file.

### Study Notes
- Treat this as a “license selector + global disclaimer” document, not a full inventory.
- For packaging/release work, verify inclusion of:
  - this license text,
  - copyright notice,
  - any nested third-party license files.

---

## FILE: `sources/gaming/wine/libs/compiler-rt/Makefile.in`

### Purpose
Build recipe for Wine’s static runtime helper archive: `libcompiler-rt.a`.

### Important Symbols / Configuration
- `STATICLIB = libcompiler-rt.a`
- `SOURCES = ...` lists architecture-specific and generic builtin implementations:
  - Stack probing: `chkstk*.S` for `aarch64`, `i386`, `x86_64`
  - ARM EABI division/mod helpers (`aeabi_*`, `divmodsi4.S`, `udivmodsi4.S`)
  - Integer division/modulo helpers across widths (`div*`, `udiv*`, `umod*`, `divmod*`)
  - Bit ops (`ctzdi2.c`, `popcount*.c`)
  - TLS/runtime helpers (`emutls.c`, `mingw_fixfloat.c`)
  - Int/float conversion builtins (`fix*`, `float*`)
- `INSTALL_DEV = $(STATICLIB)` marks this archive for developer installation.

### Dependencies
- Depends on Wine’s build system consuming `Makefile.in` variables/rules.
- Source set depends on assembler and C toolchain support across listed architectures.
- Implicit ABI/compiler expectations from compiler-rt builtin naming conventions.

### Integration Role
- Provides low-level compiler runtime routines that generated code may require when target/toolchain lacks native implementations.
- Acts as a portability layer for arithmetic, stack probing, and conversion helpers in Wine builds.

### Risks
- Arch portability risk: missing/wrong assembly paths can break specific targets.
- ABI correctness risk: builtin signatures/behavior must match compiler expectations exactly.
- Maintenance risk: static source list can drift from upstream compiler-rt changes.
- Link-time risk: duplicate/conflicting builtin definitions with other runtime libraries.

### Study Notes
- This file is a curated subset, not full upstream compiler-rt.
- Good follow-up is symbol-level mapping: which builtins are actually referenced per target triplet and whether any are dead/duplicated.

