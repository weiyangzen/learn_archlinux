# Research: sources/base-system/exfatprogs/tests/bad_first_clu/exfat.img.tar.xz

Source group: `group-002034-50c8f1bf075f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/exfatprogs/tests/bad_first_clu/exfat.img.tar.xz`

- **Primary purpose**: Binary corruption fixture for `exfatprogs` fsck tests; the directory name strongly indicates it targets a “bad first cluster” file-entry condition.
- **Observed contents**: XZ-compressed tarball containing one file `exfat.img` (5,242,880 bytes uncompressed, 3,232 bytes compressed).
- **Important symbols/configuration around this fixture**:
  - Test discovery/extraction is handled by [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh:21) and [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh:42).
  - Repair mode runs with `FSCK_OPTS="-y -s"` in [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh:8).
  - Corruption detection gate is output-based (`grep "ERROR:\|corrupted"`) in [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh:61).
  - The likely validator path is first-cluster checking in [fsck.c](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/fsck.c:124), especially `ER_FILE_FIRST_CLUS` handling in [fsck.c](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/fsck.c:127).
- **Dependencies**:
  - Runtime tools: `tar`/`xz` (for fixture extraction), `fsck.exfat` (test target), optional `losetup` when loop devices are requested by harness.
  - Code dependency: fsck cluster-chain logic (`check_clus_chain`) and exFAT cluster validity helpers.
- **Integration role**:
  - Serves as deterministic input in the repository-wide fsck regression matrix under `tests/`.
  - Validates a 3-step contract: detect corruption, repair with `-y -s`, then re-run clean.
- **Risks / limitations**:
  - Fixture is opaque binary; corruption details are not self-describing in repo text.
  - Harness detection relies on message text matching, which is brittle across wording changes/localization.
  - `fsck.exfat` was not available in this environment, so behavior could not be executed/verified here.
- **Study notes**:
  - If deeper analysis is needed, unpack the image and inspect directory entries/stream start cluster fields directly to confirm exact on-disk defect.
  - Correlate this fixture with neighboring cases (`bad_root`, `bad_num_chain`, `duplicate_clu`) to map coverage boundaries for cluster-chain validation.

