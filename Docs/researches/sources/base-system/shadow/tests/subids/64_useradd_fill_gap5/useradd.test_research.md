# Research: sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/useradd.test

Source group: `group-007230-08e0d85cfdf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config.txt`
- **Purpose**: Per-test config override file for this test case directory; in this snapshot it is empty.
- **Important symbols/configuration**: No key/value entries present, so behavior likely falls back to defaults from shared test harness (`../../common/config.sh`), if that harness reads `config.txt`.
- **Dependencies**: Indirect dependency on the common config loader logic; no direct runtime logic in this file.
- **Integration role**: Acts as a test-local extension point. Empty content suggests this scenario is driven by fixture files/commands rather than config overrides.
- **Risks**:
  - Silent reliance on implicit defaults can make test intent less explicit.
  - If harness semantics for empty config change, this test could drift unexpectedly.
- **Study notes**:
  - Verify how `change_config`/`save_config` discover and apply this file.
  - Check sibling `subids` tests for non-empty `config.txt` to infer intended schema.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/useradd.test`
- **Purpose**: End-to-end shell test validating that `useradd foo` correctly fills subordinate ID gaps (`/etc/subuid`, `/etc/subgid`) while also producing expected account database entries.
- **Important symbols/configuration**:
  - `set -e`: aborts on first failing command.
  - `cd $(dirname $0)`: runs relative to test directory.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared harness functions.
  - `log_start`, `log_status`: standardized test logging.
  - `save_config`, `change_config`, `restore_config`: environment/file setup and cleanup.
  - `trap '... restore_config' 0`: ensures cleanup and failure status on exit unless disabled later.
  - Fixture checks:
    - `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
    - `diff -au` for `/etc/subgid`, `/etc/subuid`
- **Dependencies**:
  - System command: `useradd`.
  - Test harness scripts in `../../common/`.
  - Perl comparison utility `../../common/compare_file.pl`.
  - Golden files under `data/` (`passwd`, `group`, `shadow`, `gshadow`, `subgid`, `subuid`).
  - Writable/isolated test environment for `/etc/*` paths (real or redirected by harness).
- **Integration role**:
  - Scenario-specific regression test in Shadow’s `subids` suite.
  - Confirms both primary account creation and side effects in subordinate ID allocation.
- **Risks**:
  - Hard dependency on exact file contents/order can be brittle across formatting or metadata changes.
  - If harness isolation fails, commands touching `/etc/*` are high impact.
  - `trap ... 0` marks failure by default; success path must reliably clear trap (`trap '' 0`) as done here.
- **Study notes**:
  - Inspect this test’s `data/subuid` and `data/subgid` to understand the exact “fill gap5” allocation expectation.
  - Compare with neighboring `fill_gap*` tests to map allocator edge cases and progression.


