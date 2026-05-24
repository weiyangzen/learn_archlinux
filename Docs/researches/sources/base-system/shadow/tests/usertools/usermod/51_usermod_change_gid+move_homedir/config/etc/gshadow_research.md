# Research: sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/gshadow

Source group: `group-008217-143cfac45158`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/group`

**Purpose**
- Seed `/etc/group` for a `usermod` test that changes primary GID and moves home directory.
- Defines baseline system groups plus test-specific groups/users.

**Important symbols/configuration**
- `users:x:100:foo`: user `foo` is initially a supplementary member of group `users` (GID 100).
- `foo:x:1000:` and `bar:x:1001:`: dedicated test groups likely used to validate GID/group transitions.
- Standard low-ID system groups are present to mimic realistic distro state.

**Dependencies**
- Must stay consistent with:
  - [`.../config/etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/passwd) for user primary GIDs.
  - [`.../config/etc/gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/gshadow) for group shadow entries.

**Integration role**
- Input fixture consumed by shadow-utils test harness; `usermod` mutates account/group relations against this baseline.

**Risks**
- Any mismatch with `gshadow` or `passwd` can cause false failures unrelated to `usermod` logic.
- Supplementary membership (`users:...:foo`) may affect expected post-change group state if assertions are incomplete.

**Study notes**
- Focus on interactions between primary group change and retained supplementary group memberships.
- Track whether group `foo`/`bar` IDs are used as source/target in expected test outputs.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/gshadow`

**Purpose**
- Companion secure group database for the test fixture.

**Important symbols/configuration**
- Mostly `*` locked group passwords; some entries use `x` (e.g., `crontab`, `Debian-exim`) but no explicit admins/members.
- Includes `foo` and `bar` entries, matching group names from `/etc/group`.

**Dependencies**
- Must be name-aligned with [`.../config/etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/group).

**Integration role**
- Ensures utilities touching group metadata can read a complete `/etc/gshadow` during mutation operations.

**Risks**
- Divergence from `/etc/group` (missing or extra groups) can break tools or produce noisy failures.
- Password marker differences (`*` vs `x`) may influence edge-case auth/group tooling behavior.

**Study notes**
- For this usermod scenario, member/admin fields are intentionally empty, isolating test focus to UID/GID/home changes rather than privileged group admin paths.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/passwd`

**Purpose**
- Primary account database fixture defining user/group IDs and home directories before `usermod`.

**Important symbols/configuration**
- `foo:x:1000:1000::/home/foo:/bin/false` is the key test subject:
  - UID 1000
  - Primary GID 1000 (group `foo`)
  - Home `/home/foo` (target for move-home behavior)
- Includes realistic system/service accounts to emulate non-trivial passwd content.

**Dependencies**
- Primary GID values must match group IDs in [`.../config/etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/group).
- Account names should align with [`.../config/etc/shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/shadow).

**Integration role**
- Core input for `usermod -g ... -m -d ...` style operations; verifies metadata rewrite plus filesystem-home migration orchestration.

**Risks**
- If expected outcomes assume login shell/home semantics, `/bin/false` may alter behavior in some harness setups.
- Missing `bar` user in passwd (while `bar` group exists) is intentional but could confuse assumptions if test scripts infer one-to-one user/group pairs.

**Study notes**
- This fixture strongly suggests testing change of `foo`’s primary GID and home relocation while preserving account integrity across shadow/group files.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/shadow`

**Purpose**
- Secure password-aging fixture corresponding to `/etc/passwd` users.

**Important symbols/configuration**
- `foo:!:` and `Debian-exim:!:` indicate locked passwords.
- System accounts mostly `*`, with consistent aging fields (`12977:0:99999:7` pattern).
- `root` has a hash and slightly different last-change date (`12991`).

**Dependencies**
- Usernames must map to [`.../config/etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config/etc/passwd).

**Integration role**
- Provides complete account state so `usermod` tests run in a realistic NSS/shadow environment, not a minimal synthetic passwd-only setup.

**Risks**
- Inconsistent user sets with passwd can trigger tooling errors before the actual GID/home logic is exercised.
- Password lock markers may affect tests if any step unexpectedly tries authentication-sensitive flows.

**Study notes**
- For this case, shadow content is mostly inert scaffolding; key value is structural consistency, not password semantics.

