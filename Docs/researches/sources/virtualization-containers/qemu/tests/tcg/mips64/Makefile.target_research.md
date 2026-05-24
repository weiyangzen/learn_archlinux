# Research: sources/virtualization-containers/qemu/tests/tcg/mips64/Makefile.target

Source group: `group-036961-8b657d911d21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips64/Makefile.target`

### Purpose
Build/run wiring for MIPS64 TCG tests in QEMU’s test suite, specifically enabling the `octeon-insns` test and setting target-specific compile/runtime options.

### Important symbols and configuration
- `MIPS64_SRC=$(SRC_PATH)/tests/tcg/mips64`
- `MIPS_OCTEON_SRC=$(SRC_PATH)/tests/tcg/mips/user/isa/octeon`
- `VPATH += $(MIPS64_SRC) $(MIPS_OCTEON_SRC)`
  - Expands Make’s source lookup path to both generic MIPS64 and Octeon ISA test source dirs.
- `MIPS64_TESTS=octeon-insns`
  - Declares the MIPS64 test list for this target file.
- `TESTS += $(MIPS64_TESTS)`
  - Registers the test with the global test set from parent make logic.
- `$(MIPS64_TESTS): CFLAGS+=-mabi=64`
  - Forces 64-bit MIPS ABI for compiling these tests.
- `run-octeon-insns: QEMU_OPTS+=-cpu Octeon68XX`
  - Runtime override: executes this test with an Octeon CPU model.

### Dependencies
- Included from `tests/tcg/Makefile.target` (stated in comments), so it relies on parent variables/rules like `SRC_PATH`, `TESTS`, test build/run templates.
- Depends on source files existing under the two configured directories and on toolchain support for `-mabi=64`.
- Depends on QEMU runtime supporting `-cpu Octeon68XX`.

### Integration role
Acts as a target-specific fragment that injects one MIPS64 ISA-focused test into the broader TCG test harness, with both compile-time ABI tuning and runtime CPU-model selection to validate Octeon instruction behavior.

### Risks / sharp edges
- Hardcoded CPU model (`Octeon68XX`) could break if renamed/removed in QEMU CPU model tables.
- `-mabi=64` assumes compatible compiler/flags for the configured cross-toolchain.
- `VPATH` ordering/overlap could accidentally resolve similarly named files from unexpected directory if duplicates exist.

### Study notes
- Naming pattern suggests default run target expansion (`run-<testname>`) in parent makefiles.
- This file is minimal and declarative: it mainly configures where to find sources and how to compile/run one test, rather than defining explicit build recipes.

