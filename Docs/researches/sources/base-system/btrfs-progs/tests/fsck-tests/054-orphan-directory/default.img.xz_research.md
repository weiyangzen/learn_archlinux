# Research: sources/base-system/btrfs-progs/tests/fsck-tests/054-orphan-directory/default.img.xz

## Purpose
Prebuilt test filesystem image fixture used by the fsck test case `054-orphan-directory`. It represents an intentionally inconsistent/edge-state Btrfs filesystem scenario involving orphan directory metadata so `btrfs check` behavior can be validated reproducibly.

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/054-orphan-directory/default.img.xz`
- Size: `1416` bytes
- Type: `XZ compressed data, checksum CRC64`
- Readability: binary/compressed fixture (not human-readable without decompression)

## Important Symbols / Config
- No source symbols (binary artifact).
- Implicit config role: default image consumed by `check_all_images` test harness flow in the sibling `test.sh`.

## Dependencies
- Runtime consumers: Btrfs fsck test harness scripts (`$TEST_TOP/common`, `check_all_images`) and `btrfs check` invocation logic.
- Tooling dependency: an environment that can decompress/handle `.xz` test images and mount/process Btrfs metadata in test routines.

## Integration Role
- Acts as deterministic test input for the specific orphan-directory regression/behavior check.
- Paired directly with `test.sh` in the same directory; the script delegates image discovery/execution to shared harness helpers.

## Risks
- Binary fixture opacity: regressions in intended scenario are hard to inspect without recreating/decompressing and introspecting image contents.
- Fixture drift risk: if regenerated differently from documented kernel modification steps, test intent could subtly change while script remains identical.
- Tight coupling to harness conventions for image naming/location.

## Study Notes
- Sibling script comments describe image generation from a kernel modified to skip parts of orphan cleanup (`btrfs_truncate_inode_items()` and orphan-item removal at evict time), then deleting a directory tree.
- Given small size (1416 bytes compressed), this is likely a minimal crafted metadata test image rather than a general filesystem sample.
