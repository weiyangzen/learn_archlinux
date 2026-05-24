# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/02_chgpasswd.test

Source group: `group-005151-76c73388287b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `01_chpasswd.test` (`sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/01_chpasswd.test`)

- **Purpose:** Verifies `chpasswd` uses SHA-256 with randomized rounds constrained by `login.defs` min/max bounds when changing user password (`nobody`), and that only `/etc/shadow` changes as expected.
- **Important symbols/configuration:**
  - `set -e`: fail-fast behavior.
  - `save_config` / `change_config` / `restore_config` from `../../common/config.sh`: snapshot, apply test config, restore system state.
  - `trap '...FAILURE...restore_config' 0`: cleanup and failure logging on premature exit.
  - `rounds1`, `rounds2`: extracted via `sed` from `/etc/shadow` with regex matching `$5$rounds=<n>$...` (`$5$` = SHA-256 crypt).
  - Bounds check: rounds must be `3000..10000`.
- **Dependencies:**
  - Shell tools: `echo`, `sed`, `grep`.
  - Shadow tool: `chpasswd`.
  - Test infra: `../../common/log.sh`, `../../common/config.sh`, `../../common/compare_file.pl`.
  - Fixture files: `config/etc/{passwd,group,gshadow}`, `01_chpasswd/shadow`.
- **Integration role:** Regression test for crypt policy handling in shadow suite; confirms login.defs round-range behavior and non-deterministic round selection across repeated password updates.
- **Risks/edge cases:**
  - Non-determinism check can false-fail if two random draws match; script acknowledges rerun may be needed.
  - Assumes target account `nobody` exists and hash format includes explicit `rounds=` field.
  - Direct interaction with `/etc/*` means environment isolation is critical; depends heavily on correct `save/restore` logic.
- **Study notes:** Good example of validating both file integrity boundaries (unchanged passwd/group/gshadow) and crypt-parameter semantics from hash string parsing.

### `02_chgpasswd.test` (`sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/02_chgpasswd.test`)

- **Purpose:** Parallel coverage for group passwords: verifies `chgpasswd` applies SHA-256 with rounds within configured min/max for `nogroup`, and only `/etc/gshadow` changes as expected.
- **Important symbols/configuration:**
  - Same control pattern as test 01: `set -e`, config save/change/restore, exit trap, success logging.
  - `rounds1`, `rounds2` extracted from `/etc/gshadow` using `$5$rounds=<n>$...`.
  - Round-range enforcement: `3000..10000`.
- **Dependencies:**
  - Shadow tool: `chgpasswd`.
  - Shared infra: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture files: `config/etc/{passwd,group,shadow}`, `02_chgpasswd/gshadow`.
- **Integration role:** Companion test to user-password case; ensures login.defs SHA256 round policy is consistently enforced for group password hashing path.
- **Risks/edge cases:**
  - Same probabilistic false-failure on “rounds changed” assertion.
  - Assumes `nogroup` entry exists and resulting hash exposes `rounds=`.
  - System-file mutation risk if cleanup fails; trap mitigates but does not eliminate external interruption risk.
- **Study notes:** Demonstrates test symmetry across user/group password code paths; useful for spotting regressions where one path honors crypt rounds policy and the other diverges.

