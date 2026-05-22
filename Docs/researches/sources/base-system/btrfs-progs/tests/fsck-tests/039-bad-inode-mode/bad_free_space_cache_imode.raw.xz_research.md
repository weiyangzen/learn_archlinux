# Research: sources/base-system/btrfs-progs/tests/fsck-tests/039-bad-inode-mode/bad_free_space_cache_imode.raw.xz

## Purpose
Compressed raw Btrfs filesystem image used as a crafted corruption fixture in fsck test `039-bad-inode-mode`. It targets inode mode corruption associated with free-space-cache context (per filename semantics).

## Important Symbols / Config
- Artifact name: `bad_free_space_cache_imode.raw.xz`
- Harness interpretation (from `tests/common:extract_image`):
  - `.raw.xz` is decompressed with `xz --decompress --keep --force`
  - decompressed `.raw` is renamed to `.raw.restored`
  - `.raw.restored` is passed to `check_image`.
- `check_image` flow:
  - expect initial `btrfs check` failure (`run_mustfail_stdout`)
  - run `btrfs check --repair --force`
  - require follow-up `btrfs check` success.

## Dependencies
- Runtime tools: `xz`, `btrfs` CLI from build (`$TOP/btrfs`)
- Harness functions in `sources/base-system/btrfs-progs/tests/common`
- Test enumeration in `sources/base-system/btrfs-progs/tests/fsck-tests.sh` (`Type 1` directory without `test.sh`)
- Lowmem gating signal from sibling `.lowmem_repairable`

## Integration Role
One of the two images auto-discovered by `check_all_images()` in this directory. It provides a full raw filesystem corpus for corruption detection + repair validation in default and optionally lowmem-repair test runs.

## Risks
- Large uncompressed footprint (1 GiB) can stress CI I/O and temporary storage.
- Fixture brittleness: checker output/repair behavior may drift across btrfs-progs versions, causing non-deterministic pass/fail.
- Corruption intent is encoded only by filename; no local `description.txt` in this directory.

## Study Notes (Binary Metadata / Provenance)
- On-disk size: 159,128 bytes
- File type: `XZ compressed data, checksum CRC64`
- XZ uncompressed size: 1,073,741,824 bytes (1024 MiB)
- Decompressed stream probe: recognized as Btrfs filesystem (`sectorsize 4096`, `nodesize 16384`, `leafsize 16384`, `1 device`)
- SHA-256: `c52977a47ae7fd680366a1af2917858afc8970e62011e36f50b78c257d69ec04`
