# Research: sources/base-system/shadow/tests/cktools/pwck/19_pwck_invalid_user_ID_-1/data/passwd

Source group: `group-004989-27cec1a7deb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/19_pwck_invalid_user_ID_-1/data/passwd`

- **Purpose**
  - Test fixture input for `pwck` in test case `19_pwck_invalid_user_ID_-1`.
  - Provides account records in `/etc/passwd` format for consistency/validation checks.

- **Important symbols/configuration**
  - Standard 7-field `passwd` lines: `name:passwd:uid:gid:gecos:home:shell`.
  - Accounts shown are classic system users (`root`, `daemon`, `bin`, `sys`, etc.).
  - UIDs in this snippet are non-negative (`0,1,2,...`), and no `-1` UID appears in the visible data.

- **Dependencies**
  - Parsed by `pwck` test tooling.
  - Semantically coupled with same-directory `shadow` fixture (username alignment is expected).

- **Integration role**
  - Acts as the primary identity source; `pwck` cross-checks formatting and account-level consistency against `shadow`.
  - Supports regression coverage for UID validation behavior in the surrounding test scenario.

- **Risks**
  - Since no `uid=-1` line is visible, the invalid-UID trigger may be introduced elsewhere (another fixture step/harness mutation) or this is a partial setup.
  - Any username mismatch with `shadow` would create additional failures unrelated to UID-specific assertions.

- **Study notes**
  - Confirm where the actual `-1` UID condition is injected (another file, pre-test transform, or command-line override).
  - Keep in mind this fixture is intentionally minimal/system-account oriented, not a full distro passwd set.

---

### FILE: `sources/base-system/shadow/tests/cktools/pwck/19_pwck_invalid_user_ID_-1/data/shadow`

- **Purpose**
  - Companion `/etc/shadow` fixture for the same `pwck` test case.
  - Supplies password-aging/security fields for accounts listed in `passwd`.

- **Important symbols/configuration**
  - Standard 9-field `shadow` lines: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash-like value (`$1$...`), others are locked (`*`).
  - Aging defaults are uniform (`min=0`, `max=99999`, `warn=7`) across entries.

- **Dependencies**
  - Must stay username-synchronized with `passwd`.
  - Consumed by `pwck` cross-file consistency logic in shadow test tooling.

- **Integration role**
  - Enables `pwck` to validate account presence/linkage and field syntax across both auth databases.
  - Provides stable non-UID variables so UID-focused checks can be isolated.

- **Risks**
  - Legacy hash prefix `$1$` (MD5-style) is weak by modern standards, but acceptable for fixture realism; not production guidance.
  - If any account exists here but not in `passwd` (or vice versa), test failures may mask intended invalid-UID behavior.

- **Study notes**
  - Verify this file is not the source of the `invalid user ID -1` condition; UID is only in `passwd`.
  - For debugging failures, first check name parity/order with `passwd`, then inspect UID-specific setup path.

