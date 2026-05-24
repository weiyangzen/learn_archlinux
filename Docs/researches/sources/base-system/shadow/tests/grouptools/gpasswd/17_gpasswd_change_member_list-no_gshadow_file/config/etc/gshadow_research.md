# Research: sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow

Source group: `group-005811-3d06e7a5dd41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config/etc/group`

**Purpose**
- Baseline `/etc/group` fixture for a `gpasswd` test focused on changing a group member list.
- Defines many standard system groups plus test-relevant groups/users.

**Important symbols/configuration**
- `users:x:100:foo,bin` is the key target state: group `users` has members `foo` and `bin`.
- `foo:x:1000:` provides a dedicated group for user `foo`.
- Group passwords are disabled (`x` placeholder expects shadowed group secrets via `gshadow` when used).

**Dependencies**
- Must align with `/etc/passwd` (usernames must exist) and usually `/etc/gshadow` (group admin/password/member metadata).
- Parsed by shadow-utils `gpasswd` and libc/NSS file backend.

**Integration role**
- Serves as the authoritative membership source if `gshadow` is absent/unusable in this scenario.
- Provides pre-change state for assertions after member-list modification.

**Risks**
- Inconsistency risk if test mutates `group` but not paired files.
- `users` membership includes a system account (`bin`), which can hide bugs if tests assume only regular users.

**Study notes**
- Track how `gpasswd` rewrites `users` line under this fixture.
- Compare post-test membership ordering/formatting behavior (`foo,bin` vs reordered output).

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow`

**Purpose**
- Shadow group metadata fixture corresponding to `/etc/group`.

**Important symbols/configuration**
- `users:*::foo,bin` mirrors the target member list for group `users`.
- Most entries use `*` (locked group password); `crontab:x::` and `Debian-exim:x::` are notable exceptions.
- Empty admin fields throughout (`::`).

**Dependencies**
- Must stay name-synchronized with `/etc/group`.
- Consumed by `gpasswd` when present; test name suggests this file may be intentionally removed/ignored during execution.

**Integration role**
- Defines expected shadow-side group state before mutation.
- Helps verify fallback semantics when `gshadow` is missing in this test variant.

**Risks**
- Potential ambiguity: fixture includes `gshadow` despite “no_gshadow_file” test name; harness behavior must be checked.
- Divergence between `/etc/group` and `/etc/gshadow` member lists can cause tool-specific outcomes.

**Study notes**
- Confirm whether harness deletes/renames this file before invoking `gpasswd`.
- If present during run, ensure updates to `users` are synchronized between both files.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config/etc/passwd`

**Purpose**
- User account fixture backing group membership validation.

**Important symbols/configuration**
- `foo:x:1000:1000:::/bin/false` is the test user.
- `bin:x:2:2:...` exists, enabling `bin` as valid supplementary member in `users`.
- Many system/service identities are present to emulate realistic account tables.

**Dependencies**
- Referenced by `/etc/group` membership entries (`foo`, `bin`).
- Works with `/etc/shadow` for password state.

**Integration role**
- Provides identity existence checks for `gpasswd` member operations.
- Ensures target members are resolvable by local files backend.

**Risks**
- Non-login shells (`/bin/false`) are fine for membership tests but can confuse tests that assume interactive accounts.
- Missing user entries would make member updates fail or produce different diagnostics.

**Study notes**
- For this case, only username presence matters; UID/GID/home/shell are secondary.
- Keep `foo` and `bin` intact when crafting mutation scenarios.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config/etc/shadow`

**Purpose**
- Password-aging/authentication fixture paired with `/etc/passwd`.

**Important symbols/configuration**
- Most system accounts are locked with `*`.
- `Debian-exim:!` and `foo:!` indicate explicitly locked passwords.
- Root has a legacy hash entry and standard aging fields.

**Dependencies**
- Must remain line-aligned by username with `/etc/passwd`.
- Not directly central to group member-list editing, but part of complete NSS/shadow fixture integrity.

**Integration role**
- Prevents unrelated auth/account parsing failures during `gpasswd` test execution.
- Maintains realistic environment for shadow-utils behavior.

**Risks**
- If usernames drift from `/etc/passwd`, utilities may emit side-effect errors unrelated to group logic.
- Real hash material in fixtures can be sensitive in other contexts (low risk in isolated test data).

**Study notes**
- For this test objective, verify this file remains untouched by `gpasswd`.
- Treat as supporting context, not primary assertion surface.

