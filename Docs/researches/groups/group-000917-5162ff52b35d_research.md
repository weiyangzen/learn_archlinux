# Group Research: group-000917-5162ff52b35d

## Group Summary
This group contains one btrfs-progs conversion regression test script focused on large sparse-hole handling during ext4-to-btrfs conversion. The test prepares an ext4 filesystem, creates a sparse file with a 1 GiB hole pattern, unmounts, and runs conversion to ensure the scenario does not fail.

## Per-file Research Docs
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/006-large-hole-extent/test.sh_research.md`

## Coverage Notes
- Manifest files processed: 1/1.
- Binary/unreadable files encountered: 0.
