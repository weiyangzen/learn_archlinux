# Research: sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/gshadow

Source group: `group-005109-f86a006e9296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/group`
- **Purpose**: Fixture group database for a `pwunconv` convtools test case (`28_pwunconv_usage_extra_arg`), providing the non-shadow group view.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Most entries use `x` in password field, indicating group secrets are expected in `/etc/gshadow`.
  - Includes typical system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus Debian-specific/service groups (`crontab`, `Debian-exim`).
- **Dependencies**:
  - Must align with same group names/GIDs in [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/gshadow).
  - Indirectly coupled to [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/passwd) via users’ primary GIDs.
- **Integration role**:
  - Baseline input state for conversion/validation tooling around account databases.
- **Risks**:
  - Name/GID drift versus `gshadow` can cause test failures unrelated to target behavior.
  - Empty member lists everywhere limit coverage of supplementary-group membership edge cases.
- **Study notes**:
  - Good canonical “system-only groups” fixture; minimal noise for argument-handling tests.

## `sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/gshadow`
- **Purpose**: Shadow group database paired with `group` fixture.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (locked/unset group password semantics in fixtures); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty for all entries.
- **Dependencies**:
  - One-to-one name correspondence expected with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/group).
- **Integration role**:
  - Provides shadow-side group credential state so conversion tools can verify consistency.
- **Risks**:
  - Mixed `*` vs `x` may be intentional but can confuse readers if test intent is undocumented.
  - No admin/member population means limited behavioral coverage.
- **Study notes**:
  - This file is primarily structural parity data, not behaviorally rich input.

## `sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/passwd`
- **Purpose**: Public account database fixture used alongside `shadow` for `pwunconv`-related testing.
- **Important symbols/configuration**:
  - `/etc/passwd` format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Password field is `x` for all listed users, meaning hashes are expected in `/etc/shadow`.
  - Contains root and common service accounts; `Debian-exim` uses `/bin/false`.
  - Includes `nobody` (UID/GID `65534`) but no standalone `nobody` group entry in provided `group` file (uses `nogroup` instead).
- **Dependencies**:
  - Usernames must map to entries in [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/shadow).
  - Primary GIDs should correspond to group IDs in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/group).
- **Integration role**:
  - Represents pre-unconversion split state (passwd+shadow separated), useful for testing argument/usage paths without mutating complex user data.
- **Risks**:
  - Any UID/GID mismatch can introduce side failures.
  - Realistic but dated account set may not match non-Debian assumptions in other environments.
- **Study notes**:
  - Fixture is intentionally small and service-account heavy; suitable for deterministic parser/conversion checks.

## `sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/shadow`
- **Purpose**: Shadow password aging/authentication fixture paired with `passwd`.
- **Important symbols/configuration**:
  - `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (disabled/non-login), `Debian-exim` uses `!` (locked).
  - Aging fields are uniform (`min=0`, `max=99999`, `warn=7`) for most accounts, simplifying comparison.
- **Dependencies**:
  - Must stay username-aligned with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config/etc/passwd).
- **Integration role**:
  - Supplies the shadow-side truth for pw/shadow split-account state in conversion-tool tests.
- **Risks**:
  - Presence of a real-looking root hash can be sensitive if reused outside isolated tests.
  - Legacy MD5 hash format is weak by modern standards (acceptable for fixture realism, not production guidance).
- **Study notes**:
  - Uniform aging values reduce confounders; useful when test focus is CLI behavior (e.g., extra argument handling) rather than policy logic.

