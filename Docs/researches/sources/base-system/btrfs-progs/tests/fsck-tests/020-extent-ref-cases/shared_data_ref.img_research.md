# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref.img

## Purpose
Binary fsck fixture for the "shared data ref" backreference scenario. Used to verify `btrfs check` handling of shared data extent references.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/shared_data_ref.img`
- Size: 5,120 bytes
- File type: generic `data` (not recognized by `file` as a standard standalone FS image)
- SHA-256: `7df02c42bf652eb2486100510060cbe54a595f6c577ef24fa08bf4bdc97bfd95`
- Header probe: begins with bytes `8b 66 95 72 e2 25 5c bd ...`; no useful printable strings.

## Important Symbols / Config
- Naming conveys test intent: `shared_data_ref`.
- Suffix `.img` means `extract_image()` will restore it through `btrfs-image -r` into `.img.restored` before checking.

## Dependencies
- Enumerated by `check_all_images` (`*.img` glob).
- Requires `btrfs-image` restore path in `tests/common` to produce a checkable restored image.
- Checked through `run_check "$TOP/btrfs" check` in `test.sh`.

## Integration Role
Acts as a compact metadump-style input targeting data-backref paths, complementing block-ref fixtures in the same test directory.

## Risks
- Binary internals are not self-describing; accidental edits are hard to detect without checksums.
- If `btrfs-image` restore behavior changes, this fixture may fail independently of fsck logic.

## Study Notes
- Closely paired with `shared_data_ref_only.img`; both share similar binary header style but differ in size/content.
