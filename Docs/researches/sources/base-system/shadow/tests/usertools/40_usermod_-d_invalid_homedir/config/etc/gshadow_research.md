# Research: sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config/etc/gshadow

Source group: `group-007467-4e9be30d0df6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `usermod -d` invalid-home test case.
- **Important symbols/config**:
  - System groups with canonical low GIDs (`root`, `daemon`, etc.).
  - Test-relevant regular groups/users: `foo:x:1000:` and `foo2:x:1001:`.
  - Membership markers for `foo` in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Parsed by libc/NSS group resolution and shadow utilities (`usermod`, `gpasswd`, `grpck` behaviors indirectly).
- **Integration role**: Provides group membership state that should remain unchanged when `usermod -d` is given an invalid home directory.
- **Risks**:
  - Drift vs `gshadow` membership can cause validation warnings in stricter checks.
  - Hardcoded numeric IDs may conflict if tests assume different UID/GID policies.
- **Study notes**: Compare this file before/after test run to confirm no unintended group mutation on failure path.

### `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config/etc/gshadow`
- **Purpose**: Secure-group counterpart fixture to `group`, used to test consistency under failing `usermod -d`.
- **Important symbols/config**:
  - Predominantly `*` locked group passwords.
  - Explicit member/admin examples (`adm`, `lp`, `fax`, `cdrom`, `floppy`).
  - `foo`/`foo2` group stubs present.
- **Dependencies**: Consumed by shadow suite tools handling group security metadata (`gshadow` parsing/checking).
- **Integration role**: Ensures failure handling doesn’t accidentally rewrite protected group metadata.
- **Risks**:
  - Some entries differ from `group` membership shape (intentional or legacy), which may trip strict consistency checks.
  - Non-`*` values (`x`) in some lines may represent compatibility edge cases.
- **Study notes**: If the test asserts file immutability on error, this file is a key canary for unintended side effects.

### `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config/etc/passwd`
- **Purpose**: Primary account database fixture; defines initial home directories for target users.
- **Important symbols/config**:
  - Target users:
    - `foo:x:1000:1000::/home/foo:/bin/false`
    - `foo2:x:1001:1001::/home/foo2:/bin/false`
  - Standard system/service accounts and homes.
  - Shells for test users set to `/bin/false` (non-login baseline).
- **Dependencies**: Core input for `usermod` operations; parsed by libc/NSS and shadow account tools.
- **Integration role**: Likely the file expected to be *unchanged* when `usermod -d <invalid>` fails, especially `foo` home path.
- **Risks**:
  - Any unexpected rewrite (even formatting/order) can break snapshot-based assertions.
  - Assumptions about existing `/home/foo*` paths may vary across harness setup if not fully isolated.
- **Study notes**: This is the most critical artifact for validating `-d` failure semantics (no partial account update).

### `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/config**:
  - Locked service/test accounts (`!` or `*` in password field).
  - `foo` and `foo2` are locked (`!`), matching non-login test posture.
  - Includes aging fields (`lastchg`, `min`, `max`, `warn`) with consistent defaults.
- **Dependencies**: Parsed by shadow authentication/account-management tools during user modifications.
- **Integration role**: Verifies `usermod -d` invalid input does not cause unintended shadow metadata updates.
- **Risks**:
  - Legacy hash/aging values can trigger environment-specific policy checks.
  - If test harness runs extra integrity tools, lock-state conventions (`!` vs `*`) may matter.
- **Study notes**: In this scenario, changes to `shadow` would usually indicate an over-broad write path in account update code.

