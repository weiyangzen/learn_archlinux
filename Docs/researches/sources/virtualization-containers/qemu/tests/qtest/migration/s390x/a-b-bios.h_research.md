# Research: sources/virtualization-containers/qemu/tests/qtest/migration/s390x/a-b-bios.h

Source group: `group-036905-1fd94dc64069`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/migration/s390x/Makefile`

- **Purpose**: Builds a tiny freestanding s390x guest payload (`s390x.elf`) and converts it into a C header blob (`a-b-bios.h`) for qtest migration scenarios.
- **Important symbols/configuration**:
  - `CROSS_PREFIX` allows cross-toolchain selection (e.g. `s390x-linux-gnu-`).
  - `fwdir=$(SRC_PATH)/pc-bios/s390-ccw` pulls startup assembly (`start.S`) from firmware tree.
  - `CFLAGS` intentionally disable hosted/runtime features (`-ffreestanding`, `-nostdlib`, no stack protector/unwind tables, PIE, soft-float, `-march=z900`).
  - Linker flag `-Wl,-zcommon-page-size=16` minimizes ELF padding size.
  - `a-b-bios.h` generation uses `xxd -i` and strips the generated `int ...` length line via `sed`.
- **Dependencies**:
  - Cross `gcc` and `strip`, plus `xxd`, `sed`.
  - `pc-bios/s390-ccw/start.S`.
  - Input source `a-b-bios.c`.
- **Integration role**: Produces an embedded ELF byte array consumed by migration qtests; this avoids external runtime artifact loading during test execution.
- **Risks**:
  - Toolchain/version drift changes blob bytes, causing noisy diffs.
  - If `SRC_PATH`/`fwdir` is wrong, build fails or startup ABI may mismatch.
  - Header generation pipeline is fragile to format/tool output changes.
- **Study notes**:
  - This is a deterministic artifact pipeline; when source changes, regenerate header in the same environment.
  - Check where `s390x_elf` is referenced in migration qtests to understand load path.

## `sources/virtualization-containers/qemu/tests/qtest/migration/s390x/a-b-bios.c`

- **Purpose**: Minimal s390 guest program that creates continuous dirty-page traffic and emits console markers (`A`, then repeated `B`) for migration behavior testing.
- **Important symbols/configuration**:
  - Address range: `START_ADDRESS = 1 MiB`, `END_ADDRESS = 100 MiB`.
  - `_sccb[4096]` and `stack[0x8000]` page-aligned buffers.
  - `consume_sclp_int()` weak hook (default no-op).
  - `sclp_service_call()` issues SCLP `servc` via inline asm and uses `__pa(_sccb)`.
  - `sclp_setup()` configures event masks for ASCII console output.
  - `putc()` sends one-byte SCLP ASCII event.
  - `main()` zeroes each page first, then infinite loop increments one byte per 4K page and prints `B`.
- **Dependencies**:
  - `sclp.h` types/constants/macros (`WriteEventMask`, `WriteEventData`, `SCLP_*`, likely `__pa`).
  - Startup/runtime context from `pc-bios/s390-ccw/start.S`.
  - Freestanding build assumptions (no libc).
- **Integration role**: Acts as synthetic guest workload for migration tests, ensuring ongoing page dirties and lightweight liveness signal on console.
- **Risks**:
  - Hardcoded physical range assumes RAM layout compatibility; could collide with reserved/invalid regions in altered setups.
  - Infinite dirtying loop can impact test runtime/perf stability.
  - Weak interrupt-consume hook may hide interrupt-handling issues in some environments.
- **Study notes**:
  - The two-phase pattern (zero first, then increment) is deliberate for deterministic initial content before migration churn.
  - Console markers are useful to correlate guest progress with migration phases in test logs.

## `sources/virtualization-containers/qemu/tests/qtest/migration/s390x/a-b-bios.h`

- **Purpose**: Auto-generated C header embedding the built s390x ELF image as `unsigned char s390x_elf[]`.
- **Important symbols/configuration**:
  - Primary exported artifact: `s390x_elf` byte array.
  - Header comment states regeneration workflow from `tests/qtest/migration/s390x` via `make`.
- **Dependencies**:
  - Generated from `s390x.elf` (which itself is built from `a-b-bios.c` + `start.S`).
  - Consumed by migration test code that injects/loads this guest image.
- **Integration role**: Bridges build-time guest binary into host-side C test sources, enabling in-repo self-contained migration tests.
- **Risks**:
  - Large generated blob is high-churn and merge-conflict-prone.
  - Manual edits are unsafe; source-of-truth is the C/assembly inputs and build pipeline.
  - Byte-level diffs may come from toolchain/build-env changes rather than logic changes.
- **Study notes**:
  - Treat this as a derived artifact; review semantic changes in `a-b-bios.c`/build flags first, then validate regenerated blob.
  - If diffs appear unexpected, compare toolchain identity and flags before assuming behavior regression.

