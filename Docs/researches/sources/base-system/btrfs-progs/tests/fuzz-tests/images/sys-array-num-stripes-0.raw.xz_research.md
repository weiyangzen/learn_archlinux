# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-array-num-stripes-0.raw.xz

## Purpose
Compressed raw fuzz image representing an invalid Btrfs sys array chunk (`num_stripes = 0`) for mount/check-path regression testing.

## Important symbols/config
- File type: `XZ compressed data, checksum CRC64`
- Compressed size: `8364` bytes
- Uncompressed size (from `xz -lv`): `16777216` bytes (`16 MiB`)
- SHA-256: `322ee57d77e6ab200771666dd867e9e08083dffd2217edafb673b840f274400c`
- Paired narrative file: `sys-array-num-stripes-0.raw.txt`

## Dependencies
- Executed through fuzz test harness scripts using `check_all_images` and `run_mayfail` over multiple btrfs subcommands.
- Requires decompression support (`xz`) and btrfs-progs test runtime.
- Semantically tied to sys array validation logic in both kernel and btrfs-progs.

## Integration role
Acts as a compact corpus entry focused on sys-array parsing edge cases; included automatically in broad fuzz smoke suites (`btrfs check`, `inspect-internal`, and rescue flows) to ensure invalid stripe cardinality does not crash tooling.

## Risks
- Binary payload is not self-describing without companion `.txt` context.
- If only userspace is fixed and kernel behavior diverges (or vice versa), test outcomes may vary by environment.
- Small compressed file can conceal nontrivial logical corruption due to sparse expansion.

## Study notes
- Smaller than other 256 MiB cases, suggesting a reduced test image baseline while still exercising critical metadata path.
- Historical note indicates this was severe enough to panic mount in affected kernels.
- Keep paired text and binary synchronized in naming/location to preserve interpretability.
