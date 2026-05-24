# Research: sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config/etc/gshadow

Source group: `group-007471-d94990411cea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` usertools test scenario (`41_usermod_-d_invalid_shell`), defining baseline supplementary group membership.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) plus test users/groups `foo` (GID 1000) and `foo2` (GID 1001).
  - `users:x:100:foo` and several memberships involving `foo`/`root` provide nontrivial membership state.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group entries.
  - Consumed by user/group management utilities under test (`usermod` path).
- **Integration role**:
  - Provides `/etc/group` side of identity state so test can detect unintended group/membership changes after `usermod` operations.
- **Risks**:
  - Drift against `gshadow` membership can produce ambiguous failures (tool behavior vs fixture inconsistency).
  - Large legacy-like group set may hide which lines are actually required by this test.
- **Study notes**:
  - Focus on `foo`/`foo2` and groups where they appear; those are most likely assertion targets.

## `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group` for the same test case.
- **Important symbols/config**:
  - Mostly locked groups (`*`), with a few explicit admin/member fields (for example `adm`, `fax`, `cdrom`, `floppy`).
  - Includes `foo` and `foo2` group entries, matching group names present in `group`.
- **Dependencies**:
  - Semantically coupled with `/etc/group`; utilities may update/check both files.
- **Integration role**:
  - Ensures test environment models systems where both group files exist and must remain coherent after account modification commands.
- **Risks**:
  - Some memberships differ from `/etc/group` (e.g., `tty`, `users`), which may be intentional fixture complexity but can confuse root-cause analysis.
- **Study notes**:
  - When investigating failures, compare `group` and `gshadow` line-by-line before attributing behavior to `usermod`.

## `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config/etc/passwd`
- **Purpose**: User account fixture defining UID/GID/home/shell state for the invalid-shell-related `usermod -d` test.
- **Important symbols/config**:
  - Test principals: `foo` (`1000:1000`, home `/home/foo`, shell `/bin/false`) and `foo2` (`1001:1001`, `/home/foo2`, `/bin/false`).
  - Typical system accounts provide realistic background population.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password state pairs with `/etc/shadow`.
- **Integration role**:
  - This is the main target state for `usermod` operations; `-d` should affect home directory fields while shell-related validation is exercised by the scenario.
- **Risks**:
  - `/bin/false` for test users may interact with shell validation paths depending on test harness expectations.
  - If `/etc/shells` fixture is absent/mismatched elsewhere, failure interpretation can be misleading.
- **Study notes**:
  - Track pre/post values of fields 6 (home) and 7 (shell) for `foo`/`foo2`.

## `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config/etc/shadow`
- **Purpose**: Shadow password fixture for the same account set as `passwd`.
- **Important symbols/config**:
  - `foo` and `foo2` are locked (`!`), matching non-login test-user posture.
  - System accounts mostly `*`; root has a hashed password entry.
  - Standard aging tuple pattern (`12977:0:99999:7` etc.) appears uniform.
- **Dependencies**:
  - Must stay username-synchronized with `/etc/passwd`.
- **Integration role**:
  - Supports realistic auth/account metadata presence so `usermod` tests run in an environment close to real deployments.
- **Risks**:
  - Username mismatches with `passwd` would break account-tool behavior before reaching the intended test path.
- **Study notes**:
  - For this specific scenario, shadow content is mostly control/background; key checks are likely consistency and non-regression, not password semantics.

