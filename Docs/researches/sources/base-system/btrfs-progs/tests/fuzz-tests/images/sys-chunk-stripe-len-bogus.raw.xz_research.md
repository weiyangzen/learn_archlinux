# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-stripe-len-bogus.raw.xz

## Purpose
Compressed raw fuzz specimen corresponding to a bogus sys-chunk stripe-length corruption case used in Btrfs regression sweeps.

## Important symbols/config
- File type: `XZ compressed data, checksum CRC64`
- Compressed size: `41440` bytes
- Uncompressed size (from `xz -lv`): `268435456` bytes (`256 MiB`)
- SHA-256: `8deb3622e60ecf972eb71ee2960a7ec70e01afcb3258a67c70aefddde4b5a9dc`
- Companion descriptor: `sys-chunk-stripe-len-bogus.raw.txt`

## Dependencies
- Included in the shared `fuzz-tests/images` directory consumed by fuzz scripts invoking:
  - `btrfs check` variants
  - `btrfs-image`
  - `btrfs inspect-internal dump-tree/dump-super/tree-stats`
  - `btrfs rescue super-recover/chunk-recover/zero-log`
- Depends on `xz` decompression and test framework helpers (`check_all_images`, `run_mayfail`).

## Integration role
Serves as a high-value malformed metadata sample for mapping/chunk arithmetic code paths; it broadens coverage across read-only inspection and mutating rescue operations run on scratch copies.

## Risks
- Potential for expensive processing or hangs if guardrails regress in map/bio path.
- High uncompressed size adds I/O overhead in repeated CI runs.
- Semantic interpretation requires associated `.txt` file and repository conventions.

## Study notes
- Similar size/profile to other 256 MiB crafted images indicates shared generation baseline.
- Historical text indicates this case previously produced a CPU divide exception in kernel mapping logic.
- Best treated as immutable evidence artifact in regression corpus.
