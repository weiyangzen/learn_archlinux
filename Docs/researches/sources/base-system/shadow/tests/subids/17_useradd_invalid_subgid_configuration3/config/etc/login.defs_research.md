# Research: sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/config/etc/login.defs

Source group: `group-007043-1b99fae3f269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for a `shadow` test environment; provides deterministic GID namespace and existing system groups.
- **Important symbols/config:** Standard low-numbered system groups (`root`, `daemon`, `tty`, etc.), `users:x:100`, `nogroup:x:65534`, and service groups like `Debian-exim:x:102`.
- **Dependencies:** Parsed by `useradd`/`groupadd` and libc NSS file backend; must stay consistent with `passwd` primary GIDs and `gshadow` entries.
- **Integration role:** Supplies the authoritative set of existing groups during account creation in this test case.
- **Risks:** Any mismatch with `passwd`/`gshadow` can cause failures unrelated to subordinate GID logic and mask the intended assertion.
- **Study notes:** No high GID allocations here; subordinate-ID behavior is expected to come from `login.defs` + `subgid`, not this file.

### `config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `group`.
- **Important symbols/config:** One entry per group; mostly locked marker `*`, with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Must align 1:1 with `/etc/group` names for shadow-utils consistency checks.
- **Integration role:** Prevents group database integrity errors from interfering with the subgid-focused test.
- **Risks:** Missing or extra entries can trigger group-file validation errors before reaching subordinate-ID code paths.
- **Study notes:** Membership/admin fields are empty across entries, keeping this fixture minimal and neutral.

### `config/etc/login.defs`
- **Purpose:** Central control file for `useradd` behavior in this fixture, including subordinate ID policy.
- **Important symbols/config:**  
  - `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 1000`, `GID_MAX 60000`  
  - `SUB_GID_MIN 100000`, `SUB_GID_MAX 100000`, `SUB_GID_COUNT 2`  
  - `USERGROUPS_ENAB yes`, `UMASK 022`, `ENCRYPT_METHOD SHA512`
- **Dependencies:** Read by shadow utilities (`useradd`, `newusers`, etc.); subordinate ranges interact with `/etc/subgid`.
- **Integration role:** This is the key trigger for the test: configured subordinate GID range has size 1 but requested count is 2, an invalid allocation configuration.
- **Risks:** This invalidity should cause deterministic failure; if parser behavior changes, test expectations may drift (e.g., warning vs hard error).
- **Study notes:** `SUB_UID_*` is commented out, isolating the scenario to subgid handling only.

### `config/etc/passwd`
- **Purpose:** Base user account database fixture with only system/service users.
- **Important symbols/config:** Contains no regular users (`UID >= 1000` absent); includes `root`, service accounts, `nobody`, `Debian-exim`.
- **Dependencies:** Must align with `group` (primary GIDs) and `shadow` (password-aging fields).
- **Integration role:** Provides clean pre-state so `useradd` behavior can be attributed to config logic, not preexisting normal users.
- **Risks:** Inconsistencies with `shadow` or duplicate IDs would create unrelated failures.
- **Study notes:** Absence of target test user ensures the run exercises account-creation paths from scratch.

### `config/etc/shadow`
- **Purpose:** Secure password/aging database aligned with `passwd`.
- **Important symbols/config:** Locked or disabled passwords for system users (`*`/`!`), root has empty hash, standard aging fields present.
- **Dependencies:** Must remain synchronized with `/etc/passwd` usernames.
- **Integration role:** Completes a valid account database baseline so subgid configuration errors are the primary fault source.
- **Risks:** Desync with `/etc/passwd` can fail user-management commands early.
- **Study notes:** Aging values are static fixture data; not central to subordinate ID logic.

### `config/etc/subgid`
- **Purpose:** Initial subordinate GID map file, intentionally empty.
- **Important symbols/config:** No mappings defined.
- **Dependencies:** Consumed by `useradd` when creating subordinate GID allocations based on `login.defs` policy.
- **Integration role:** Forces allocator to rely entirely on configured `SUB_GID_*` bounds, exposing invalid-range handling.
- **Risks:** If tooling treats empty file vs missing file differently, fixture semantics could shift.
- **Study notes:** Combined with `SUB_GID_COUNT=2` and min=max range, this should provoke allocation/config validation failure.

### `config/etc/subuid`
- **Purpose:** Initial subordinate UID map file, empty and inactive in this scenario.
- **Important symbols/config:** No mappings; corresponding `SUB_UID_*` directives are commented out in `login.defs`.
- **Dependencies:** Normally used by subordinate UID allocation logic.
- **Integration role:** Keeps uid-side subid behavior out of scope, reducing confounders for a subgid-specific test.
- **Risks:** Future test harness changes that auto-enable subuid defaults could introduce side effects.
- **Study notes:** Presence of empty file signals explicit fixture control, even though this case targets only subgid validation.

