# Research: sources/base-system/shadow/tests/newusers/53_locked_passwd/data/newusers.list

Source group: `group-006803-f767db8802e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/53_locked_passwd/data/newusers.list`

- **Purpose**: Fixture input for a `newusers` test case (`53_locked_passwd`) that likely attempts to create/update one user entry while passwd locking is intentionally broken.
- **Important symbols/configuration**:  
  `foo:fooPass:::User Foo - Gecos Field::/bin/sh`
  - `foo`: login name
  - `fooPass`: plaintext password field in `newusers` input format
  - empty fields (`:::` and `::`) indicate defaults for UID/GID/home/etc.
  - `User Foo - Gecos Field`: GECOS/comment
  - `/bin/sh`: login shell
- **Dependencies**: Parsed by `newusers` from shadow-utils; behavior depends on system passwd/shadow policy and test harness setup.
- **Integration role**: Provides deterministic user data so the test can isolate lock-handling behavior from parsing complexity.
- **Risks**: Plaintext password in fixture could confuse readers if copied outside tests; empty fields mean defaults may vary by environment unless test harness normalizes them.
- **Study notes**: Confirm expected field mapping against `newusers(8)` format; verify whether this test asserts no account mutation when lock acquisition fails.

## `sources/base-system/shadow/tests/newusers/53_locked_passwd/data/usage.out`

- **Purpose**: Expected stderr/output fixture for lock-failure path.
- **Important symbols/configuration**:
  - `existing lock file /etc/passwd.lock without a PID`
  - `cannot lock /etc/passwd; try again later.`
  These messages indicate stale/invalid lock detection and hard failure to proceed.
- **Dependencies**: Exact wording comes from `newusers` implementation and may be locale/message-catalog sensitive unless tests force `C` locale.
- **Integration role**: Golden output used to assert correct diagnostics and failure mode when `/etc/passwd.lock` is present but malformed.
- **Risks**: Brittle to message text changes, punctuation, or localization; path assumptions (`/etc/passwd.lock`) may differ in chroot/containerized test setups.
- **Study notes**: Check whether test also validates exit code, not just text; if flaky, prefer matching stable substrings over full-line exact text.

