# Research: sources/base-system/shadow/tests/log/faillog/08_faillog-u_name_invalid/config/etc/gshadow

Source group: `group-006331-6be1ecf118ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/08_faillog-u_name_invalid/config/etc/group`

**Purpose:** Static `/etc/group` fixture for a `faillog` negative test (`u_name_invalid`), providing baseline group resolution data under file-based NSS.

**Important symbols/config:**
- Standard 4-field group format: `name:passwd:gid:members`.
- Includes system groups plus custom `foo:x:1000:`.
- `users:x:100:foo` gives `foo` supplemental membership.
- No primary groups defined for `bar` (GID 1001) or `baz` (GID 1002) even though those users exist in `passwd`.

**Dependencies:** Must align with `passwd` (GIDs), and with `gshadow` (same group names and membership semantics).

**Integration role:** Enables the test harness to emulate realistic but slightly imperfect account databases while exercising username validation in `faillog`.

**Risks/notes:**
- Cross-file mismatches are intentional-looking but can make failures ambiguous (validation error vs data inconsistency).
- Missing group entries for some user primary GIDs may trigger edge-path behavior in tools that expect full user-private-group mapping.

---

## `sources/base-system/shadow/tests/log/faillog/08_faillog-u_name_invalid/config/etc/gshadow`

**Purpose:** Shadow-group counterpart fixture for the same test case, controlling secure group metadata parsing paths.

**Important symbols/config:**
- 4-field format: `name:passwd:admins:members`.
- Mostly locked entries (`*`), with a few `x` placeholders (`crontab`, `Debian-exim`).
- Membership/admin variations (for example `fax:*:foo:foo`) exercise parser handling of both admin/member columns.
- Not fully symmetric with `group` membership (for example `tty` has `foo` here but not in `group`).

**Dependencies:** Must share group-name universe with `group`; behavior may depend on libc/shadow library precedence rules between `group` and `gshadow`.

**Integration role:** Adds realism for utilities that consult both files, ensuring invalid-username test still runs in a plausible account DB environment.

**Risks/notes:**
- Divergence from `group` can mask root cause if a test unexpectedly consults gshadow-aware code paths.
- `x` vs `*` password markers may produce tool-specific behavior differences.

---

## `sources/base-system/shadow/tests/log/faillog/08_faillog-u_name_invalid/config/etc/passwd`

**Purpose:** Core user database fixture used by `faillog -u <name>` resolution logic.

**Important symbols/config:**
- Standard 7-field passwd records.
- Custom regular users: `foo` (1000), `bar` (1001), `baz` (1002).
- Mix of service accounts and locked/non-login shells (for example `Debian-exim` uses `/bin/false`).
- `foo` matches an explicit group entry; `bar`/`baz` primary groups are not present in `group`.

**Dependencies:** Tied to `shadow` for auth-aging fields and to `group` for primary/supplemental group resolution.

**Integration role:** Provides valid and edge-case usernames so the test can distinguish “existent but locked/system user” from “invalid username”.

**Risks/notes:**
- Absent group definitions for GID 1001/1002 may affect tools that fully resolve primary groups before processing usernames.
- If the test targets name-validation only, extra user-state variation (shells/locks) can still introduce incidental branches.

---

## `sources/base-system/shadow/tests/log/faillog/08_faillog-u_name_invalid/config/etc/shadow`

**Purpose:** Password-aging/auth-state fixture paired with `passwd` for account lookup in shadow-enabled tools.

**Important symbols/config:**
- Standard 9-field shadow format.
- Root has a hash; many system users use `*`; several users are locked with `!` (`bar`, `foo`, `baz`, `Debian-exim`).
- Consistent aging tuple pattern (`12977/12991:0:99999:7`) keeps focus away from expiry complexity.

**Dependencies:** Username set must match `passwd`; file permissions/lookup path in harness determine whether shadow data is consulted.

**Integration role:** Ensures account records are complete enough for `faillog` execution even when target username handling is invalid.

**Risks/notes:**
- Locked markers (`!`) can trigger “user exists but unusable login” branches, which may confound invalid-name assertions if test setup is broad.
- Presence of a real root hash is sensitive fixture data style-wise (even test-only), though common in legacy test corpora.

---

### Study notes (cross-file)
- This fixture set appears intentionally “realistic-but-imperfect”: enough integrity to run account tools, enough inconsistency to expose parser/lookup edge paths.
- For `u_name_invalid`, primary verification target should be username parsing/existence handling; cross-file inconsistency should be treated as background noise unless explicitly under test.


