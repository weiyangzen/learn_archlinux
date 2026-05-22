# Group Research Trace: `group-000965-8ce27ed69811`

## Scope Summary
This group contains one manifest item: a binary `.raw.xz` fixture in btrfs-progs fsck test case 027. The produced documentation is a metadata/provenance report plus harness-integration analysis.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/027-bad-extent-inline-ref-type/bad-extent-inline-ref-type.raw.xz_research.md`

## Group Findings
- Artifact is XZ-compressed (`17144 B`) and expands to a `100 MiB` raw image used by fsck tests.
- Local byte-level probe confirms Btrfs superblock signature (`_BHRfS_M`) in decompressed data.
- Case directory has no `test.sh`; execution therefore uses generic fsck pipeline from `tests/fsck-tests.sh` and `tests/common`.
