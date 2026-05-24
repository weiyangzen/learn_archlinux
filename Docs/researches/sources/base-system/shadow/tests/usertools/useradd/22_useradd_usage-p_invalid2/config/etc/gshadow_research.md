# Research: sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config/etc/gshadow

Source group: `group-007782-ba8a53062812`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a `useradd` test case (`22_useradd_usage-p_invalid2`), giving a deterministic group database baseline.
- **Important symbols/config**:
  - Canonical format: `name:passwd-placeholder:GID:members`.
  - Mostly system groups (`0..102`) plus `users:100`, `nogroup:65534`.
  - `crontab:101` and `Debian-exim:102` suggest Debian-like fixture data.
- **Dependencies**:
  - Must stay coherent with matching names/GIDs in `passwd`, and entries in `gshadow`.
  - Consumed by test harness and `useradd`/libshadow group resolution logic.
- **Integration role**: Provides pre-existing group namespace so `useradd` option parsing/validation can run without host-system variability.
- **Risks**:
  - Any mismatch with `gshadow` can cause failures unrelated to `-p` behavior.
  - Distribution-specific assumptions (Debian groups) may reduce portability if tests expect different defaults.
- **Study notes**: Compare this with expected post-run files to isolate whether failures are from password-option handling vs group DB consistency.

### `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test sandbox.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Entry names must mirror `/etc/group`.
  - Parsed by shadow/group management code paths when group metadata is read/validated.
- **Integration role**: Ensures test runs with a complete shadow-group environment, avoiding fallback behaviors from missing `gshadow`.
- **Risks**:
  - Mixed `*` vs `x` placeholders could trigger edge parsing behavior if tools are strict.
  - Drift from `/etc/group` list/order can introduce noisy failures.
- **Study notes**: Check whether the test asserts exact file content/order or only command exit/diagnostics; this affects how fragile fixture edits are.

### `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture defining existing users before invoking `useradd`.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Contains only core/system accounts plus `nobody` and `Debian-exim`; no regular human users.
  - Shells include mostly `/bin/sh`, with service account exceptions (e.g., `/bin/false`).
- **Dependencies**:
  - GIDs should exist in `/etc/group`.
  - Usernames must align with `/etc/shadow`.
- **Integration role**: Prevents collisions and makes UID/GID allocation behavior deterministic during `useradd` tests.
- **Risks**:
  - Missing counterpart entries in `shadow` can cause account-tool failures unrelated to tested flag usage.
  - UID/GID policy in fixture may differ from non-Debian environments.
- **Study notes**: For `-p invalid2`, focus on whether test expects rejection before any passwd mutation.

### `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `passwd` for deterministic authentication metadata.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt hash (`$1$...`); most system users have `*` (disabled), `Debian-exim` has `!` (locked).
  - Shared aging values (`12977`, `0`, `99999`, `7`) indicate synthetic but realistic defaults.
- **Dependencies**:
  - Must match usernames in `/etc/passwd`.
  - Interacts directly with `useradd -p` validation/parsing path (encrypted password argument handling).
- **Integration role**: Critical fixture for tests around password field behavior, including invalid `-p` usage.
- **Risks**:
  - If tests assume modern hash schemes, legacy MD5 example could create false signals.
  - Aging fields can break strict parsers if format expectations change.
- **Study notes**: Inspect the test driver for whether “invalid2” refers to malformed encrypted password syntax, prohibited characters, or option usage error; that determines which shadow-field transitions should be checked.

