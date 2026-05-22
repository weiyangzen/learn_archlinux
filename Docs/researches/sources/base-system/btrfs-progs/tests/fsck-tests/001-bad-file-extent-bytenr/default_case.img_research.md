# Research: sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr/default_case.img

## Purpose
Binary fixture for fsck test case `001-bad-file-extent-bytenr`. It is one of the crafted `.img` inputs consumed by the generic fsck test flow to exercise `btrfs check` behavior on a corrupted file-extent bytenr scenario.

## Important Symbols / Config
- Filename convention: `default_case.img` (auto-discovered by the fsck test harness).
- Test category semantics from `fsck-tests.sh`: directories without `test.sh` are treated as image-only cases and run via the generic routine (`btrfs check --repair` plus check pass).
- Lowmem behavior gated by sibling `.lowmem_repairable` marker in this same directory.

## Dependencies
- `sources/base-system/btrfs-progs/tests/fsck-tests.sh` (directory scan and generic image execution)
- `sources/base-system/btrfs-progs/tests/common.local` (argument override and lowmem repair gating)
- `sources/base-system/btrfs-progs/tests/README.md` (test-mode contract for lowmem repair markers)

## Integration Role
Acts as the sole corrupted image payload in this case directory. The harness picks it up automatically during fsck-tests traversal and validates repair/check behavior against this deterministic 4 KiB input.

## Risks
- Binary corruption or regeneration drift can change expected fsck diagnostics and produce hard-to-trace regressions.
- No adjacent `test.sh` means expectations are implicit in the generic harness; intent is encoded mainly by directory name and fixture bytes.
- Small custom binary fixtures are opaque to review unless accompanied by provenance notes.

## Study Notes
- File metadata: regular file, size `4096` bytes, mode `-rw-r--r--`.
- Type probe: `file` reports generic `data` (no higher-level signature recognized).
- Full hex read performed over entire 0x0000-0x0FFF range.
- Byte layout observations:
  - Structured non-zero header region near `0x0000-0x006F`.
  - Long sparse/zero sections.
  - Multiple compressed-looking blocks starting around `0x0400` (e.g., `78 DA ...` zlib-like signatures).
  - Tail section returns mostly to zero-filled padding with a few non-zero control bytes.
