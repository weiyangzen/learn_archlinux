# Research: sources/base-system/shadow/tests/newusers/15_update_new-home/data/newusers.list

Source group: `group-006657-e0a879ca1653`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/15_update_new-home/data/home_ls-a`

- **Purpose**: Expected `ls -a` snapshot for `/tmp/test-newusers`, validating home directory creation/state after the test run.
- **Important symbols/configuration**:
  - `drwxr-xr-x foo:foo \`/tmp/test-newusers/.\``: home dir ownership and mode expected for user `foo`.
  - `drwxrwxrwt root:root \`/tmp/test-newusers/..\``: parent `/tmp` sticky-bit semantics (`1777`).
- **Dependencies**: GNU/Coreutils `ls` output format, filesystem permissions, user/group resolution (`foo:foo`), test locale/quoting behavior.
- **Integration role**: Acts as a filesystem-side assertion complementing passwd/shadow assertions; confirms account update touches home directory as intended.
- **Risks**: Output-format brittleness (`ls` formatting, locale, quoting style) can cause false failures even when permissions are correct.
- **Study notes**: Treat as golden output, not source logic; when debugging failures, compare actual stat fields (`mode`, `uid`, `gid`) before trusting textual diff.

---

### FILE: `sources/base-system/shadow/tests/newusers/15_update_new-home/data/newusers.list`

- **Purpose**: Input payload for `newusers` in this case; defines the target state for account `foo`.
- **Important symbols/configuration**:
  - Format: `login:password:uid:gid:gecos:home:shell`.
  - Entry sets plaintext password `fooPass2`, GECOS `User Foo - Gecos Field`, home `/tmp/test-newusers`, shell `/bin/bash`.
  - Empty `uid`/`gid` fields delegate identity selection/update behavior to `newusers`.
- **Dependencies**: `newusers` parser/semantics, NSS/user DB handling, password hashing policy from shadow config.
- **Integration role**: Primary test stimulus; downstream passwd/shadow/home expectations are derived from this line.
- **Risks**: Plaintext password in fixture (acceptable for tests) and implicit UID/GID behavior can hide platform-specific differences.
- **Study notes**: In this case, focus on update semantics for an existing `foo` account, not new-account allocation paths.

---

### FILE: `sources/base-system/shadow/tests/newusers/15_update_new-home/data/passwd`

- **Purpose**: Expected `/etc/passwd`-style state used for verification in this test.
- **Important symbols/configuration**:
  - Includes baseline system accounts plus `foo`.
  - `foo:x:65535:65535:User Foo - Gecos Field:/tmp/test-newusers:/bin/bash` encodes expected non-password fields.
  - `x` indicates password hash lives in shadow.
- **Dependencies**: `newusers` update behavior, passwd file writer/order conventions, existing fixture baseline accounts.
- **Integration role**: Verifies account metadata (GECOS/home/shell/ids) aligns with `newusers.list` after processing.
- **Risks**: Full-file golden fixtures are sensitive to unrelated account ordering/content changes in test harness.
- **Study notes**: The key line is `foo`; other system users are mostly baseline context for deterministic comparisons.

---

### FILE: `sources/base-system/shadow/tests/newusers/15_update_new-home/data/shadow`

- **Purpose**: Expected `/etc/shadow`-style state for password and aging fields after running the test.
- **Important symbols/configuration**:
  - `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::` is template-driven expected output.
  - `@PASS_DES ...@` indicates harness-time hash expansion using DES-style helper/macro.
  - `@TODAY@` is a dynamic day-count placeholder to avoid hardcoding run date.
- **Dependencies**: Shadow test harness macro substitution, `newusers` password update path, hashing backend/config.
- **Integration role**: Confirms password update and aging fields for `foo` while preserving other accounts’ locked/default states.
- **Risks**: Hash-algorithm policy drift or macro-expansion differences can break expectations; date-sensitive assertions rely on correct `@TODAY@` substitution.
- **Study notes**: This file is a templated oracle; validate macro expansion pipeline first when failures appear “random” across environments.

