# Research: sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/data/newusers.list

Source group: `group-006773-d00608c047aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/data/group`
- **Purpose:** Fixture for `/etc/group` state used by this `newusers` PAM test case.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; `foo` group GID matches the user’s UID/GID pattern in companion files.
- **Dependencies:** Must stay consistent with `passwd` (user `foo` primary GID `1000`) and `gshadow` (same group names).
- **Integration role:** Provides expected/seed group database so test can validate account+group creation behavior, not just password hashing.
- **Risks:** Any mismatch of group names/GIDs across files can fail test for reasons unrelated to SHA256/PAM behavior.
- **Study notes:** This file does not encode hash rounds; it is identity/group plumbing context for the password-focused test.

### FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/data/gshadow`
- **Purpose:** Fixture for `/etc/gshadow` aligned with `group`.
- **Important symbols/config:** Mostly locked entries (`*`), with `crontab`/`Debian-exim` using `x`; `foo:*::` exists for group `foo`.
- **Dependencies:** Must mirror group names from `group`; especially presence of `foo`.
- **Integration role:** Ensures shadow-group metadata exists and is coherent during/after `newusers` processing.
- **Risks:** Divergence from `group` can produce false negatives unrelated to encryption algorithm checks.
- **Study notes:** Security marker differences (`*` vs `x`) appear intentional baseline data, not central to SHA256-round validation.

### FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/data/newusers.list`
- **Purpose:** Input batch for `newusers`.
- **Important symbols/config:** Single record `foo:fooPass:::User Foo - Gecos Field::/bin/sh`.
  - Username/password: `foo` / `fooPass`
  - GECOS: `User Foo - Gecos Field`
  - Shell: `/bin/sh`
  - Empty fields rely on defaults for UID/GID/home handling by `newusers`/system config.
- **Dependencies:** Drives expected entries in `passwd`, `shadow`, `group`, `gshadow`.
- **Integration role:** Core stimulus for this test scenario.
- **Risks:** Plaintext password in fixture is test-only but sensitive pattern; accidental reuse outside test context would be unsafe.
- **Study notes:** Hash algorithm/rounds are not declared here; those come from PAM/login defs/test harness configuration.

### FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/data/passwd`
- **Purpose:** Expected/fixture `/etc/passwd` content including created user `foo`.
- **Important symbols/config:** `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`.
  - Uses `x` password placeholder (actual hash in `shadow`).
  - UID/GID `1000` aligns with `group` entry `foo:x:1000:`.
  - Empty home field for `foo` reflects how this test expects defaults/omissions handled.
- **Dependencies:** Coupled with `group` (GID mapping), `shadow` (password aging/hash), and `newusers.list` input fields.
- **Integration role:** Validates account metadata creation separate from password hash verification.
- **Risks:** Home/shell/default behavior can vary by distro config; fixture assumes a specific environment contract.
- **Study notes:** Presence of many system accounts indicates a realistic baseline to avoid testing against an overly minimal passwd file.

### FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/data/shadow`
- **Purpose:** Expected/fixture `/etc/shadow` content with password hash assertion hooks.
- **Important symbols/config:** `foo:@PASS_SHA256 fooPass@:@TODAY@:0:99999:7:::`
  - `@PASS_SHA256 fooPass@` is a test macro/token for expected SHA256-hashed password of `fooPass`.
  - `@TODAY@` is a dynamic token for last-change date.
  - Aging fields `0:99999:7` define min/max/warn values.
- **Dependencies:** Requires test harness macro expansion/comparison logic; tied to `passwd` user presence and `newusers.list` password input.
- **Integration role:** Primary file proving PAM path produced SHA256 password output (and, by case name, configured rounds=300).
- **Risks:** If macro expansion or PAM hash policy differs, failures may look like account-creation issues; token format is harness-specific.
- **Study notes:** The explicit “rounds=300” expectation is implied by test case naming/config outside this file; verify adjacent PAM/login-defs fixture to confirm exact rounds enforcement path.

