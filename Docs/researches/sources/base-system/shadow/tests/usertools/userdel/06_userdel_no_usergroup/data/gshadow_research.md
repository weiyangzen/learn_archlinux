# Research: sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/data/gshadow

Source group: `group-008000-527739ab3be8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/data/group`

**Purpose**
- Group database fixture for a `userdel` test scenario.
- Provides baseline system groups plus test-specific groups `foo1` (GID 1000) and `foo2` (GID 1001).

**Important symbols / configuration**
- Format: `group_name:password_placeholder:GID:members`.
- Most entries use `x` as placeholder password field.
- `foo1` exists as a group even though no `foo1` user appears in `passwd`.
- `foo2` group exists and aligns with `foo2` user primary GID in `passwd`.

**Dependencies**
- Must stay consistent with `gshadow` group names.
- Referenced indirectly by `passwd` primary GID mappings.

**Integration role**
- Lets `userdel` logic exercise behavior around account/group relationships in a realistic `/etc/group`-like dataset.

**Risks**
- Group/user mismatches can make tests fail for reasons unrelated to intended behavior.
- Presence of `foo1` group without user can introduce edge-condition sensitivity if assertions are broad.

**Study notes**
- Track `foo2` lifecycle across files after deletion.
- Watch whether test expects any group cleanup or preservation behavior.

---

### FILE: `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/data/gshadow`

**Purpose**
- Shadow group fixture paired with `group` for the same test case.

**Important symbols / configuration**
- Format: `group_name:encrypted_password:admins:members`.
- Most groups use `*` (locked/disabled).
- `crontab` and `Debian-exim` use `x` in password field.
- Includes `foo1` and `foo2` entries with empty admin/member lists.

**Dependencies**
- Should mirror group names from `group` one-to-one.
- Consumed by shadow-utils group handling paths when present.

**Integration role**
- Ensures group-security metadata exists so `userdel`/related code runs against complete group state, not just `group`.

**Risks**
- Drift between `group` and `gshadow` can trigger parser/sync errors and mask target test intent.
- Nonstandard password markers may affect behavior in strict validation modes.

**Study notes**
- Verify whether test checks `gshadow` mutation on user deletion or only account files.

---

### FILE: `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/data/passwd`

**Purpose**
- User account fixture for the `userdel` test.
- Defines standard system users and one test account `foo2`.

**Important symbols / configuration**
- Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
- `foo2:x:1001:1001:::/bin/false` is the test-relevant account.
- No `foo1` user entry, despite `foo1` group existing in `group`.
- Mix of system shells (`/bin/sh`) and disabled logins (`/bin/false`).

**Dependencies**
- `foo2` depends on matching GID 1001 entry in `group`.
- Must align with `shadow` entries for same usernames.

**Integration role**
- Primary source for `userdel` target resolution (user existence, UID/GID, home/shell metadata).

**Risks**
- Missing user/group alignment can change failure mode from intended behavior to generic consistency errors.
- Empty fields (`:::`) may reveal parser assumptions in test harness.

**Study notes**
- `foo2` appears to be the likely deletion target; confirm in test driver.
- `foo1` group-without-user may be intentional control data for non-target side effects.

---

### FILE: `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/data/shadow`

**Purpose**
- Password-aging/authentication shadow fixture matching `passwd`.

**Important symbols / configuration**
- Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
- System/service accounts mostly `*` (no login).
- `Debian-exim` and `foo2` use `!` (locked password).
- Contains `foo2` entry consistent with `passwd`.

**Dependencies**
- Must contain same usernames as `passwd` for coherent account state.
- Used by `userdel` paths that also clean shadow credentials.

**Integration role**
- Validates that account deletion handles both visible account and secure password record datasets.

**Risks**
- Orphaned shadow entries after deletion are a common regression vector.
- Aging fields are old/static and may be irrelevant but can still influence strict validation tools.

**Study notes**
- For this test case, check whether expected result includes removal of `foo2` from `shadow` only, or broader file synchronization behavior.

