# Research: sources/virtualization-containers/qemu/tests/qtest/migration/aarch64/a-b-kernel.h

Source group: `group-036902-cfe0874269db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qtest/migration/aarch64/Makefile`
- **Purpose**: Builds a tiny AArch64 test kernel blob from assembly and converts it into a C header (`a-b-kernel.h`) for inclusion in QEMU migration qtests.
- **Important symbols/config**:
  - `CROSS_PREFIX` allows selecting cross-toolchain (`aarch64-linux-gnu-` style).
  - Build chain: `a-b-kernel.S` -> `aarch64.elf` -> `aarch64.kernel` -> `a-b-kernel.h`.
  - `-nostdlib` and `--build-id=none` keep ELF minimal/deterministic.
  - `xxd -i` emits C array; `sed '/.*int.*/d'` removes generated length integer.
- **Dependencies**:
  - External tools: `gcc`, `objcopy`, `xxd`, `sed`, `make`.
  - Requires AArch64-capable cross tools via `CROSS_PREFIX`.
- **Integration role**: Produces embedded binary payload used by migration tests; header is committed/generated artifact consumed by C test code.
- **Risks**:
  - Toolchain mismatch or missing `CROSS_PREFIX` breaks reproducibility/build.
  - `sed` pattern is brittle if `xxd -i` output format changes.
  - Generated header can drift from source assembly if not regenerated.
- **Study notes**:
  - Comments indicate expected workflow: edit assembly, rebuild header, submit both changes.
  - Check where `aarch64_kernel[]` is included to map full test path.

### `sources/virtualization-containers/qemu/tests/qtest/migration/aarch64/a-b-kernel.S`
- **Purpose**: Minimal bare-metal guest payload for migration testing; continuously mutates a test memory range and emits UART markers (`'A'`, `'B'`).
- **Important symbols/config**:
  - Includes `../bootfile.h` for constants like `ARM_TEST_MEM_START`, `ARM_TEST_MEM_END`, `TEST_MEM_PAGE_SIZE`, `ARM_MACH_VIRT_UART`.
  - `_start` entry disables EL1 MMU (`sctlr_el1` bit 0 clear), then loops forever.
  - Memory behavior:
    - Initial pass zeroes first byte of each page in test range.
    - Main loop increments first byte per page.
    - `dc civac, x4` enforces cache clean/invalidate visibility with MMU off.
  - UART behavior:
    - Writes `'A'` once at start.
    - Writes `'B'` every 32 outer-loop iterations (`w5 & 0x1f == 0`).
- **Dependencies**:
  - AArch64 ISA and system registers/instructions.
  - QEMU `virt`-style memory map assumptions from `bootfile.h`.
- **Integration role**: Provides deterministic guest-side memory churn + low-rate progress signal, likely for host-side migration verification/dirty-page behavior checks.
- **Risks**:
  - Highly platform-address dependent; wrong constants can fault/hang silently.
  - Relies on PC-relative/relative branching constraints noted in file header.
  - Cache maintenance semantics are architecture-specific; behavior may differ on non-QEMU targets.
- **Study notes**:
  - Counter-throttled `'B'` output reduces UART spam while proving forward progress.
  - Good place to inspect when debugging migration test flakiness tied to dirty tracking/visibility.

### `sources/virtualization-containers/qemu/tests/qtest/migration/aarch64/a-b-kernel.h`
- **Purpose**: Auto-generated C embedding of assembled kernel bytes (`unsigned char aarch64_kernel[]`).
- **Important symbols/config**:
  - Exposes only byte array; length integer intentionally removed during generation.
  - Header comment documents regeneration procedure and patch-submission expectation.
- **Dependencies**:
  - Generated from `a-b-kernel.S` via Makefile pipeline; not hand-authored.
- **Integration role**: Source-of-truth binary payload consumed directly by test code at compile time.
- **Risks**:
  - Manual edits are unsafe and will be overwritten.
  - Binary/source divergence possible if assembly changes without regenerating this file.
- **Study notes**:
  - Treat as derived artifact in reviews; prioritize semantic review on `.S`, structural consistency check on `.h`.

