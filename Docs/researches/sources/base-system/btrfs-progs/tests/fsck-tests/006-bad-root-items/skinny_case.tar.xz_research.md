# Research: sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/skinny_case.tar.xz

## Purpose
Binary test fixture archive for the “skinny metadata” variant of fsck test `006-bad-root-items`; exercises the same bad-root-item scenario under a different on-disk metadata format expectation.

## Provenance and metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/skinny_case.tar.xz`
- Size: `26,520` bytes
- Type: `XZ compressed data, checksum CRC64`
- SHA-256: `df4dc0310e8cf2abbd3facd940327d22aaa2f84689e195305660259fa8c29c29`
- Archive member listing: one file `test.img` (tar header reports `2147483648` bytes, mtime `2014-10-17`, owner/group `fdmanana`)

## Important contents/config
- Packed payload path is exactly `test.img`, matching `test.sh` expectations.
- Extracted using `tar --no-same-owner -xJf` in the test harness.

## Dependencies
- Directly referenced by local `test.sh` after the default-case run.
- Indirectly depends on `tests/common` helpers (`check_image`, `run_mustfail_stdout`, `run_check`) and built `btrfs` binary availability (`check_prereq btrfs`).

## Integration role
- Second half of paired regression coverage: verifies fsck behavior against a skinny-format corruption corpus after validating the default-format corpus.
- Reuses `test.img` filename contract so script can run a fixed sequence and clean up deterministically.

## Risks
- Same sparse-image expansion risk (`2 GiB` logical image) despite small compressed artifact.
- Binary fixture is difficult to review semantically in code review; trust is anchored in historical test behavior.
- Any divergence between fixture expectations and evolving `btrfs check` diagnostics can cause fragile test outcomes.

## Study notes
- Larger compressed size versus `default_case.tar.xz` likely reflects data-layout differences rather than script-level behavior differences.
- The paired archives indicate intentional coverage of format-dependent edge handling in fsck repair logic.
