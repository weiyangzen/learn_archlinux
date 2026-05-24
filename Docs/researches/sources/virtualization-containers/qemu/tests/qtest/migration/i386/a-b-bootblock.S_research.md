# Research: sources/virtualization-containers/qemu/tests/qtest/migration/i386/a-b-bootblock.S

Source group: `group-036903-aeae1d8c5d40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/migration/i386/Makefile`

**Purpose**
- Builds a generated C header (`a-b-bootblock.h`) from 32-bit x86 boot assembly for migration qtests.
- Encodes the boot sector bytes and exports symbol addresses as `#define`s for test-side memory pokes/lookups.

**Important symbols/configuration**
- `CROSS_PREFIX` lets callers choose toolchain (`gcc`, `objcopy`) for cross-builds.
- Build chain:
  - `a-b-bootblock.S` -> `x86.o` (`-m32 -march=i486 -I..`)
  - `x86.o` -> raw binary `x86.boot`
  - `x86.boot` -> 512-byte sector image `x86.bootsect` via `dd bs=256 count=2 skip=124`
  - `x86.bootsect` + `nm x86.o` -> `a-b-bootblock.h`
- `xxd -i` emits C array; `sed '/.*int.*/d'` drops length declaration line; `nm|awk` emits `SYM_*` macros.

**Dependencies**
- Host tools: `make`, `xxd`, `sed`, `nm`, `awk`, `dd`, `mv`, `rm`.
- Toolchain binaries from prefix (or host defaults): `gcc`, `objcopy`.
- Depends on layout assumptions in the assembled object and boot image.

**Integration role**
- Produces the checked-in/generated artifact consumed by migration tests that boot a tiny guest payload and inspect/update its symbols.

**Risks**
- Fragile extraction (`skip=124`) assumes a specific object/binary layout.
- Missing multilib/cross 32-bit support can break `-m32`.
- `sed` deletion by pattern `int` is heuristic and tool-output dependent.

**Study notes**
- Regeneration workflow is deterministic and intentionally simple; review `a-b-bootblock.h` diffs alongside `.S` changes.
- Symbol macros are key for external test harness control (`suspend_me`, loop labels, memory bounds).

---

## FILE: `sources/virtualization-containers/qemu/tests/qtest/migration/i386/a-b-bootblock.S`

**Purpose**
- Minimal bootable x86 payload used by migration testing: enters protected mode, repeatedly touches pages in a memory range, emits serial heartbeat (`'A'` then periodic `'B'`), optionally triggers ACPI suspend-to-RAM once.

**Important symbols/configuration**
- Includes `../bootfile.h` for `X86_TEST_MEM_START` / `X86_TEST_MEM_END`.
- Key constants:
  - Serial port `0x3f8`
  - ACPI control ports/values (`ACPI_PORT_SMI_CMD=0xb2`, `ACPI_PM_BASE=0x600`, `SLEEP` bits)
  - `suspended` flag at `X86_TEST_MEM_START + 4` (outside page-first-byte write loop intent)
- Control symbols exported by `nm`: `start`, `pre_zero`, `do_zero`, `mainloop`, `innerloop`, `suspend_me`, `gdt`, `gdtdesc`.
- Boot signature at `.org 0x7dfe` (`0x55 0xAA`).

**Dependencies**
- GNU assembler via `gcc -c` in 32-bit mode.
- Hardware/virtual platform behavior assumptions:
  - BIOS loads sector at `0x7c00`
  - Port I/O available (serial + ACPI)
  - Reset/reboot semantics after suspend wakeup.

**Integration role**
- Serves as deterministic guest workload for migration tests: pagewise memory mutation supports dirtying/checkpoint behavior; serial output gives coarse progress/liveness; `suspend_me` allows harness-driven suspend path testing.

**Risks**
- Tight coupling to PC-compatible platform details (A20 gate, fixed ACPI base/ports).
- Writes first byte per 4K page only; may miss patterns needed by other migration edge cases.
- No real resume-state restoration; wakeup restarts from reset path by design.
- Assumes memory range and `suspended` slot are valid/mapped for the guest config.

**Study notes**
- Execution phases are clear: real mode setup -> protected mode jump -> pre-zero pass -> endless dirty loop -> optional suspend.
- `suspend_me` is the main external control hook; `suspended` prevents repeated suspend cycles.

---

## FILE: `sources/virtualization-containers/qemu/tests/qtest/migration/i386/a-b-bootblock.h`

**Purpose**
- Generated header embedding boot sector bytes (`x86_bootsect[]`) and resolved symbol addresses (`SYM_*`) for C-side migration tests.

**Important symbols/configuration**
- Data blob includes full 512-byte boot sector image (ends with `0x55, 0xaa`).
- Exposed address macros (examples):
  - `SYM_start`, `SYM_mainloop`, `SYM_innerloop`, `SYM_suspend_me`
  - Memory bounds: `SYM_TEST_MEM_START`, `SYM_TEST_MEM_END`
- Header comment documents regeneration contract: edit `.S`, run make in migration test directory, submit both source and generated diffs.

**Dependencies**
- Must stay in sync with `a-b-bootblock.S` and the Makefile generation pipeline.
- Consumed by qtest C code that injects/patches/monitors guest payload via these symbols.

**Integration role**
- Bridge artifact between low-level assembly payload and high-level automated migration tests.

**Risks**
- Staleness risk if `.S` changes without regenerating header.
- Hardcoded numeric symbol addresses can drift with assembler/layout/toolchain changes.
- Large byte array diff noise can hide meaningful semantic changes during review.

**Study notes**
- Treat as derived output; review for:
  - Symbol address shifts that impact harness pokes.
  - Correct boot signature and expected entry/loop label positions.
- Prefer reasoning from `.S`; use `.h` for integration and address verification.

