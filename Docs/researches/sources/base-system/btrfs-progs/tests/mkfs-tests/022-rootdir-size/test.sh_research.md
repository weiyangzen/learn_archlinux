# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/022-rootdir-size/test.sh

Source group: `group-001115-679b722b32b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/btrfs-progs/tests/mkfs-tests/022-rootdir-size/test.sh`

**Purpose**
- Regression test for `mkfs.btrfs --rootdir` with `-d dup` when rootdir content is near device-size limits.
- Guards against a historical bug where `mkfs.btrfs` created unnecessary `SINGLE` chunks, reducing usable space and causing unexpected `ENOSPC`.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq mkfs.btrfs`: skips/fails early if required tool is unavailable.
- `prepare_test_dev`: provisions `$TEST_DEV` test block device/file.
- `tmp=$(_mktemp_dir mkfs-rootdir)`: temporary rootdir seed content location.
- `fallocate -l 128M $tmp/large_file`: creates deterministic input payload.
- Core invocation:
  - `"$TOP/mkfs.btrfs" -f --rootdir "$tmp" -d dup -b 350M "$TEST_DEV"`
  - Tests that filesystem creation succeeds with constrained size budget.
- Validation:
  - `"$TOP/btrfs" check "$TEST_DEV"` verifies resulting filesystem consistency.

**Dependencies**
- Bash test framework from `common`.
- Runtime tools: `mkfs.btrfs`, `btrfs`, `fallocate`, and cleanup utilities (`rm`).
- Environment variables likely supplied by harness: `TEST_TOP`, `TOP`, `TEST_DEV`.

**Integration role**
- Part of `mkfs-tests`, specifically coverage for rootdir population + DUP profile sizing behavior.
- Serves as a non-unit regression guard in CI/test suites for space-accounting/chunk-allocation logic in mkfs.

**Risks / limitations**
- Uses fixed sizes (`128M` file, `350M` fs) that assume stable metadata/chunk overhead behavior; allocator changes could make threshold brittle.
- Checks only success + `btrfs check`; it does not directly assert absence of extra `SINGLE` chunks.
- Potential environment sensitivity if `fallocate` behavior differs by filesystem/platform.

**Study notes**
- The sizing comment encodes expected budget math: `2 * (128 + 32 + 8) = 336M`, rounded to `350M`.
- Good candidate to pair with chunk-layout inspection tests (e.g., post-mkfs extent/chunk profile assertions) for stronger regression guarantees.


