# Research: sources/base-system/util-linux/tests/ts/lsmem/dumps/s390-zvm-6g.tar.bz2

Source group: `group-009470-4d75b3c2d033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/util-linux/tests/ts/lsmem/dumps/s390-zvm-6g.tar.bz2](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/lsmem/dumps/s390-zvm-6g.tar.bz2)
- **Purpose**: Bzip2-compressed tar fixture containing a captured `/sys/devices/system/memory` tree for an s390 z/VM-like system, used by `lsmem` regression tests via `--sysroot`.
- **Important symbols/configuration**:
  - Archive root: `s390-zvm-6g/`.
  - Global knobs: `block_size_bytes=10000000` (hex), `auto_online_blocks=offline`.
  - Memory blocks: `memory0..memory23` (24 contiguous blocks).
  - State distribution: `19 online`, `5 offline`.
  - Removable distribution: `19 => 1`, `5 => 0`.
  - `valid_zones` includes mixed strings (`DMA`, `Normal`, `Movable`, and combinations like `DMA Normal`).
  - `node0` entries are symlinks (`../../node/node0`), not regular files.
- **Dependencies**:
  - Consumed by test harness [`tests/ts/lsmem/lsmem`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/lsmem/lsmem) which extracts `*.tar.bz2` with `tar`/`bzip2` and runs `lsmem --sysroot`.
- **Integration role**:
  - Provides non-x86 coverage with offline blocks and heterogeneous zones, exercising split/output/json/raw paths in the harness.
- **Risks**:
  - Snapshot age (archive timestamps from 2016) may not reflect current kernel sysfs behavior.
  - Symlink handling can vary by extraction/runtime environment.
  - Zone token ordering/combinations may make output-format tests fragile.
- **Study notes**:
  - Compare behavior against x86 fixture to isolate arch-specific parsing assumptions in `lsmem`.
  - Useful for validating handling of offline memory and nonuniform zone labeling.

### FILE: [sources/base-system/util-linux/tests/ts/lsmem/dumps/x86_64-16g.tar.bz2](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/lsmem/dumps/x86_64-16g.tar.bz2)
- **Purpose**: Larger x86_64 sysfs memory snapshot fixture for `lsmem` regression coverage under `--sysroot`.
- **Important symbols/configuration**:
  - Archive root: `x86_64-16g/`.
  - Global knobs: `block_size_bytes=8000000` (hex), `auto_online_blocks=online`.
  - Memory blocks: 128 total, spanning `memory0..memory135` with a hole at `24..31`.
  - State distribution: all `128 online`.
  - Removable distribution: `53 => 1`, `75 => 0`.
  - `valid_zones`: mostly `Normal` (103), plus `DMA32` (23) and `none` (2).
  - Per-block `power/` includes extra runtime files (`runtime_active_kids`, `runtime_enabled`, `runtime_usage`, `async`) beyond the s390 fixture.
  - `node0` entries are symlinks.
- **Dependencies**:
  - Same `lsmem` test harness path and extraction flow as above; generated from `/sys` style capture process in [`tests/ts/lsmem/mk-input.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/lsmem/mk-input.sh).
- **Integration role**:
  - Main high-cardinality fixture for formatting/splitting/json/raw output paths and for testing sparse block index handling.
- **Risks**:
  - Sparse index hole (`24..31`) can expose or hide range-merging bugs depending on expected behavior.
  - Old snapshot may diverge from modern sysfs conventions.
  - Large fixture can mask subtle regressions if assertions are mostly snapshot-based.
- **Study notes**:
  - Good baseline for testing contiguous-range rendering logic and zone reporting (`Normal` vs `DMA32` vs `none`).
  - Cross-check with s390 fixture to ensure parser does not overfit one sysfs shape.

