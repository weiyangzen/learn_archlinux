# Research: sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config/etc/gshadow

Source group: `group-007746-6fdd941e0289`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config/etc/group`

**Purpose**
- Baseline group database fixture for this `useradd` test scenario (`-e` invalid usage case), giving deterministic GID/name state before command execution.

**Important symbols/config**
- Standard `/etc/group` format: `group_name:passwd_placeholder:GID:member_list`.
- Includes core system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus Debian-style service groups (`www-data`, `Debian-exim`).
- Notable numeric anchors: `root` GID `0`, `users` `100`, `nogroup` `65534`.

**Dependencies**
- Consumed by shadow utilities and test harness through libc/NSS-style file parsing.
- Must stay consistent with matching entries in `gshadow` and with primary GIDs referenced in `passwd`.

**Integration role**
- Establishes valid, mostly complete group namespace so the test isolates `useradd -e` argument validation rather than failing on unrelated identity DB issues.

**Risks**
- Fixture is distro-flavored (Debian-like); assumptions may not match other environments.
- Inconsistency with `gshadow` or `passwd` would create misleading failures unrelated to `-e`.

**Study notes**
- Check cross-file invariants: every group here should have a `gshadow` counterpart and referenced GIDs should exist for users in `passwd`.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config/etc/gshadow`

**Purpose**
- Secure group-shadow companion fixture to `/etc/group`, enabling tests to run with realistic shadow-group metadata present.

**Important symbols/config**
- `/etc/gshadow` format: `group_name:encrypted_passwd:admins:members`.
- Most groups use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x` placeholder.
- Empty admin/member lists across entries keep fixture minimal and deterministic.

**Dependencies**
- Must align 1:1 with `/etc/group` group names.
- Parsed by shadow tools when group security metadata is queried/updated.

**Integration role**
- Prevents failures from missing shadow-group records during `useradd` test execution, keeping focus on invalid `-e` behavior.

**Risks**
- `*` vs `x` semantics can affect edge behavior in some code paths.
- Name drift from `/etc/group` would produce integrity errors unrelated to tested option parsing.

**Study notes**
- Verify whether this specific test ever mutates groups; if not, this file is primarily structural validity scaffolding.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config/etc/passwd`

**Purpose**
- Baseline user account fixture providing existing UID/GID namespace and login shells for the test environment.

**Important symbols/config**
- `/etc/passwd` format: `name:passwd_placeholder:UID:GID:GECOS:home:shell`.
- Contains system accounts and service users, including `nobody` (`65534:65534`) and `Debian-exim` (`102:102`, `/bin/false`).
- `x` password placeholders indicate real hashes are expected in `/etc/shadow`.

**Dependencies**
- Primary GIDs must exist in `/etc/group`.
- Shadow entries must exist in `/etc/shadow` for listed users.

**Integration role**
- Supplies realistic pre-existing accounts so `useradd` option-validation tests execute in a normal account database context.

**Risks**
- Missing or mismatched UID/GID relationships can cause test failures before `-e` validation path is reached.
- Shell/home choices may influence tests if command behavior depends on defaults or account type classification.

**Study notes**
- Account set is intentionally system-heavy; absence of regular human users helps reduce unrelated interactions.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config/etc/shadow`

**Purpose**
- Password-aging and authentication shadow fixture corresponding to `passwd`, completing account DB consistency for test execution.

**Important symbols/config**
- `/etc/shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Most non-login/service accounts use `*` (locked).
- `Debian-exim` uses `!` (disabled password).
- `root` has an actual hash (`$1$...`, MD5-crypt style) and aging fields (`min=0`, `max=99999`, `warn=7`).

**Dependencies**
- Must include each user from `passwd` with matching usernames.
- Interacts with shadow library/account-management code paths even when test target is CLI usage error handling.

**Integration role**
- Ensures environment resembles a valid shadow-enabled system so `useradd -e` invalid-input behavior can be tested without setup noise.

**Risks**
- Presence of real hash material in fixtures can be sensitive for reuse/copying, even if test-only.
- Aging field inconsistencies could alter behavior in tests that accidentally cross into account-state checks.

**Study notes**
- For this test, shadow aging values are likely incidental; username presence and lock-state syntax are the critical stability factors.

