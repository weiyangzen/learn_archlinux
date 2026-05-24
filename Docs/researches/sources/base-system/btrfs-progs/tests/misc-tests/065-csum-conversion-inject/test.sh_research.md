# Research: sources/base-system/btrfs-progs/tests/misc-tests/065-csum-conversion-inject/test.sh

Source group: `group-001087-714744eeea1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/misc-tests/065-csum-conversion-inject/test.sh`

**Purpose**
- Regression test for `btrfstune --csum` resume behavior after an interrupted checksum conversion.
- Verifies interruption during data checksum generation does not leave the filesystem unrecoverable and that rerun can complete cleanly.

**Important symbols / configuration**
- `test_resume_data_csum_generation(new_csum)`: core test function for one target checksum algorithm.
- `INJECT="0x4de02239"`: fault-injection point intended to fail near end of data checksum generation.
- `run_mustfail_stdout ... "$TOP/btrfstune" --csum "$new_csum" "$TEST_DEV"`: asserts first conversion attempt fails due to injection.
- `grep -q "$INJECT"` on captured output: confirms failure reason matches injection, not unrelated error.
- Recovery path:
  - `unset INJECT`
  - rerun `btrfstune --csum ...`
  - validate via `btrfs check --check-data-csum`.
- Test setup helpers:
  - `check_experimental_build`, `check_injection`, `setup_root_helper`, `prepare_test_dev`
  - `run_check_mkfs_test_dev --csum crc32c`
  - one-time mount/populate/unmount before conversion loop.

**Dependencies**
- Harness scripts: `"$TEST_TOP/common"` and `"$TEST_TOP/common.convert"` (provide `run_check`, `_mktemp`, `_fail`, device/mount helpers, population routine).
- Binaries: `btrfstune`, `btrfs`.
- Injection-capable build/environment (`check_experimental_build`, `check_injection`).
- Test device abstraction via `$TEST_DEV`.

**Integration role**
- Lives in misc fault-injection tests, focused on conversion robustness rather than normal-path conversion correctness.
- Complements checksum conversion coverage by validating resumability across multiple algorithms:
  - `xxhash`, `blake2`, `sha256`, `crc32c`.

**Risks / fragility**
- Hardcoded injection ID (`0x4de02239`) can become stale if internal code paths change.
- Relies on stderr/stdout content containing injection token; message-format changes may break assertion.
- Heavy dependence on privileged/device-level test environment and specific experimental features.

**Study notes**
- The test intentionally mounts only once to populate content, then avoids further mounts to reduce kernel-feature coupling.
- Good pattern for fault-injection tests: force specific failure, prove failure reason, retry without fault, then run structural/data-integrity validation.

