# Research: sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_multiple_groups/gshadow

Source group: `group-007297-604375e2b43a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_multiple_groups/group)

**Purpose**  
Fixture for `/etc/group` state after a `useradd` test where `test1` is expected to be in multiple supplementary groups.

**Important symbols / configuration**  
- Format: `group_name:x:GID:member_list`.
- `test1` appears in `daemon` (GID 1), `bin` (GID 2), and `src` (GID 40), validating multi-group membership.
- Most other groups have empty member lists; this keeps assertions focused.
- `nogroup:x:65534:` aligns with `test1` primary GID in `passwd` (`65534`).

**Dependencies**  
- Must stay consistent with `gshadow` membership entries for the same groups.
- Works with `passwd` entry for `test1` user existence and primary GID.

**Integration role**  
- Used by shadow `usertools` test `16_useradd_add_user_to_multiple_groups` as expected output/input snapshot for group database checks.

**Risks**  
- Membership drift between `group` and `gshadow` can cause false failures.
- If parser behavior changes for empty member fields, fixture sensitivity may increase.

**Study notes**  
- Good minimal case: one user, multiple supplemental memberships, stable baseline groups.

---

### `gshadow` (sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_multiple_groups/gshadow)

**Purpose**  
Secure-group fixture mirroring `group` for the same multi-group membership scenario.

**Important symbols / configuration**  
- Format: `group_name:password:admins:members`.
- `test1` is in members field for `daemon`, `bin`, and `src`.
- Most groups use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`.

**Dependencies**  
- Must match `group` memberships for authoritative consistency checks.
- Parsed together with `group` by shadow tools in many operations.

**Integration role**  
- Verifies `useradd` updates both group databases, not just `/etc/group`.

**Risks**  
- `group`/`gshadow` mismatch is a common regression point in account-management tooling.
- Mixed password markers (`*` vs `x`) may matter if tests assume uniform policy.

**Study notes**  
- Confirms test coverage includes secure group metadata path, not only visible memberships.

---

### `passwd` (sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_multiple_groups/passwd)

**Purpose**  
Fixture for `/etc/passwd` including newly added `test1` user.

**Important symbols / configuration**  
- `test1:x:1000:65534::/home/test1:/bin/sh`.
- Primary UID/GID: `1000/65534`; shell `/bin/sh`; home `/home/test1`.
- Supplemental groups are intentionally absent here (expected; they live in `group`/`gshadow`).

**Dependencies**  
- Must align with `shadow` entry for `test1`.
- GID `65534` corresponds to `nogroup` in `group`.

**Integration role**  
- Establishes user existence and primary identity while separate fixtures verify supplementary memberships.

**Risks**  
- If test logic confuses primary group vs supplemental groups, assertions can be incorrect.
- UID/GID assumptions may be distro/profile-sensitive if reused outside controlled harness.

**Study notes**  
- Useful separation-of-concerns example: primary account data vs group membership data.

---

### `shadow` (sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_multiple_groups/shadow)

**Purpose**  
Fixture for `/etc/shadow` corresponding to `passwd`, including locked password state for `test1`.

**Important symbols / configuration**  
- `test1:!:@TODAY@:0:99999:7:::`  
  - `!` indicates locked/unusable password hash.
  - `@TODAY@` is a template placeholder for last password change date (replaced at runtime or during fixture prep).
- Standard aging fields (`min=0`, `max=99999`, `warn=7`) mirror typical defaults.

**Dependencies**  
- Must include same account names as `passwd`, especially `test1`.
- Depends on test harness/template expansion for `@TODAY@`.

**Integration role**  
- Ensures `useradd` test validates secure password database side effects and date handling.

**Risks**  
- If `@TODAY@` substitution fails, tests can fail non-functionally.
- Date-based fields may become flaky if timezone/date normalization differs in harness.

**Study notes**  
- Presence of tokenized date suggests this test is designed to avoid hard-coded day values while still asserting password aging initialization.

