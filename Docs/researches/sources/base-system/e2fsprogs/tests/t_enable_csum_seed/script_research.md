# Research: sources/base-system/e2fsprogs/tests/t_enable_csum_seed/script

Source group: `group-001940-74f4df33e314`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_enable_csum_seed/expect`

- **Purpose**: Golden output for the `t_enable_csum_seed` test; defines exact observable behavior when enabling `metadata_csum_seed` and later changing filesystem UUID.
- **Important signals**:
  - Initial UUID remains visible before/after enabling seed.
  - `Checksum seed` appears after enabling `metadata_csum_seed`.
  - After UUID change, checksum seed value is expected to stay unchanged (`0x3ba62721`).
  - `fsck returns 0` confirms clean consistency check.
- **Configuration encoded in expectations**:
  - Known initial UUID: `6b33f586-a183-4383-921d-30da3fef2e5c`.
  - Known replacement UUID: `1dd136c6-e47a-4833-9bf5-519f8aacabe4`.
  - Stable expected seed value across UUID rewrite.
- **Integration role**:
  - Consumed by `cmp -s` in the companion script as pass/fail oracle.
  - Locks output format and semantic behavior of `mke2fs`, `tune2fs`, `dumpe2fs`, and `fsck` interaction path.
- **Risks**:
  - Brittle against output text formatting/localization changes.
  - Assumes deterministic checksum seed for the specific creation path/options.
- **Study notes**:
  - Test intent is not just “seed exists,” but “seed decouples metadata checksums from UUID changes.”
  - Useful regression detector for feature-bit transition and UUID mutation semantics.

## FILE: `sources/base-system/e2fsprogs/tests/t_enable_csum_seed/script`

- **Purpose**: End-to-end shell test validating that `tune2fs -O metadata_csum_seed` enables checksum seed behavior correctly on an ext filesystem image.
- **Important symbols/configuration**:
  - `test_description="enable csum seed via tune2fs"`.
  - Temporary image: `dd ... bs=1k count=512` (512 KiB file-backed FS test target).
  - Filesystem creation options:
    - `-O metadata_csum,^metadata_csum_seed` (checksums enabled, seed explicitly disabled initially).
    - Fixed UUID at creation.
  - Feature enable step: `$TUNE2FS -O metadata_csum_seed`.
  - UUID rewrite step: `$TUNE2FS -U <new-uuid>`.
  - Validation extraction: `$DUMPE2FS | $EGREP '(Checksum seed:|UUID)'`.
  - Integrity check: `$FSCK $FSCK_OPT -fy` and assert return code logged as `0`.
  - Oracle compare: `cmp -s $OUT $EXP`, with `.ok`/`.failed` artifacts.
- **Dependencies**:
  - Environment-provided test harness vars: `TMPFILE`, `test_name`, `test_dir`, `MKE2FS`, `DUMPE2FS`, `TUNE2FS`, `FSCK`, `FSCK_OPT`, `DIFF_OPTS`, `EGREP`.
  - External binaries from e2fsprogs/util-linux toolchain and standard POSIX shell tools.
- **Integration role**:
  - Part of e2fsprogs regression suite; verifies CLI-level behavior across multiple utilities, not just one code path.
  - Produces deterministic log for diff-based CI validation.
- **Risks**:
  - Silent redirection (`> /dev/null 2>&1`) hides intermediate failure causes.
  - Fixed expected text may break if `dumpe2fs` output formatting changes.
  - Relies on harness correctness; missing/incorrect env vars can yield misleading failures.
- **Study notes**:
  - Sequence demonstrates intended invariant: once seed is enabled, UUID changes should not force seed recomputation.
  - `fsck` step confirms on-disk metadata remains consistent after feature toggle + UUID mutation.

