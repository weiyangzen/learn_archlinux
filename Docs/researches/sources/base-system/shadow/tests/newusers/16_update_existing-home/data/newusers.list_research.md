# Research: sources/base-system/shadow/tests/newusers/16_update_existing-home/data/newusers.list

Source group: `group-006661-7b5685b05682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/16_update_existing-home/data/home_ls-a`
- **Purpose:** Expected `ls -a`/directory metadata snapshot for the target home path in this test case.
- **Important symbols/config:**  
  - `drwxr-xr-x root:root /tmp/test-newusers/.`  
  - `drwxrwxrwt root:root /tmp/test-newusers/..`
- **Dependencies:** Depends on deterministic filesystem state before/after `newusers` run and on test harness comparing recorded output.
- **Integration role:** Verifies that updating an existing user does not unexpectedly alter home directory ownership/parent metadata.
- **Risks:** Fragile if test environment changes path ownership, umask behavior, or temp-dir setup.
- **Study notes:** The key assertion signal is ownership staying `root:root`, not user `foo`.

### `sources/base-system/shadow/tests/newusers/16_update_existing-home/data/newusers.list`
- **Purpose:** Input record consumed by `newusers` for this scenario.
- **Important symbols/config:**  
  - Entry format: `login:password:uid:gid:gecos:home:shell` (with empty UID/GID fields).  
  - `foo:fooPass2:::User Foo - Gecos Field:/tmp/test-newusers:/bin/bash`
- **Dependencies:** Parsed by `newusers`; password handling depends on build/runtime password encryption settings.
- **Integration role:** Drives an update path for existing account `foo` using same home/shell/gecos, primarily changing credentials.
- **Risks:** Plaintext password fixture must remain test-only; behavior can vary if parser/encryption policy changes.
- **Study notes:** Empty UID/GID implies allocator/default logic, but existing account data in fixture likely controls final identity.

### `sources/base-system/shadow/tests/newusers/16_update_existing-home/data/passwd`
- **Purpose:** Expected resulting `/etc/passwd`-style content after test execution.
- **Important symbols/config:**  
  - Existing system accounts plus `foo:x:65535:65535:User Foo - Gecos Field:/tmp/test-newusers:/bin/bash`.
- **Dependencies:** Compared by harness against generated passwd output; must align with account DB update semantics.
- **Integration role:** Confirms `foo` remains existing identity (UID/GID/home/shell/gecos unchanged) while passwd field stays shadowed (`x`).
- **Risks:** Sensitive to distro baseline account list/order if fixtures are reused outside controlled harness.
- **Study notes:** Presence of `foo` with unchanged structural fields suggests this case is not user creation but in-place update.

### `sources/base-system/shadow/tests/newusers/16_update_existing-home/data/shadow`
- **Purpose:** Expected resulting `/etc/shadow`-style content for password-aging/auth fields.
- **Important symbols/config:**  
  - `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::` uses template placeholders.  
  - `@PASS_DES ...@` = harness-substituted encrypted password; `@TODAY@` = current day index at runtime.
- **Dependencies:** Depends on test framework token substitution and deterministic aging defaults.
- **Integration role:** Main verification point that `newusers` updates `foo`’s password and last-change date for an existing account.
- **Risks:** Crypt algorithm/provider differences can break expected hash template expansion; date-dependent logic can be flaky if time handling shifts.
- **Study notes:** Placeholder use indicates portability strategy across crypt backends and execution dates.

