# Research: sources/virtualization-containers/qemu/tests/multiboot/aout_kludge.out

Source group: `group-036866-4897a4fc5fa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/virtualization-containers/qemu/tests/multiboot/Makefile
- Purpose: Builds 32-bit freestanding Multiboot test kernels and 9 generated `aout_kludge_*.bin` variants.
- Important symbols/config: `CCFLAGS` disables host-runtime assumptions (`-nostdinc`, `-fno-builtin`, `-fno-stack-protector`), linker scripts via `link.ld`, `LDFLAGS_ELF` vs `LDFLAGS_BIN`, `SCENARIO` macro drives assembly variants.
- Dependencies: `gcc`, `ld`, `libgcc` path discovery, `link.ld`, source `.c`/`.S` files.
- Integration role: Produces artifacts consumed by `run_test.sh` test matrix (`mmap`, `modules`, `aout_kludge`).
- Risks/study notes: Toolchain must support 32-bit output; `LIBS=$(print-libgcc-file-name)` is host/toolchain-sensitive and may fail on minimal systems without multilib.

## sources/virtualization-containers/qemu/tests/multiboot/aout_kludge.S
- Purpose: Synthetic Multiboot kernel image with intentionally varied a.out kludge header values to validate loader bounds/overflow checks.
- Important symbols/config: `MB_MAGIC`, `MB_FLAGS=0x10000` (a.out kludge), scenario-specific header fields (`header_addr/load_addr/load_end_addr/bss_end_addr/entry_addr`), `LAST_BYTE_VALUE`, labels `_start`, `code_end`, `last_byte`, `data_end`.
- Dependencies: Assembled multiple times with `-DSCENARIO=n`; linked by `link.ld`; executed under QEMU with debug-exit I/O port `0xf4`.
- Integration role: Negative/edge-case regression coverage, including explicit CVE-2018-7550 case (`SCENARIO==8`).
- Risks/study notes: Behavior is highly layout-sensitive; `.space 8192` and symbol-relative values are part of the test contract and easy to break with “cleanup” edits.

## sources/virtualization-containers/qemu/tests/multiboot/aout_kludge.out
- Purpose: Golden output for `aout_kludge` suite comparison.
- Important symbols/config: Captures expected per-scenario QEMU diagnostics (`invalid load_addr`, `invalid load_end_addr`, `invalid header_addr`, `invalid bss_end_addr`, `kernel does not fit in address space`).
- Dependencies: `run_test.sh` writes `test.log` then `diff`s against this file.
- Integration role: Defines pass/fail oracle for loader error-path behavior.
- Risks/study notes: String-level coupling to QEMU error text; upstream message wording changes can cause false test failures.

## sources/virtualization-containers/qemu/tests/multiboot/libc.c
- Purpose: Tiny freestanding runtime helpers (`memcpy`, minimal `printf`) for test kernels.
- Important symbols/config: Port `0xe9` debug output path (`print_char`), base conversion in `print_num`, limited format support (`%x/%p/%d/%i/%u/%o/%s/%%`, optional `#`, `l/ll`).
- Dependencies: `libc.h` integer/va_list/io definitions; QEMU debug console device configured in runner.
- Integration role: Shared output and memory helper used by `mmap.c` and `modules.c`.
- Risks/study notes: No width/precision/signed formatting correctness guarantees; `%d/%i` treated via unsigned extraction; acceptable for controlled test prints but not general-purpose.

## sources/virtualization-containers/qemu/tests/multiboot/libc.h
- Purpose: Self-contained freestanding header replacing libc/stdarg/stdint pieces.
- Important symbols/config: Fixed-width typedefs, `uintptr_t` as `uint32_t`, builtin varargs macros, inline `outb`.
- Dependencies: GCC/Clang builtin varargs and inline asm support.
- Integration role: Common ABI/type foundation for all C test files.
- Risks/study notes: 32-bit assumptions are deliberate; reusing in 64-bit test code without changes would be incorrect.

## sources/virtualization-containers/qemu/tests/multiboot/link.ld
- Purpose: Places kernel at physical/virtual `0x100000` with deterministic section layout.
- Important symbols/config: `ENTRY(_start)`, `.text` includes `*(multiboot)` first, 4K alignment for `.data/.rodata/.bss`.
- Dependencies: Used by all link steps in Makefile.
- Integration role: Ensures Multiboot header visibility and predictable addresses used by a.out kludge scenarios.
- Risks/study notes: Header ordering in `.text` is essential for bootloader discovery; section/alignment changes can silently invalidate tests.

## sources/virtualization-containers/qemu/tests/multiboot/mmap.c
- Purpose: Validates and prints Multiboot memory map (`e820`) provided by QEMU.
- Important symbols/config: Iterates variable-sized entries using `entry_addr += entry->size + 4`, prints lower/upper memory and map bounds.
- Dependencies: `multiboot.h` struct layout fidelity, `printf` from local libc.
- Integration role: Functional check that QEMU exports sane `mb_info` and `mmap` fields across RAM sizes.
- Risks/study notes: Assumes trusted `mmap_length` and entry sizes; malformed data could walk out of bounds (acceptable in controlled test harness).

## sources/virtualization-containers/qemu/tests/multiboot/mmap.out
- Purpose: Golden output for `mmap` test cases with default and explicit `-m` memory sizes.
- Important symbols/config: Captures expected region segmentation changes at `1.1M`, `2G`, `4G`, `8G`.
- Dependencies: Compared by `run_test.sh`.
- Integration role: Regression lock for QEMU Multiboot memory-map generation and address calculations.
- Risks/study notes: Environment/version-coupled to exact map presentation; small platform-model changes may require fixture updates.

## sources/virtualization-containers/qemu/tests/multiboot/module.txt
- Purpose: Static payload used as Multiboot module/initrd content.
- Important symbols/config: Single-line text with trailing newline (consumer strips newline for display).
- Dependencies: Passed via `-initrd` in runner.
- Integration role: Data fixture for module list parsing and module-content copying checks in `modules.c`.
- Risks/study notes: Content length participates in expected byte counts (`56 bytes` in output); edits require `.out` updates.

## sources/virtualization-containers/qemu/tests/multiboot/modules.c
- Purpose: Validates module table population and module string handling from Multiboot info.
- Important symbols/config: Reads `mods_count/mods_addr`, iterates `struct mb_module`, computes `size=mod_end-mod_start`, copies payload into local buffer for print.
- Dependencies: `multiboot.h`, local `memcpy`/`printf`, module data loaded by QEMU.
- Integration role: Exercises zero, single, and comma/argument-heavy initrd syntax from runner.
- Risks/study notes: Assumes module has at least 1 byte (`buf[size-1]='\0'`); safe under provided fixtures but fragile for empty module edge case.

## sources/virtualization-containers/qemu/tests/multiboot/modules.out
- Purpose: Golden output for module-related scenarios.
- Important symbols/config: Expected formatting for module descriptors, argument parsing behavior, and multi-module ordering.
- Dependencies: `run_test.sh` `diff` gate.
- Integration role: Oracle for QEMU `-initrd` parsing and Multiboot module metadata correctness.
- Risks/study notes: Includes absolute-looking addresses (`102000`, `103000`...) that may be sensitive to loader/layout changes.

## sources/virtualization-containers/qemu/tests/multiboot/multiboot.h
- Purpose: Local definitions of Multiboot v1-relevant structures consumed by tests.
- Important symbols/config: Packed `mb_info`, `mb_module`, `mb_mmap_entry` with exact field widths/order.
- Dependencies: `libc.h` primitive types.
- Integration role: Contract layer between bootloader-provided memory and C test logic.
- Risks/study notes: `__attribute__((packed))` is critical; any ABI drift will corrupt parsed values and produce misleading test failures.

## sources/virtualization-containers/qemu/tests/multiboot/run_test.sh
- Purpose: End-to-end harness that builds artifacts, runs QEMU scenarios, collects output, validates exit semantics, and diffs against golden files.
- Important symbols/config: `QEMU` override path, debug console to `test.out` via `isa-debugcon`, exit signaling via `isa-debug-exit` on port `0xf4`, per-suite functions `mmap/modules/aout_kludge`.
- Dependencies: Built artifacts from `make all`, matching `.out` fixtures, functional QEMU binary.
- Integration role: Primary regression executor for this multiboot test directory.
- Risks/study notes: Exact text diffing is brittle; exit-code decoding assumes debug-exit behavior (`ret & 1` then shift) and may fail if QEMU invocation semantics change.

## sources/virtualization-containers/qemu/tests/multiboot/start.S
- Purpose: Common Multiboot entry stub for C-based tests (`mmap`, `modules`).
- Important symbols/config: Multiboot header (`MB_FLAGS=0`), stack setup with static `.bss` space, calling convention (`push %ebx` mbi then `%eax` magic), debug-exit to `0xf4`.
- Dependencies: `test_main` symbol provided by linked C file; linker entry from `link.ld`.
- Integration role: Bridges bootloader handoff into freestanding C test logic and returns result as process-like exit status.
- Risks/study notes: Argument order is deliberate for C prototype `test_main(uint32_t magic, struct mb_info *mbi)`; stack/ABI mistakes here invalidate all C tests.

