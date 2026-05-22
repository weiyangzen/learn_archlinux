# Group Research Trace: group-000938-39c695f906b1

## Scope
Manifest contains 1 source file under btrfs-progs convert-tests. The file was read fully and documented.

## Group Summary
- Theme: regression coverage for `btrfs-convert` symlink edge-case handling.
- Focused behavior: preserving a 4095-byte symlink target across ext4->Btrfs conversion and ensuring resulting inode remains readable via `readlink`.
- Test style: harness-driven integration test requiring root-assisted device setup and ext4 tooling.

## Per-file Research Docs
- `sources/base-system/btrfs-progs/tests/convert-tests/027-large-symbolic-link/test.sh`  
  Output: `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/027-large-symbolic-link/test.sh_research.md`
