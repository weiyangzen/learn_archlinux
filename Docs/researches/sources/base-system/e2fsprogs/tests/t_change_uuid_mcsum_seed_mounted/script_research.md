# Research: sources/base-system/e2fsprogs/tests/t_change_uuid_mcsum_seed_mounted/script

Source group: `group-001930-ad0b62376a48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/t_change_uuid_mcsum_seed_mounted/expect`

- **Purpose**
  - Golden output for a regression test validating UUID-change behavior on an ext filesystem with `metadata_csum`, before and after enabling `metadata_csum_seed`, while simulating a mounted RW state.

- **Important observed states**
  - Initial UUID is fixed to `6b33f586-a183-4383-921d-30da3fef2e5c`.
  - First “change UUID” attempt leaves UUID unchanged.
  - After enabling checksum seed, `Checksum seed: 0x3ba62721` appears.
  - Second UUID change succeeds (`a61be2e0-b3b8-4fbc-b2cd-d84b306b9731`) while checksum seed stays constant.
  - `fsck returns 0` after each validation point.

- **Integration role**
  - Serves as exact comparator target (`cmp`) for the test script’s generated log.
  - Encodes expected semantic contract: without seed, mounted-style UUID change is blocked/no-op; with seed, UUID change is allowed and fsck-clean.

- **Risks / fragility**
  - Exact string matching is brittle to formatting/localization changes in `dumpe2fs`/`fsck`.
  - Hardcoded UUIDs and seed assume deterministic behavior across tool versions/platform output.

- **Study notes**
  - This file is effectively executable specification of ext4 metadata-checksum + UUID mutability rules under mounted constraints.

---

### FILE: `sources/base-system/e2fsprogs/tests/t_change_uuid_mcsum_seed_mounted/script`

- **Purpose**
  - Builds a small filesystem image and executes a scenario test around `tune2fs -U` with `metadata_csum` and `metadata_csum_seed`, simulating mounted RW via `EXT2FS_PRETEND_RW_MOUNT=1`.

- **Important symbols / configuration**
  - `test_description`: `"change meta-csum uuid with mcsum-seed"`.
  - Temp image setup: `dd ... bs=1k count=512`.
  - Filesystem creation:  
    - `mke2fs -O metadata_csum,^metadata_csum_seed -U <uuid>`
  - State inspection: `dumpe2fs | egrep '(Checksum seed:|UUID)'`.
  - UUID/feature mutations:
    - `tune2fs -U <uuid>`
    - `tune2fs -O metadata_csuM_seed` (mixed-case token; likely intentional test of parser robustness/case handling).
  - Integrity checks: `$FSCK $FSCK_OPT -fy`, record exit code.
  - Verdict: `cmp -s $OUT $EXP`, write `.ok` or `.failed`.

- **Dependencies**
  - Harness-provided vars/tools: `$TMPFILE`, `$test_name`, `$test_dir`, `$MKE2FS`, `$TUNE2FS`, `$DUMPE2FS`, `$FSCK`, `$EGREP`, `$DIFF_OPTS`.
  - External binaries: `dd`, `cmp`, `diff`, shell utilities.

- **Integration role**
  - Part of e2fsprogs test suite; validates behavior coupling among `mke2fs`, `tune2fs`, `dumpe2fs`, and `e2fsck`.
  - Confirms feature-transition safety and fsck correctness for UUID operations under metadata checksumming.

- **Risks / edge cases**
  - Tiny 512 KiB image may mask size-dependent behavior.
  - Relies on exact output text/ordering from tooling.
  - Mixed-case `metadata_csuM_seed` could fail if option parsing becomes strict or changes.
  - `EXT2FS_PRETEND_RW_MOUNT` is simulation, not a true kernel-mounted integration path.

- **Study notes**
  - Sequence is the key: no-seed UUID change under mounted-pretend should not take effect; enabling seed decouples UUID from checksum validation path, permitting later UUID change without checksum-seed rewrite.

