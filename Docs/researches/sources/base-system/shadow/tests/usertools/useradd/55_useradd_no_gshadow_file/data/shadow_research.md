# Research: sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/data/shadow

Source group: `group-007916-05b2cd4d3ad3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../55_useradd_no_gshadow_file/data/group`

- **Purpose**: Fixture `group` database for a `useradd` test case where `gshadow` is intentionally absent. It defines baseline groups and membership state before/after `useradd` behavior is evaluated.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with fixed GIDs.
  - `foo:!:1000:` defines primary group `foo` (GID 1000) with locked group password marker `!`.
  - Several groups include `foo` as a supplementary member (`bin`, `adm`, `man`, `cdrom`), useful for validating membership preservation/update logic.
- **Dependencies**:
  - Must stay consistent with `passwd` (`foo` has GID 1000).
  - Used together with `shadow`; absence of companion `gshadow` is the test condition.
- **Integration role**: Inputs to shadow `useradd` usertools tests; validates how account/group operations behave when only `/etc/group` exists (no `/etc/gshadow`).
- **Risks**:
  - Any accidental GID mismatch with `passwd` will change test semantics.
  - Editing supplementary memberships can silently alter assertions around group merge/update behavior.
- **Study notes**:
  - This file encodes both system-default realism and a crafted `foo` identity to stress edge handling in group-related updates.

## FILE: `.../55_useradd_no_gshadow_file/data/passwd`

- **Purpose**: Fixture `passwd` database defining account identities and login metadata for the same test scenario.
- **Important symbols/configuration**:
  - `foo:x:1000:1000::/tmp/foo:/bin/foobar` is the focal user entry.
  - `foo` UID/GID `1000` aligns with group file’s `foo` group.
  - Nonstandard shell `/bin/foobar` and home `/tmp/foo` likely help verify user record preservation vs defaulting behavior.
- **Dependencies**:
  - Coupled with `group` via primary GID mapping.
  - Coupled with `shadow` via matching username set.
- **Integration role**: Provides account-side ground truth while `useradd`/related tooling mutates system files under test harness conditions.
- **Risks**:
  - Changing UID/GID or shell/home here can invalidate expected outputs in tests that check idempotence or field carry-through.
  - Missing synchronization with `shadow` usernames could produce failures unrelated to the intended no-`gshadow` case.
- **Study notes**:
  - This is a realistic Debian-like baseline plus one custom account (`foo`) used as the controlled probe.

## FILE: `.../55_useradd_no_gshadow_file/data/shadow`

- **Purpose**: Fixture `shadow` database carrying password and aging state, including dynamic date substitution for reproducible test timing.
- **Important symbols/configuration**:
  - System accounts mostly use `*` (disabled login).
  - `Debian-exim:!` and `foo:!` indicate locked passwords.
  - `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` placeholder for last-change date; likely substituted by harness at runtime.
- **Dependencies**:
  - Username set must match `passwd`.
  - Works with test harness templating mechanism that resolves `@TODAY@`.
- **Integration role**: Verifies that user/account operations in no-`gshadow` context do not corrupt shadow aging/password state and can handle templated current-day values.
- **Risks**:
  - If `@TODAY@` substitution fails, tests may fail nondeterministically or parse invalid shadow entries.
  - Hard-coded aging fields (`12`, `13849`) are sensitive to policy/expectation changes in test logic.
- **Study notes**:
  - The dynamic token is the key signal this fixture is designed for deterministic time-aware assertions, not just static parsing.

