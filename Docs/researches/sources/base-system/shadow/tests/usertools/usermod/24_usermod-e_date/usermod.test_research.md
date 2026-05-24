# Research: sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/usermod.test

Source group: `group-008106-f60ca82be255`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/config.txt`

**Purpose**
- Defines initial fixture state for the test: two users (`foo`, `foo2`) with fixed UIDs (`1000`, `1001`).

**Important symbols/configuration**
- `user foo exists, UID 1000`
- `user foo2 exists, UID 1001`
- This is declarative test input, likely consumed by shared test setup (`change_config` flow) to generate `/etc/*` test files.

**Dependencies**
- Indirectly depends on the common test harness parser for `config.txt` semantics.
- Paired with expected output files under `config/` and `data/` in the same test directory.

**Integration role**
- Provides baseline account database content before `usermod -e 42424 foo` runs, so the test can verify only expiry-date-related mutation.

**Risks**
- If the parser behavior changes, this terse format could silently misconfigure fixtures.
- Fixed UID assumptions can break if harness no longer isolates system state correctly.

**Study notes**
- Compare with sibling `usermod` tests to confirm whether this two-user pattern is used to catch accidental cross-user edits.

---

### `sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/usermod.test`

**Purpose**
- End-to-end regression test that `usermod -e` correctly sets account expiry date using a numeric day value.

**Important symbols/configuration**
- `set -e`: fail-fast on command errors.
- `log_start`, `log_status`: standardized harness logging.
- `save_config` / `change_config` / `restore_config`: fixture lifecycle management from `../../../common/config.sh`.
- `trap '... restore_config' 0`: ensures cleanup and failure log on exit unless explicitly cleared.
- Core operation: `usermod -e 42424 foo`.
- Verification via `../../../common/compare_file.pl` against:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shared harness scripts: `common/config.sh`, `common/log.sh`.
- Perl comparator: `common/compare_file.pl`.
- System tool under test: `usermod`.
- Expected fixture/output files in local `config/` and `data/`.

**Integration role**
- Part of `shadow` usertools test suite; validates `usermod` behavior across all account DB files, not just `/etc/shadow`, to detect unintended side effects.

**Risks**
- Uses absolute `/etc/*` paths, so correctness relies on harness sandboxing or chroot redirection; without isolation this is high-risk.
- Date value `42424` is opaque; if expiry-date interpretation rules change, expected data may require updates.
- Trap logs `FAILURE` on any premature exit; missing `trap '' 0` would cause false failure logs (handled correctly here).

**Study notes**
- Inspect `data/shadow` expected line to understand exact day encoding and field position.
- Check sibling tests for `-e` with calendar dates to map numeric-days vs formatted-date handling.

