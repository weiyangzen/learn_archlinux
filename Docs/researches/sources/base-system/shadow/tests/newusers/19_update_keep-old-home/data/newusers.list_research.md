# Research: sources/base-system/shadow/tests/newusers/19_update_keep-old-home/data/newusers.list

Source group: `group-006673-07dedfb7d0af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/data/home_ls-a`
- **Purpose**: Expected `ls -a`-style snapshot for the *new* home directory after updating user `foo`.
- **Important symbols/config**:
  - Ownership expected as `foo:foo` on `.` under `/tmp/test-newusers2`.
  - Parent `..` remains sticky world-writable temp dir (`drwxrwxrwt root:root`), matching `/tmp`.
- **Dependencies**: Compared by test harness against real filesystem state after `newusers` run.
- **Integration role**: Verifies that updated home path exists and is owned by the target user/group.
- **Risks**: Brittle to formatting/tool differences if parser is strict; relies on temp-dir semantics.
- **Study notes**: Confirms “keep old home” behavior does not prevent ownership setup on the new home target.

### `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/data/home_ls-a.old`
- **Purpose**: Expected snapshot for the *old* home location after user update.
- **Important symbols/config**:
  - File `/tmp/test-newusers/foo` remains `root:root`.
  - Old dir `.` remains `root:root`, indicating it is not migrated/chowned to `foo`.
- **Dependencies**: Post-update filesystem inspection by test driver.
- **Integration role**: Guards “keep-old-home” semantics: old home content should remain intact/unmodified.
- **Risks**: Environment contamination in `/tmp/test-newusers` could cause false failures.
- **Study notes**: Critical complement to `home_ls-a`: together they prove old and new homes are handled differently.

### `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/data/newusers.list`
- **Purpose**: Input record for `newusers` to update account `foo`.
- **Important symbols/config**:
  - Format: `login:passwd:uid:gid:gecos:home:shell`.
  - `fooPass2` new cleartext password input.
  - Empty UID/GID fields imply allocator/default behavior by `newusers`.
  - New home path `/tmp/test-newusers2`; shell `/bin/bash`.
- **Dependencies**: Parsed by `newusers`; interacts with passwd/shadow policy and encryption settings.
- **Integration role**: Drives the scenario under test (user update + home-path change).
- **Risks**: Parser/field-order sensitivity; behavior may vary with system defaults for UID/GID allocation.
- **Study notes**: Minimal single-line fixture isolates one-account update behavior.

### `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/data/passwd`
- **Purpose**: Expected `/etc/passwd`-like result after test execution.
- **Important symbols/config**:
  - `foo` entry: `foo:x:65535:65535:User Foo - Gecos Field:/tmp/test-newusers2:/bin/bash`.
  - Password marker `x` indicates shadow-backed password storage.
- **Dependencies**: Must align with `shadow` fixture and `newusers.list` inputs.
- **Integration role**: Verifies identity metadata update (home, gecos, shell, IDs as expected by this fixture).
- **Risks**: Hardcoded full passwd corpus can be distro/version-sensitive; UID/GID `65535` assumptions may not be portable.
- **Study notes**: Focus point is `foo` line; other system users mainly provide stable baseline context.

### `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/data/shadow`
- **Purpose**: Expected `/etc/shadow`-like result after processing `newusers.list`.
- **Important symbols/config**:
  - `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::`
  - `@PASS_DES ...@` and `@TODAY@` appear to be test-template placeholders (hashing + date substitution).
- **Dependencies**: Test harness/template expander plus password-hash algorithm configuration.
- **Integration role**: Verifies password update and aging metadata for `foo`.
- **Risks**: Hash/date substitution logic is a key fragility point; mismatched crypt backend/policy can break expectations.
- **Study notes**: Placeholder strategy avoids hardcoding volatile hash/date values while still asserting semantics.



