# Research: sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar/data/newusers.list

Source group: `group-006637-b5e4169631eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar/data/newusers.list`
- **Purpose:** Input fixture for `newusers`; defines one account to create/update: `foo` with password `fooPass`, primary group specified as name `bar` (GID field left empty).
- **Important symbols/config:** Record format is `login:passwd:uid:gid:gecos:home:shell`. Here: `uid` empty, `gid=bar`, `gecos="User Foo - Gecos Field"`, `home` empty, `shell=/bin/sh`.
- **Dependencies:** Parsed by `newusers`; behavior depends on existing group/account state in companion fixture files and test harness setup.
- **Integration role:** Drives the specific scenario “create user where GID is given as group name `bar`”.
- **Risks:** Colon-delimited parsing is fragile if fields change; empty `uid/home` relies on defaults, so policy/config changes could alter expected output.
- **Study notes:** Key assertion implied by this line is name-to-GID resolution (`bar` -> numeric GID used in resulting passwd entry).

### `sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar/data/passwd`
- **Purpose:** Expected or prepared `/etc/passwd`-style state for the test case after processing `newusers.list`.
- **Important symbols/config:** Contains baseline system users plus:
  - `bar:x:1042:1043::/:/bin/false`
  - `foo:x:1043:1043:User Foo - Gecos Field::/bin/sh`
  This shows `foo` ends with primary GID `1043`, matching `bar`’s group id in this fixture set.
- **Dependencies:** Coupled with `newusers.list` input semantics and matching `shadow` fixture; depends on deterministic UID/GID allocation in harness data.
- **Integration role:** Validates account database mutation for this scenario, especially final `foo` identity fields.
- **Risks:** Hard-coded numeric IDs can be brittle if allocator policy or fixture ordering changes.
- **Study notes:** The case name says “gid-as-group-bar”; this file is where that mapping result is concretely verified.

### `sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar/data/shadow`
- **Purpose:** `/etc/shadow`-style companion fixture capturing password-aging/auth fields after `newusers`.
- **Important symbols/config:** `foo` entry uses templated tokens:
  - `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::`
  indicating expected encrypted password derived from `fooPass` and test-time day substitution.
- **Dependencies:** Requires harness/template expansion for `@PASS_DES ...@` and `@TODAY@`; must align with `passwd` user set.
- **Integration role:** Confirms password hash generation and date stamping for newly created user `foo`.
- **Risks:** Time/token expansion and hash algorithm settings can cause non-determinism if harness/environment changes.
- **Study notes:** Presence of `!` or `*` for other users indicates locked/system accounts are intentionally preserved; only `foo` is actively asserted for password creation behavior.

