# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref_only.img

## Purpose
Binary fsck fixture for the narrower "shared data ref only" case. Designed to isolate data-ref-only behavior during backreference validation.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref_only.img`
- Size: 7,168 bytes
- File type: generic `data`
- SHA-256: `dafd124d7e55b56a7beb5110eca270afcefa02cf10dbfeced899e02d2e7593a8`
- Header probe: starts `8b 66 95 72 e2 25 5c bd ...`; no stable printable strings extracted.

## Important Symbols / Config
- Semantic key is in filename: `shared_data_ref_only`.
- `.img` extension routes through `btrfs-image -r` restoration in harness.

## Dependencies
- Picked up by `check_all_images` discovery in `tests/common`.
- Restored via `extract_image()` and then validated by `btrfs check` from `test.sh`.

## Integration Role
Provides a targeted counterpart to `shared_data_ref.img`, enabling finer-grained regression detection when shared-data references exist without other mixed ref forms.

## Risks
- Meaning is implicit (filename + harness), not introspectable from raw bytes.
- Fixture drift can silently change expected fsck behavior unless hash-validated.

## Study Notes
- Slightly larger than `shared_data_ref.img`, likely carrying additional metadata records for the "only" variant boundary case.
