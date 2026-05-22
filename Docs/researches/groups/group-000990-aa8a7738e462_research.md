# Group Research: group-000990-aa8a7738e462

## Scope Summary
This group covers one fsck regression test directory in `btrfs-progs`:
- A compressed binary fixture (`default.img.xz`) representing corruption input.
- A shell harness script (`test.sh`) that asserts `btrfs check` fails on that input.

Together they implement a targeted regression for invalid metadata backref level detection.

## Cross-File Integration
- `test.sh` delegates discovery and extraction to shared `tests/common` helpers (`check_all_images`, `extract_image`) and provides a custom `check_image` policy.
- `default.img.xz` is the only discovered fixture for this case; it is decompressed/restored and then validated by `btrfs check` expected-failure logic.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/default.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/test.sh_research.md`
