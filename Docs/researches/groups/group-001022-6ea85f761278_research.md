# Group Research Trace: group-001022-6ea85f761278

## Scope summary
This worker pass covered 8 manifest files under `sources/base-system/btrfs-progs/tests/fuzz-tests/images`, consisting of four textual provenance/crash descriptions and four paired `.raw.xz` binary fuzz images.

The set targets malformed Btrfs metadata around:
- superblock `total_bytes`
- sys array `num_stripes`
- sys chunk `stripe_len`
- sys chunk `type`

Integration context was verified locally from:
- `sources/base-system/btrfs-progs/tests/README.md` (crafted/fuzzed image policy)
- `sources/base-system/btrfs-progs/tests/fuzz-tests/001..009-*/test.sh` (all iterate `fuzz-tests/images` with `check_all_images`)

## Per-file docs written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/superblock-total-bytes-0.raw.txt_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/superblock-total-bytes-0.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-array-num-stripes-0.raw.txt_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-array-num-stripes-0.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-stripe-len-bogus.raw.txt_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-stripe-len-bogus.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-type-bogus.raw.txt_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-type-bogus.raw.xz_research.md`

## Notes
- Binary-file reports use local metadata (`file`, `wc -c`, `xz -lv`, `sha256sum`) and repository context, as required.
- Multiple text descriptors include `Fixed by patch:` placeholders without concrete patch IDs; this was captured as a traceability risk in per-file docs.
