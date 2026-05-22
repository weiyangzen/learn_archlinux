# Group Research Trace: group-001054-523e4c29e0c2

## Scope
Processed manifest for worker slot `6` in repository `learn_archlinux`.

Manifest files (in order):
1. `sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/bad_item_ptr.raw.xz` (binary, 21964 bytes)
2. `sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/test.sh` (text, 353 bytes)

## Group Summary
This group captures one focused btrfs-progs misc regression case (`032-bad-item-ptr`):
- A crafted compressed raw filesystem image fixture encodes severe metadata corruption.
- The test script overrides harness `check_image` behavior to assert two properties:
  - `btrfs inspect-internal dump-tree` must not crash.
  - `btrfs check` must fail, confirming corruption detection.

The pair jointly provides crash-resilience regression coverage tied to historical issue `#128`.

## Per-File Research Docs Written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/bad_item_ptr.raw.xz_research.md`
2. `Docs/researches/sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/test.sh_research.md`

## Notes
- Binary fixture report includes local metadata, type, compression stats, and SHA-256 provenance.
- No files outside `Docs/researches` were modified.
