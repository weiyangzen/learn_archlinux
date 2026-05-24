# Research: sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/config/etc/gshadow

Source group: `group-005771-73cbbf569f38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**: Baseline group database for a `gpasswd` test case where member-list updates are performed while the matching shadow-group entry is missing.

**Important symbols/configuration**
- `users:x:100:foo` is the key test target: group `users` has member `foo`.
- System groups are mostly standard Debian-like defaults.
- `foo:x:1000:` defines a primary group for user `foo`.

**Dependencies**
- Must align with `passwd` (`foo` user exists).
- Expected to be cross-checked against `gshadow`; notably, `users` is intentionally absent there.

**Integration role**
- Drives the observable member-list state before/after `gpasswd` operations.
- Likely used to verify fallback/update behavior when only `/etc/group` has the target group metadata.

**Risks**
- Fixture realism depends on parser tolerance for partial group/shadow divergence.
- If test harness auto-syncs `group`/`gshadow`, this scenario can be accidentally neutralized.

**Study notes**
- Focus on transitions of the `users` line after `gpasswd` action.
- Compare expected behavior against systems with `MAX_MEMBERS_PER_GROUP` or split-group semantics.

---

### `config/etc/gshadow`
**Purpose**: Shadow-group database crafted to *exclude* the `users` group, creating the `no_shadow_group` condition.

**Important symbols/configuration**
- Many groups exist with locked passwords (`*`) or `x` (e.g., `crontab`, `Debian-exim`).
- `foo:*::` exists, but `users` does not.

**Dependencies**
- Consumed alongside `/etc/group` by group-management tools.
- Behavior depends on `gpasswd` logic for missing `gshadow` entries.

**Integration role**
- Negative/edge-condition fixture: validates whether `gpasswd` can modify membership safely when shadow-group metadata is absent.

**Risks**
- Different distro patches may auto-create missing `gshadow` entries, changing expected outcomes.
- Non-uniform semantics of `*` vs `x` in test environments can affect auth-related paths.

**Study notes**
- This file is the central trigger for the test scenario; absence of `users` is intentional, not corruption.

---

### `config/etc/passwd`
**Purpose**: User account database supporting group-member mutation tests.

**Important symbols/configuration**
- `foo:x:1000:1000:::/bin/false` ensures member `foo` exists as a valid account.
- Service/system users mirror a typical minimal Debian-style account set.

**Dependencies**
- Must match `/etc/shadow` for account lock/auth state.
- Must correlate with `/etc/group` membership (`users` includes `foo`).

**Integration role**
- Provides identity resolution for `gpasswd` member operations (name lookup and validity checks).

**Risks**
- `/bin/false` shell for `foo` is fine for membership tests, but can break tests that unexpectedly require login-capable users.
- Missing optional fields (GECOS/home) for `foo` could affect unrelated tooling, though not usually `gpasswd`.

**Study notes**
- For this test, existence and UID/GID consistency of `foo` matter more than login properties.

---

### `config/etc/shadow`
**Purpose**: Password-aging/authentication shadow database paired with `passwd` fixture.

**Important symbols/configuration**
- `foo:!` and `Debian-exim:!` indicate locked passwords.
- Most system accounts use `*`, with standard aging fields (`0:99999:7` pattern).

**Dependencies**
- Must remain consistent with `/etc/passwd` usernames.
- Indirectly relevant to auth checks if `gpasswd` requires privileged authentication paths.

**Integration role**
- Completes a realistic NSS/auth fixture so group-management behavior is tested in a full account context.

**Risks**
- Hash/aging values are legacy-looking (`$1$...` for root); if policy checks are enabled, test harness behavior could vary.
- Auth-mode differences (PAM vs non-PAM test path) may influence whether shadow entries are consulted.

**Study notes**
- In this scenario, `shadow` is mostly supporting context; the decisive edge condition is group vs gshadow mismatch for `users`.

