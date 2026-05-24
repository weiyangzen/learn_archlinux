# Research: sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/gshadow

Source group: `group-006983-d787ae4ef8e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `useradd_with_subids` test case.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with fixed GIDs.
  - No test-specific user/group yet; this is a pre-operation state.
  - Group passwords field is uniformly `x`, meaning actual secure data should be in `gshadow`.
- **Dependencies**:
  - Parsed by shadow tools (`useradd`, `groupadd`, `usermod`) and libc/NSS group-resolution logic.
  - Must stay consistent with `gshadow` entries.
- **Integration role**: Provides deterministic group namespace and GID allocation context before `useradd` runs and potentially assigns subordinate IDs.
- **Risks**:
  - Hard-coded numeric IDs can be brittle across non-Debian assumptions.
  - Drift vs `gshadow` can cause tool warnings/failures.
- **Study notes**: Presence of common Debian-style groups suggests this fixture emulates a minimal Debian-like base image.

---

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/gshadow`

- **Purpose**: Secure group metadata companion for the group fixture.
- **Important symbols/config**:
  - One entry per group from `/etc/group`.
  - Most group password fields are `*` (non-usable password), with `crontab` and `Debian-exim` using `x`.
  - Admin/member lists are empty across entries.
- **Dependencies**:
  - Must remain in lockstep with `/etc/group` names.
  - Used by shadow-aware group management utilities.
- **Integration role**: Ensures group database integrity so test behavior isolates subid logic rather than failing on group DB mismatches.
- **Risks**:
  - `x` vs `*` patterns may encode distro-specific semantics; changes may affect expected parser behavior.
- **Study notes**: Empty membership lists simplify fixture state and reduce side effects during user creation.

---

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/passwd`

- **Purpose**: Baseline account database for the test environment before adding a new user with subids.
- **Important symbols/config**:
  - Only system/service users are present; no regular non-system test user.
  - UID/GID map includes typical low system IDs and `nobody` (`65534`).
  - Shells indicate mostly non-login/service usage (`/bin/sh`, `/bin/false`).
- **Dependencies**:
  - Must align with `/etc/shadow` by username.
  - Used by `useradd` to select next available UID and to avoid name/UID conflicts.
- **Integration role**: Defines current namespace for user creation and collision checks in the test.
- **Risks**:
  - UID allocation expectations can break if fixture ordering/content changes.
  - Inconsistencies with `shadow` can invalidate test purpose.
- **Study notes**: Fixture is intentionally minimal and service-oriented to keep useradd behavior deterministic.

---

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/shadow`

- **Purpose**: Secure password-aging/auth state corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - Entries match passwd users.
  - Most accounts locked (`*`), `Debian-exim` explicitly disabled (`!`), `root` has empty password field.
  - Aging fields present with large max-age defaults (`99999`), standard warning period (`7`).
- **Dependencies**:
  - Username parity with `/etc/passwd` is required.
  - Parsed by shadow utilities during account creation/modification.
- **Integration role**: Prevents authentication DB errors from contaminating `useradd` + subid test behavior.
- **Risks**:
  - Empty root hash is insecure in real systems; acceptable only as isolated test fixture.
  - Aging constants may affect tools if tests later inspect password policy side effects.
- **Study notes**: Account lock patterns indicate fixture is not for login testing, only identity-management flows.

---

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/subgid`

- **Purpose**: Initial subordinate GID allocation file for subid-related test.
- **Important symbols/config**:
  - File is empty.
- **Dependencies**:
  - Consumed by shadow subid logic (e.g., `useradd` with subordinate ID allocation enabled).
- **Integration role**: Represents pre-allocation state; test likely verifies `useradd` writes expected new subgid range(s).
- **Risks**:
  - Empty baseline makes test sensitive to defaults/configuration that control auto-allocation.
- **Study notes**: Empty fixture strongly suggests assertions target creation of first subgid entry.

---

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/subuid`

- **Purpose**: Initial subordinate UID allocation file for subid-related test.
- **Important symbols/config**:
  - File is empty.
- **Dependencies**:
  - Read/written by shadow subordinate UID allocation paths in `useradd`.
- **Integration role**: Clean starting point to observe deterministic insertion of subuid mappings for newly created user.
- **Risks**:
  - Behavior depends on global/default subid policy knobs outside this snippet.
- **Study notes**: Together with empty `subgid`, this isolates and validates first-write semantics for subordinate ID provisioning.

