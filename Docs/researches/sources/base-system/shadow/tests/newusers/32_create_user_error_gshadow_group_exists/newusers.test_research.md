# Research: sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists/newusers.test

Source group: `group-006714-d8add2af291c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists/config.txt`
- **Purpose:** Human-readable scenario label for this test case: group `bar` exists in `gshadow` but not in `group`.
- **Important symbols/configuration:** Single-line description only; no executable logic.
- **Dependencies:** Indirectly tied to fixture state under `config/etc/group` (missing `bar`) and `config/etc/gshadow` (contains `bar:*::`).
- **Integration role:** Acts as metadata/documentation for the case folder, helping identify what inconsistency is being tested.
- **Risks:** Grammar/wording is terse (`exist` vs `exists`) and not machine-validated; if someone relies on text parsing, it is fragile.
- **Study notes:** This file encodes the invariant being tested: `gshadow` and `group` must be consistent for referenced groups.

### `sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists/newusers.test`
- **Purpose:** Verifies `newusers` fails when input references a group that exists only in `/etc/gshadow`, and confirms no account DB files are changed.
- **Important symbols/configuration:**
  - `set -e` for fail-fast behavior.
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure-capture pattern: `newusers ... && exit 1 || { status=$?; }` to assert expected failure while `set -e` is active.
  - Asserts `status == 1`.
  - Exact stderr check via `diff -au data/newusers.err tmp/newusers.err`.
  - File immutability checks via `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies:**
  - Input fixture: `data/newusers.list` (`foo:fooPass::bar:...` references group `bar`).
  - Expected stderr fixture: `data/newusers.err` (includes “shadow group ... does not exist in /etc/group” and rollback message).
  - Baseline config fixtures under `config/etc/*`.
  - System command under test: `newusers`.
- **Integration role:** Negative/rollback test in the `shadow` test suite ensuring transactional safety: detection error plus “changes ignored” semantics.
- **Risks:**
  - Brittle against message text changes, localization, or distro-specific wording because stderr is compared verbatim.
  - Hardcoded expected exit code `1`; behavior differences across versions could break test.
  - Assumes common helper scripts and fixture layout remain stable.
- **Study notes:** Strongly validates two behaviors together: correct error detection for `gshadow`/`group` mismatch and zero side effects on all four auth databases.

