# Research: sources/base-system/shadow/tests/chage/06_chsh_usage_no_users/config/etc/gshadow

Source group: `group-004564-d79b42e02ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/06_chsh_usage_no_users/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a shadow test scenario (`06_chsh_usage_no_users`), providing group name/GID mappings the tested binaries can resolve.
- **Important symbols/config**: Standard system groups plus custom `myuser:x:424242:`. Group member lists are empty for all entries.
- **Dependencies**: Consumed with `/etc/passwd` (primary GID resolution) and `/etc/gshadow` (secure group metadata). Parsed via libc/NSS “files” style logic in test environment.
- **Integration role**: Supplies deterministic group database so account/group lookups are stable during command behavior checks.
- **Risks/oddities**: `myuser` group exists, while passwd has `myuser1..7`; this is valid via shared primary GID `424242` but can confuse readers expecting matching names in member lists.
- **Study notes**: Verify test intent around primary-group resolution vs supplemental membership, since empty member columns mean only GID linkage is exercised.

### `sources/base-system/shadow/tests/chage/06_chsh_usage_no_users/config/etc/gshadow`
- **Purpose**: Secure group fixture mirroring `/etc/group` entries for commands that consult gshadow.
- **Important symbols/config**: Most entries use `*` (non-usable group password). `crontab`, `Debian-exim`, `myuser` use `x` in password field.
- **Dependencies**: Must stay aligned with `/etc/group` names; consumed by shadow utilities that validate or manipulate group auth/admin/member fields.
- **Integration role**: Completes the “secure group DB” side so tests run against realistic dual-file group state.
- **Risks/oddities**: Mixed password markers (`*` vs `x`) may intentionally exercise parser/semantics; mismatch from `/etc/group` would cause lookup inconsistencies.
- **Study notes**: Check whether this specific test actually touches gshadow paths; if not, this may be a shared fixture baseline.

### `sources/base-system/shadow/tests/chage/06_chsh_usage_no_users/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture with system users plus multiple custom users to drive account lookup behavior.
- **Important symbols/config**: `myuser1..myuser7` have UIDs `424242..424248`, all primary GID `424242`, shell `/bin/bash`; several service accounts use `/bin/sh` or `/bin/false`.
- **Dependencies**: Coupled with `/etc/group` (GID 424242 -> `myuser`) and `/etc/shadow` (password/aging fields).
- **Integration role**: Primary identity source for username/UID/home/shell resolution in shadow command tests.
- **Risks/oddities**: No passwd entry named exactly `myuser` despite group name `myuser`; valid but easy to misread. Home for all custom users is `/home` (shared/non-unique) which can matter if tests touch homedir logic.
- **Study notes**: For a `chsh` usage test, confirm whether users are intentionally present but command is invoked without user operands (name suggests argument-usage path, not empty passwd DB).

### `sources/base-system/shadow/tests/chage/06_chsh_usage_no_users/config/etc/shadow`
- **Purpose**: `/etc/shadow` fixture providing password hashes and aging/expiry permutations for the passwd accounts.
- **Important symbols/config**:  
  - Root/custom users use `$1$...` hashes (MD5-crypt style).  
  - Service accounts mostly `*` (locked); `Debian-exim` uses `!`.  
  - `myuser2..myuser7` vary aging fields (`min`, `max`, `warn`, `inactive`, `expire`) to represent edge combinations.
- **Dependencies**: Must align 1:1 with `/etc/passwd` usernames; interpreted by shadow/chage/chsh tooling and PAM/NSS flows in test mode.
- **Integration role**: Enables deterministic testing of account state handling (locked vs active, aging edge values) even if a given case only partially uses them.
- **Risks/oddities**: Legacy hash format in fixtures is fine for tests but not production-like. Field variations can obscure which dimension a failing test is actually validating unless expected outputs are tightly scoped.
- **Study notes**: Map each `myuserN` aging tuple to intended edge case before debugging failures; this file likely encodes reusable scenarios beyond just this one test name.

