# Research: sources/base-system/shadow/tests/usertools/usermod/39_usermod-u_copy_lastlog_entry/config/etc/gshadow

Source group: `group-008167-93b34a8cb08b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Static `/etc/group` fixture for shadow `usermod` test case `39_usermod-u_copy_lastlog_entry`.
- Defines baseline GID space and supplementary memberships before test actions.

**Important symbols / configuration**
- Regular/system groups across low GIDs (`root` 0, `daemon` 1, etc.) plus `foo:x:1000:`.
- `foo` user appears in multiple member lists (`adm`, `lp`, `fax`, `floppy`, `users`), giving non-trivial supplementary group state.
- Mixed membership patterns (empty member lists vs populated lists) exercise parser/update paths.

**Dependencies**
- Must align with `passwd` primary GIDs and `gshadow` group names/order.
- Consumed by shadow tools/libs that read NSS-style local files during test setup.

**Integration role**
- Provides the group database that `usermod` will read/update while changing UID (`-u`) and validating side effects unrelated to primary test target (lastlog copy).

**Risks**
- Any mismatch with `gshadow` or `passwd` can cause failures unrelated to lastlog behavior.
- Hard-coded distro-style group set may be brittle if test harness assumptions change.

**Study notes**
- Verify whether test asserts no unintended group membership rewrites during UID change.
- Check if member ordering is significant in expected outputs.

---

## `config/etc/gshadow`
**Purpose**
- Companion secure group database fixture for the same `usermod` test.

**Important symbols / configuration**
- Entries mirror `group` names; uses locked passwords (`*`) for most groups.
- Some admin/member fields populated (for example `adm`, `fax`, `cdrom`, `floppy`) including `foo`.
- `crontab` and `Debian-exim` use `x` rather than `*`, intentionally differing from most rows.

**Dependencies**
- Must stay synchronized with `/etc/group` group list.
- Parsed by shadow suite logic when mutating account/group metadata.

**Integration role**
- Ensures `usermod` behavior is validated with both `group` and `gshadow` present, not just plain group file semantics.

**Risks**
- Divergence from `group` (name/order/membership) can create ambiguous failures.
- Non-uniform password field markers (`*` vs `x`) may trigger edge-path behavior if tools validate strictly.

**Study notes**
- Confirm whether this test checks preservation of `gshadow` content during UID updates.
- Track if `foo` membership/admin fields are expected to remain byte-identical.

---

## `config/etc/passwd`
**Purpose**
- Baseline account database fixture used by the `usermod -u` lastlog-copy test.

**Important symbols / configuration**
- Standard system accounts plus target-like regular user `foo:x:1000:1000::/home/foo:/bin/sh`.
- `foo` has distinct UID/GID (`1000`) suitable for UID mutation scenarios.
- Includes service users (`Debian-exim`, `www-data`, etc.) to simulate realistic account table density.

**Dependencies**
- Primary GID values must exist in `group`.
- Username set must match entries in `shadow` and be compatible with group/gshadow memberships.

**Integration role**
- Main source of truth for account identity before invoking `usermod -u`.
- Likely the record that gets rewritten when UID changes, while test verifies lastlog entry copy behavior.

**Risks**
- If `foo` is not the intended mutated account, test intent can be misread (filename implies UID operation but fixture alone does not declare command).
- Inconsistent shell/home conventions are not central but can add noise in broader tool behavior.

**Study notes**
- Locate the test driver script to confirm exact `usermod` invocation and target user.
- Check whether expected output includes only UID change or also file ownership/account-map effects.

---

## `config/etc/shadow`
**Purpose**
- Secure password-aging fixture paired with `passwd` for the same test case.

**Important symbols / configuration**
- One hashed root password; most system accounts locked with `*`; `Debian-exim` and `foo` use `!` (locked login).
- Aging fields mostly uniform (`12977:0:99999:7`), root differs slightly (`12991`), providing realistic variance.
- Contains `foo` shadow row required for account-consistency during `usermod`.

**Dependencies**
- Username list must match `passwd`.
- Consumed by shadow utilities during account modifications and validations.

**Integration role**
- Ensures UID-change test runs with complete shadow state, reducing false positives from missing secure account metadata.
- Supports validating that UID changes do not corrupt password/aging records while lastlog handling is tested.

**Risks**
- Any missing/misaligned user row versus `passwd` can fail early and mask lastlog-copy behavior.
- Locked-state markers (`*` vs `!`) may alter code paths in auth/account checks if test indirectly touches them.

**Study notes**
- Confirm whether test asserts `shadow` file remains unchanged except potential ordering/format normalization.
- Cross-check if lastlog copy logic depends solely on UID mapping and not password state.

