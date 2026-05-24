# Research: sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/data/gshadow

Source group: `group-005841-f3cd5efdedea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/data/group`

**Purpose**
- Fixture for `/etc/group` state in a `gpasswd` test case focused on password-removal behavior.

**Important symbols / configuration**
- Standard 4-field group records: `name:passwd:gid:members`.
- Most groups use `x` in passwd field (password info delegated to `gshadow`).
- Key test-relevant entry: `users:x:100:foo` (group has member `foo` and shadow-linked password field).
- Local user group present: `foo:x:1000:`.

**Dependencies**
- Parsed by shadow-utils grouptools test harness (likely `gpasswd` + group file parser).
- Semantically paired with sibling `data/gshadow` fixture; correctness depends on cross-file consistency.

**Integration role**
- Provides baseline non-shadow group database content for the scenario.
- Lets the test verify whether password-removal updates the right storage location while preserving membership/GID data.

**Risks / edge observations**
- Any mismatch with `gshadow` (group names, GIDs, membership) can cause ambiguous failures.
- Broad set of system groups increases realism but may hide the minimal delta relevant to this case.

**Study notes**
- Compare pre/post-test diff specifically for `users` (and any group under operation), not the whole file.
- Confirm membership (`foo`) remains unchanged when password data is removed.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/26_gpasswd_remove_password-no_shadow_group/data/gshadow`

**Purpose**
- Fixture for `/etc/gshadow` companion state used to validate `gpasswd` password-removal behavior.

**Important symbols / configuration**
- Standard 4-field gshadow records: `name:passwd:admins:members`.
- Many entries use `*` (locked/no usable password).
- Test-critical entry: `users:::foo` (empty password/admin fields; member `foo`).
- Contrast entries like `crontab:x::` and `Debian-exim:x::` where passwd field is `x`.

**Dependencies**
- Must align with `data/group` for shared group names/members.
- Consumed by the same grouptools test machinery and gshadow parser logic.

**Integration role**
- Encodes shadow-side password/admin/member metadata so the test can assert whether `gpasswd` clears or preserves gshadow password fields correctly.

**Risks / edge observations**
- Empty passwd field (`users:::foo`) vs `*`/`x` semantics is subtle and can trigger parser/behavior differences.
- Ordering differs somewhat from `group`; tools should match by name, not line number.

**Study notes**
- For this case, focus on whether the target group’s passwd token transitions correctly (`x`/`*`/empty) without altering members/admins.
- Validate that only intended group entries change; unchanged neighboring entries help detect accidental broad rewrites.

