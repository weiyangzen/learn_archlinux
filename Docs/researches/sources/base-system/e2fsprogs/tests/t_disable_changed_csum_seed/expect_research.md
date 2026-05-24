# Research: sources/base-system/e2fsprogs/tests/t_disable_changed_csum_seed/expect

Source group: `group-001933-76fe857d1c52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_disable_changed_csum_seed/expect`

- **Purpose**: Golden-output fixture for a regression test validating `metadata_csum_seed` behavior across feature toggling and UUID mutation.
- **Important symbols/configuration**:
  - Initial FS created with `metadata_csum` enabled and `metadata_csum_seed` disabled.
  - `metadata_csum_seed` then enabled, UUID changed, and later seed disabled again.
  - Expected invariant: checksum seed (`0x3ba62721`) remains stable after UUID change while seed feature is enabled.
  - `fsck returns 0` appears at both validation checkpoints.
- **Dependencies**:
  - Depends on output format of `dumpe2fs` lines containing `Filesystem UUID` and `Checksum seed`.
  - Depends on scripted operation sequence in companion `script`.
- **Integration role**:
  - Used by `cmp` in the test script as exact expected output.
  - Encodes pass/fail semantics via strict line-for-line matching.
- **Risks**:
  - Brittle against output formatting changes (tool version, locale, wording/casing).
  - Any behavioral change in checksum-seed derivation or reporting will fail this test even if change is intentional.
- **Study notes**:
  - This fixture documents a specific correctness contract: disabling `metadata_csum_seed` after UUID changes should still leave a clean, fsck-valid filesystem state.

## FILE: `sources/base-system/e2fsprogs/tests/t_disable_changed_csum_seed/script`

- **Purpose**: End-to-end shell test that reproduces and validates the “disable csum seed after UUID change” scenario for `tune2fs`.
- **Important symbols/configuration**:
  - `test_description="tune2fs disable csum seed after uuid change"`.
  - Uses fixed UUIDs:
    - Create: `6b33f586-a183-4383-921d-30da3fef2e5c`
    - Change to: `a61be2e0-b3b8-4fbc-b2cd-d84b306b9731`
  - Key flags:
    - `mke2fs -O metadata_csum,^metadata_csum_seed`
    - `tune2fs -O metadata_csum_seed`
    - `tune2fs -O ^metadata_csum_seed`
    - `tune2fs -U <uuid>`
    - `fsck -fy`
  - Output filtered via `egrep '(Checksum seed:|UUID)'`.
- **Dependencies**:
  - Harness-provided vars/tools: `TMPFILE`, `test_name`, `test_dir`, `MKE2FS`, `TUNE2FS`, `DUMPE2FS`, `FSCK`, `FSCK_OPT`, `DIFF_OPTS`, `EGREP`.
  - Runtime tools: `dd`, `cmp`, `diff`, shell trap cleanup.
- **Integration role**:
  - Produces `$OUT` log, compares against `expect`.
  - On success: emits `ok` line and creates `$test_name.ok`.
  - On failure: writes diff to `$test_name.failed`.
- **Risks**:
  - Exact-match testing is sensitive to formatting drift in `dumpe2fs`.
  - Hardcoded checksum seed expectation indirectly depends on deterministic seed behavior.
  - `egrep` is legacy spelling; environment differences could affect portability.
- **Study notes**:
  - The test is a regression guard around metadata checksum feature transitions, especially the edge case of changing UUID between enable/disable operations.
  - `fsck` success checks ensure semantic consistency, not just metadata display output.

