# Research: sources/base-system/btrfs-progs/tests/fsck-tests/004-no-dir-index/default_case.img

## Purpose
Binary fixture image for fsck case `004-no-dir-index`. It is consumed by generic fsck test logic to validate `btrfs check`/repair behavior against a crafted corruption scenario (missing directory index per case name).

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/004-no-dir-index/default_case.img`
- Size: `4096 bytes`
- Type: regular file
- `file(1)` identification: `data` (no high-level container signature recognized)
- Neighboring context:
  - Same directory contains `.lowmem_repairable` beacon
  - Directory is enumerated by `tests/fsck-tests.sh` as a Type-1 image-only case (no `test.sh` present)

## Binary Characteristics (Local Inspection)
- Non-text payload with high entropy regions and repeated compressed-looking segments.
- Hex inspection shows multiple `0x78 0xDA` markers, consistent with zlib-compressed blocks embedded in the fixture.
- `strings` output is sparse and non-semantic, reinforcing that this is machine-generated test data rather than human-authored config.

## Dependencies
- Test runner: `sources/base-system/btrfs-progs/tests/fsck-tests.sh`
- Common helpers: `sources/base-system/btrfs-progs/tests/common` and local override rules in `common.local`
- Runtime tooling/prereqs in runner: `btrfs`, `btrfs-image`, `btrfs-corrupt-block`, `btrfstune`, supported kernel features

## Integration Role
Acts as deterministic input for the generic fsck image-check workflow. Because this case directory lacks a custom `test.sh`, harness logic treats this `.img` as the authoritative scenario payload and runs standardized validation/repair routines on it.

## Risks
- Fixture bit-rot or accidental regeneration can change expected fsck outcomes without obvious textual diffs.
- Binary diffs are hard to review; provenance should be tracked carefully in commits.
- Small file size (`4 KiB`) means even one-byte changes can materially alter parser behavior and expected repair paths.

## Study Notes
- This artifact should be treated as immutable unless intentionally rebaselining the test.
- If behavior changes are observed, compare byte-level diffs and rerun fsck tests with and without lowmem mode to isolate whether failure is fixture-driven or harness-flag-driven.
