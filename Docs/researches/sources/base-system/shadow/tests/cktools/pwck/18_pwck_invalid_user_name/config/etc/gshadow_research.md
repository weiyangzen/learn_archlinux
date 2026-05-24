# Research: sources/base-system/shadow/tests/cktools/pwck/18_pwck_invalid_user_name/config/etc/gshadow

Source group: `group-004986-e0250f0f2b4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/18_pwck_invalid_user_name/config/etc/group`
- **Purpose**: Baseline group database for a `pwck` test case focused on invalid user names.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.).
  - Test group `foo:x:1000:` (name has no spaces).
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Interacts with `passwd` via numeric GID mapping (`1000`).
- **Integration role**:
  - Provides a mostly-valid group set so the test can isolate username validation behavior from unrelated group errors.
- **Risks**:
  - If `foo`/GID `1000` were missing, `pwck` could emit extra errors (missing primary group), obscuring the intended invalid-name signal.
- **Study notes**:
  - The group side appears intentionally valid; the “invalid” condition is not introduced here.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/18_pwck_invalid_user_name/config/etc/gshadow`
- **Purpose**: Secure group shadow companion for the same test fixture.
- **Important symbols/config**:
  - One line per group, mirroring `group`.
  - Locked/default password markers (`*`), with `x` on `crontab` and `Debian-exim`.
  - Test group `foo:*::`.
- **Dependencies**:
  - Name parity with `group` is critical for consistency checks.
- **Integration role**:
  - Prevents `pwck`/related tooling from failing due to `group`/`gshadow` mismatch, keeping test focus on passwd username validity.
- **Risks**:
  - Any missing or divergent group name here can introduce secondary diagnostics unrelated to invalid login name logic.
- **Study notes**:
  - Fixture is intentionally “clean” for group-shadow consistency.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/18_pwck_invalid_user_name/config/etc/passwd`
- **Purpose**: Primary trigger file for invalid username handling in `pwck`.
- **Important symbols/config**:
  - Test account: `f o o:x:1000:1000::/home:/bin/sh`.
  - Username contains spaces (`f o o`), which is the key anomaly.
  - UID/GID `1000` aligns numerically with group entry `foo` in `group`.
- **Dependencies**:
  - Should match `shadow` by account name (here also `f o o`).
  - Uses local files schema (`name:passwd:uid:gid:gecos:home:shell`).
- **Integration role**:
  - Drives the test condition named `invalid_user_name`.
- **Risks**:
  - Parsers may tokenize/normalize whitespace differently; behavior can vary if validation is strict vs permissive.
  - Potential ambiguity if tools compare by name formatting rather than raw field content.
- **Study notes**:
  - This is the canonical malformed input in the fixture; other lines are conventional.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/18_pwck_invalid_user_name/config/etc/shadow`
- **Purpose**: Shadow companion ensuring the malformed username is represented consistently across passwd/shadow.
- **Important symbols/config**:
  - Test line: `f o o:!:12977:0:99999:7:::` (locked password `!`).
  - Standard aging fields present for all users.
- **Dependencies**:
  - Must match `passwd` account names exactly; includes the same spaced username.
- **Integration role**:
  - Allows `pwck` to evaluate invalid name semantics without also tripping on missing shadow entry for that user.
- **Risks**:
  - If username matching logic trims/collapses spaces, shadow linkage checks may behave unexpectedly.
- **Study notes**:
  - Shadow file supports isolation: invalidity is about account name format, not passwd-shadow presence mismatch.

