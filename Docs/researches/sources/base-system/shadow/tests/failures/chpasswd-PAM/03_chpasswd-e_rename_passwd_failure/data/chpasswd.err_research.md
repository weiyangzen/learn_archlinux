# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/data/chpasswd.err

Source group: `group-005210-e5416a4458e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/data/chpasswd.err`

- **Purpose**: Expected stderr fixture for a negative test where `chpasswd -e` fails during final file replacement.
- **Important symbols/config**:
  - `rename FAILURE /etc/passwd+ /etc/passwd`: indicates atomic swap from temp passwd file to real passwd file failed.
  - `chpasswd: failure while writing changes to /etc/passwd`: user-facing error propagated by `chpasswd`.
- **Dependencies**:
  - Depends on test harness behavior that captures and compares stderr output exactly.
  - Implies system-call-level rename path (`/etc/passwd+` temp target) in shadow utilities.
- **Integration role**:
  - Validates failure-path reporting for passwd database update logic (not a success-path fixture).
  - Ensures PAM/chpasswd error handling stays stable and diagnosable.
- **Risks**:
  - Brittle if wording changes upstream (message text coupling).
  - Path-specific expectation may fail on platform variants if temp naming differs.
- **Study notes**:
  - This file is about **error contract** (what gets reported), not state mutation.
  - Useful anchor when tracing where rename failures are converted into CLI errors.

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/data/shadow`

- **Purpose**: Input/expected shadow database fixture used in the same failure scenario.
- **Important symbols/config**:
  - Standard `/etc/shadow` colon-separated fields: `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root:$1$...`: MD5-crypt style hash example.
  - Most system users use locked passwords (`*` or `!`).
  - `lp:test2:@TODAY@:0:99999:7:::` includes `@TODAY@` placeholder token, likely substituted by test harness for deterministic date handling.
- **Dependencies**:
  - Depends on parser/serializer behavior of shadow tools and test token substitution (`@TODAY@`).
  - Tied to account set expected by this fixture (`root`, `daemon`, `foo`, etc.).
- **Integration role**:
  - Provides baseline account/password-aging state while passwd-file rename failure is injected.
  - Helps verify failure does not incorrectly corrupt unrelated shadow entries.
- **Risks**:
  - Date/token substitution bugs can cause nondeterministic failures.
  - Hash algorithm assumptions (`$1$`) may become legacy-sensitive in stricter environments.
- **Study notes**:
  - This fixture is primarily about **state context** around the failing passwd write path.
  - Compare with companion `passwd` fixtures in the same test to see exactly which record change `chpasswd -e` attempted.

