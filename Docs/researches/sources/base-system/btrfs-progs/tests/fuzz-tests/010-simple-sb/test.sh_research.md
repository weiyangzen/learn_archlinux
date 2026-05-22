# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/010-simple-sb/test.sh

## Purpose
This shell test fuzzes selected Btrfs superblock fields on a prepared test image, then runs `btrfs check` after each mutation to validate robustness and error handling in offline consistency checking.

## Important Symbols And Configuration
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness helpers.
- `check_prereq btrfs-sb-mod`: enforces availability of the superblock mutation tool.
- `setup_root_helper`, `prepare_test_dev`: initializes privileged execution wrapper and disposable test device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`: create/mount/unmount filesystem lifecycle around data generation.
- `generate_dataset "small"` and `generate_dataset "sparse"`: seed realistic and sparse metadata/data patterns before fuzzing.
- `fields=(...)`: list of targeted superblock fields, including core roots/sizes/flags and nested `dev_item.*` values.
- Mutation operators in inner loop:
  - arithmetic shifts: `-1`, `+1`, `+4096`, `-4096`, `+16384`, `-16384`
  - bit flips: `^2`, `^4`, `^256`, `^2147483648`, `^4294967296`, `^8589934592`
  - byte-order swap marker: `@`
- Core fuzz sequence per case:
  - reset temp image (`truncate -s 0 image.test`)
  - reflink/sparse copy baseline test device to `image.test`
  - mutate one field via `btrfs-sb-mod`
  - run `btrfs check image.test` with `run_mayfail` (expected failures allowed)

## Dependencies
- Test framework variables/functions from `common` and `common.convert`.
- Binaries/tools: `btrfs-sb-mod`, `btrfs`, `cp`, `truncate`, `rm`.
- Privilege mediation via `$SUDO_HELPER`.
- Valid `$TEST_DEV` filesystem image/device prepared by harness.

## Integration Role
- Part of `btrfs-progs/tests/fuzz-tests` as a superblock-focused fuzz regression.
- Bridges dataset generation and offline checker validation by mutating serialized on-disk metadata after clean unmount.
- Uses harness conventions (`run_check`, `run_mayfail`) so failures are classified as infrastructure errors vs expected checker-detected corruption.

## Risks And Edge Cases
- Large Cartesian product (`fields × operators`) increases runtime and may hide intermittent issues if logs are not preserved externally.
- Field/operator combinations may produce identical effective values for certain original states, reducing mutation diversity.
- `run_mayfail` tolerates check failures by design; real regressions require downstream result auditing, not just exit-code success of the script.
- Relies on external helper correctness; misconfigured `$SUDO_HELPER` or test device prep can create false negatives/positives.

## Study Notes
- The script intentionally fuzzes post-unmount images to isolate checker behavior from kernel mount-time validation.
- Mutation set is structured, not random: boundary-adjacent arithmetic and high-bit toggles target common parser/overflow/endianness failure classes.
- Coverage includes both global superblock fields and `dev_item` subfields, giving a broader metadata corruption surface than root-only mutations.
