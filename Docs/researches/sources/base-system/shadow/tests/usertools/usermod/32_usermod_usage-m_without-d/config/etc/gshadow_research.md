# Research: sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config/etc/gshadow

Source group: `group-008139-c7ff85334dc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config/etc/group`

- **Purpose**: Group database fixture for a `usermod` test case (`-m` used without `-d`), providing a realistic `/etc/group` baseline.
- **Important symbols/config**:
  - Standard system groups with fixed low GIDs (`root:0`, `daemon:1`, etc.).
  - User-facing/admin groups (`sudo`, `audio`, `staff`, `users`).
  - `nogroup` at `65534` and service groups like `crontab:101`, `Debian-exim:102`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs (for existing users).
  - Paired with `/etc/gshadow` by group name.
- **Integration role**:
  - Acts as authoritative group map in test sandbox config.
  - Helps verify `usermod` behavior doesn’t incorrectly alter unrelated group state.
- **Risks/observations**:
  - `foo` (UID/GID 1000 in passwd) has no matching `group` entry for GID 1000; this is likely intentional edge coverage.
  - Group membership lists are empty, so tests here are not exercising supplementary membership mutations.
- **Study notes**:
  - Focus on cross-file identity consistency and what happens when primary GID lacks an explicit group record.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config/etc/gshadow`

- **Purpose**: Secure group database companion to `group`, used by shadow tools.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field, preserving heterogeneity in fixture data.
- **Dependencies**:
  - Name-for-name synchronization with `/etc/group` is expected.
  - Parsed by shadow-aware tooling during account/group operations.
- **Integration role**:
  - Ensures test environment reflects systems that maintain both `group` and `gshadow`.
  - Enables checks that usage-error paths do not desynchronize group/gshadow files.
- **Risks/observations**:
  - Empty admin/member lists mean no coverage of delegated group administration behavior.
- **Study notes**:
  - In this test, structural integrity (matching group names) is more important than memberships.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config/etc/passwd`

- **Purpose**: User account fixture for the `usermod` test scenario.
- **Important symbols/config**:
  - Standard system/service accounts plus test subject-like account `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `foo` has `/nonexistent` home, useful for testing home-move semantics/error handling.
  - Service users include non-login shells (`Debian-exim` uses `/bin/false`).
- **Dependencies**:
  - GID references should correspond to `/etc/group` (except intentional edge cases).
  - Username presence should generally align with `/etc/shadow`.
- **Integration role**:
  - Primary identity source for `usermod`; this file likely carries the target account used in argument-validation tests.
- **Risks/observations**:
  - `foo` exists in passwd but not in shadow (in provided snapshot), which may intentionally test robustness or represent minimal fixture scope.
  - Missing GID 1000 group record can expose behavior differences across tool implementations.
- **Study notes**:
  - For `-m` without `-d`, this fixture likely validates command usage/error path rather than actual home directory move.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/config/etc/shadow`

- **Purpose**: Password aging/authentication metadata fixture paired with passwd.
- **Important symbols/config**:
  - Format includes hash/lock and aging fields (`lastchg:min:max:warn:inactive:expire`).
  - System accounts mostly `*` (locked/no password), `Debian-exim` uses `!` (locked).
  - `root` has a real hash-like value and distinct `lastchg` (`12991` vs `12977` others).
- **Dependencies**:
  - Username alignment with `/etc/passwd` is expected for complete account representation.
  - Used by shadow utilities even when operation is not directly password-related.
- **Integration role**:
  - Supports realistic parsing/writing code paths in `usermod` test harness.
  - Helps ensure non-target auth metadata is preserved on no-op/usage-error flows.
- **Risks/observations**:
  - No `foo` entry despite `foo` in passwd; potential intentional malformed-state test input.
- **Study notes**:
  - Pay attention to whether the specific test expects strict passwd/shadow consistency or only CLI usage validation.

