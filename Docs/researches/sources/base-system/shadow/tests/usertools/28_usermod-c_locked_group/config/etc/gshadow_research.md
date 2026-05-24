# Research: sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config/etc/gshadow

Source group: `group-007419-174054c8d84a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config/etc/group`

- **Purpose**: Test fixture for UNIX group database state used by a `shadow` usertools scenario (`28_usermod-c_locked_group`).
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - System groups plus one regular test group/user: `foo:x:1000:`.
  - Test account membership is explicit in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users` include `foo`).
  - Primary group linkage for `foo` is implied by `foo` group `GID 1000`.
- **Dependencies**:
  - Must stay consistent with `/etc/passwd` (`foo` UID/GID mapping) and `/etc/gshadow` (admin/member lists).
  - Consumed by user/group management tools (`usermod`, `gpasswd`, NSS lookups).
- **Integration role**:
  - Provides baseline supplementary group memberships before/after the tested `usermod` action.
- **Risks**:
  - Mismatch with `gshadow` membership/admin fields can produce ambiguous tool behavior.
  - Duplicate or conflicting membership expectations may cause brittle tests across distro defaults.
- **Study notes**:
  - Focus on `foo` membership diffs and whether `usermod` preserves them when other account properties change.

---

### FILE: `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `group`, including group passwords/admin/member metadata.
- **Important symbols/config**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most groups use `*` (effectively locked/no valid group password).
  - `crontab` and `Debian-exim` use `x` in password field (not `*`), intentionally distinct.
  - Non-empty admin/member examples: `disk:*:foo:`, `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- **Dependencies**:
  - Must align 1:1 with group names in `/etc/group`.
  - Tool behavior may depend on shadow-group availability/consistency during `usermod` operations.
- **Integration role**:
  - Encodes “locked group” characteristics likely relevant to this test case naming.
- **Risks**:
  - `group` vs `gshadow` divergence can trigger repair/normalization logic rather than target test path.
  - Mixed `*`/`x` states can be misread if test assumptions are undocumented.
- **Study notes**:
  - Validate whether test asserts preservation of gshadow admin/member data when user metadata changes.

---

### FILE: `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config/etc/passwd`

- **Purpose**: Account database fixture defining users, IDs, homes, and shells for test execution.
- **Important symbols/config**:
  - `/etc/passwd` format: `name:passwd:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000::/home/foo:/bin/false` is the primary test user.
  - Many system/service accounts with expected low UIDs; `Debian-exim` and `foo` are non-login (`/bin/false`).
- **Dependencies**:
  - GID references must exist in `/etc/group` (notably GID 1000 for `foo`).
  - Password placeholders link logically with `/etc/shadow`.
- **Integration role**:
  - Baseline identity record that `usermod -c` would modify (GECOS/comment field) without changing UID/GID/group memberships.
- **Risks**:
  - If shell/home/GECOS are unintentionally changed by test setup/reset, assertions for `-c` behavior can become noisy.
- **Study notes**:
  - For this case, track only fields expected to mutate (`GECOS`) and verify immutability of group-related attributes.

---

### FILE: `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture corresponding to `/etc/passwd` users.
- **Important symbols/config**:
  - `/etc/shadow` format: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service accounts use `*` (disabled password auth).
  - `Debian-exim` and `foo` use `!` (locked account); `root` has a hash (`$1$...`).
  - Uniform aging values (`0:99999:7`) simplify baseline comparisons.
- **Dependencies**:
  - Must include same usernames as `/etc/passwd`.
  - Parsed by PAM/login tooling and potentially by `usermod` when rewriting account data.
- **Integration role**:
  - Ensures account lock states are predefined while testing non-password usermod behavior.
- **Risks**:
  - Any unintended shadow rewrite during test may mask real regression in `usermod -c`.
  - Hash algorithm/value for `root` is legacy-style and may be irrelevant but can distract unless ignored.
- **Study notes**:
  - Confirm test scope excludes password/aging changes; treat shadow as “should remain byte-stable” unless explicitly expected.

