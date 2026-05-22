# Group Research: group-000984-64ea246f2838

## Group Summary
This group covers one fsck regression test case in `btrfs-progs` for overlapping checksum-item corruption. The pair consists of:
- a crafted compressed filesystem image fixture (`overlap_csum_item.img.xz`), and
- a small harness-driven shell test (`test.sh`) that asserts `btrfs check` must fail.

Together they verify negative-path integrity checking in the csum tree validation path.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/overlap_csum_item.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/test.sh_research.md`

## Notable Cross-File Observations
- `test.sh` is intentionally minimal and delegates iteration plus assertions to shared test harness helpers.
- The binary fixture is small (4 KiB uncompressed) and purpose-built for deterministic failure behavior.
- Coverage focus is binary pass/fail of `btrfs check`; message-level validation is not enforced in this case.
