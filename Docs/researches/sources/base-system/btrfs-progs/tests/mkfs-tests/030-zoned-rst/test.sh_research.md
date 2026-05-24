# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/030-zoned-rst/test.sh

Source group: `group-001123-dacd9e8b70f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/btrfs-progs/tests/mkfs-tests/030-zoned-rst/test.sh`

**Purpose**
- Validates `mkfs.btrfs` behavior for zoned mode across all currently supported data/metadata profile combinations when raid-stripe-tree (RST) is implicitly enabled.
- Confirms unsupported RAID56 profiles (`raid5`, `raid6`) are rejected.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_experimental_build`: gates test to builds that include experimental features.
- `setup_root_helper`: prepares privilege escalation wrapper (`$SUDO_HELPER`).
- `setup_nullbdevs 4 128 4` + `prepare_nullbdevs`: provisions 4 null block devices for test matrix.
- `profiles="single dup raid1 raid1c3 raid1c4 raid10"`: allowed profile set under test.
- Nested loops over `dprofile` and `mprofile`: full Cartesian matrix of data/metadata profiles.
- `run_check ... mkfs.btrfs -f -O zoned -d "$dprofile" -m "$mprofile" "${nullb_devs[@]}"`: expected-success path.
- `run_mustfail ... -d raid5 -m raid5` and `-d raid6 -m raid6`: expected-failure assertions.
- `cleanup_nullbdevs`: teardown.

**Dependencies**
- External harness and env vars from `common` (`run_check`, `run_mustfail`, device setup helpers, `$TOP`, `$TEST_TOP`, `$SUDO_HELPER`).
- `mkfs.btrfs` binary at `$TOP/mkfs.btrfs`.
- Kernel/device support for null block devices and zoned testing setup.

**Integration role**
- Acts as a compatibility/regression guard in mkfs test suite: ensures zoned+RST profile support stays aligned with expected matrix and explicitly blocks unsupported RAID56 modes.

**Risks / fragility**
- Assumes helper functions correctly isolate/cleanup loopback/null devices; failures may leak device state.
- Matrix is static; future profile additions/removals require manual update to avoid stale coverage.
- Failure message text (`"unsupported profile raid56 created"`) is generic and reused for both raid5/raid6, which can reduce diagnostic specificity.

**Study notes**
- Key behavior: specifying only `-O zoned` is expected to imply RST enablement in this test context.
- Test is broad on profile combinations but narrow on output validation (success/failure only, no post-mkfs structural checks).

