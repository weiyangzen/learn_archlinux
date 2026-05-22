# Group Research Trace: group-001003-151379e606ba

## Scope
- Worker slot: `11`
- Repository: `learn_archlinux`
- Manifest files processed in order:
  1. `sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename/default.img.xz`
  2. `sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename/test.sh`

## Group Summary
- This group captures one fsck regression test case in `btrfs-progs` focused on duplicate filename corruption detection.
- `test.sh` defines expected behavior (`btrfs check` must fail), while `default.img.xz` supplies the crafted filesystem fixture that should trigger that failure.
- Coverage strength: deterministic and focused on exit-status behavior; weaker on verifying detailed diagnostic output semantics.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename/default.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename/test.sh_research.md`
