# Research: sources/virtualization-containers/qemu/tests/tcg/tricore/Makefile.softmmu-target

Source group: `group-036978-4936b0549d11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/tricore/Makefile.softmmu-target`

- **Purpose**: Defines how TriCore TCG softmmu test binaries (`*.tst`) are built and how they are launched under QEMU.
- **Important symbols/config**:
  - `TESTS_PATH`, `ASM_TESTS_PATH`, `C_TESTS_PATH`: source layout roots.
  - `LDFLAGS = -T.../link.ld --mcpu=tc162`: forces custom linker script and TriCore CPU target for linking.
  - `ASFLAGS = -mtc162`, `CFLAGS = -mtc162 -c -I$(TESTS_PATH)`: architecture-specific assemble/compile flags.
  - `TESTS += ...`: explicit test manifest (ASM-heavy plus two C tests).
  - `QEMU_OPTS += -M tricore_testboard -cpu tc37x -nographic -kernel`: execution environment for produced test images.
  - `undefine MULTIARCH_TESTS`: disables multiarch system-test path for this target.
- **Build flow**:
  - ASM tests: `.S -> .pS (preprocessed) -> .o -> .asm.tst`.
  - C tests: `%.c -> %.o`, plus `crt0-tc2x.o`, then link to `%.c.tst`.
- **Dependencies**:
  - Toolchain vars (`CC`, `AS`, `LD`) from parent build system.
  - Local linker script `link.ld`.
  - Startup object source `c/crt0-tc2x.S`.
  - Test source files under `asm/` and `c/`.
- **Integration role**: Acts as the TriCore-specific adapter into QEMU’s `tests/tcg` harness by defining artifact names, compile/link recipes, and runtime machine/CPU options.
- **Risks / gotchas**:
  - CPU mismatch possibility: compile/link for `tc162` while QEMU runs `tc37x`; likely intentional compatibility coverage, but could hide ISA-delta issues.
  - Shared `%.o` naming for ASM/C can collide if basenames overlap.
  - Relies on startup/link conventions from `crt0-tc2x.S` and `link.ld`; subtle breakage if either changes.
- **Study notes**:
  - Verify how `.tst` files are discovered/executed in parent `tests/tcg` make logic.
  - Inspect `crt0-tc2x.S` for expectations around linker symbols (`__clear_table`, stack symbols, CSA symbols).

## `sources/virtualization-containers/qemu/tests/tcg/tricore/link.ld`

- **Purpose**: TriCore linker layout for test executables, including RAM mapping, startup metadata, stack/CSA symbols, and section placement.
- **Important symbols/config**:
  - `OUTPUT_FORMAT("elf32-tricore")`, `OUTPUT_ARCH(tricore)`, `ENTRY(_start)`.
  - Memory map:
    - `text_ram` at `0x80000000`, `15K`.
    - `data_ram` at `0xd0000000`, `130K`.
  - Stack defaults (override-capable): `__ISTACK_SIZE` (256), `__USTACK_SIZE` (1K).
  - Context save area config: `__CSA_BEGIN`, `__CSA_SIZE`, `__CSA_END`.
  - `__TESTDEVICE = 0xf0000000` exported as fixed device/MMIO-like address.
- **Section behavior**:
  - `.text` goes to `text_ram`, aligned to 8.
  - `.rodata` goes to `data_ram`, also emits `__clear_table` and `__copy_table` startup tables.
  - `.data` in `data_ram`; computes `__ISTACK`/`__USTACK`.
  - `.bss` in `data_ram` with `BSS_BASE`.
  - Final `ASSERT`s enforce 64-byte alignment for CSA start/size.
- **Dependencies**:
  - Startup code must consume `__clear_table`/`__copy_table` and stack/CSA symbols.
  - Build expects `_start` to exist (from startup object).
- **Integration role**: Defines the runtime contract between linked test images and TriCore startup/runtime code used in QEMU TCG tests.
- **Risks / gotchas**:
  - Tight memory sizes (`15K` text) may fail link as tests grow.
  - `.rodata` in `data_ram` is intentional here but nonstandard; can surprise maintainers.
  - `__USTACK = . + __USTACK_SIZE -768` is non-obvious and potentially fragile if stack-size assumptions change.
  - `LOADADDR(.data)` in copy table may be a no-op if load/run regions are identical; behavior depends on startup implementation.
- **Study notes**:
  - Cross-check `crt0-tc2x.S` for exact interpretation of `__ISTACK`, `__USTACK`, CSA, and copy/clear tables.
  - Confirm how `__TESTDEVICE` is used in tests (likely direct memory-mapped signaling).

