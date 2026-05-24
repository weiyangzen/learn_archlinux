# Research: sources/base-system/shadow/tests/convtools/23_grpunconv_keep_group_password/data/group

Source group: `group-005095-96c3988ba5f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/23_grpunconv_keep_group_password/data/group`

**Purpose**
- Test fixture for a `shadow` convtools case (`23_grpunconv_keep_group_password`).
- Provides an `/etc/group`-style input snapshot with mixed password markers to validate conversion behavior around preserving group passwords.

**Important symbols / configuration**
- File format is standard colon-separated group entries: `name:passwd:gid:members`.
- Password field variants intentionally coexist:
  - `*` for most system groups (locked/no usable group password).
  - `x` for `crontab` and `Debian-exim` (typically indicates external shadowed value).
  - Real hash for `foo`: `$1$foogroupPassword` (MD5-crypt format).
- Notable groups:
  - `users:*:100:foo` includes member `foo`.
  - `foo:$1$foogroupPassword:1000:` defines a dedicated group with explicit password hash.
- Includes typical low GID system groups and high GID `nogroup` (`65534`), useful for broad parser/path coverage.

**Dependencies**
- Consumed by Shadow test tooling for convtools (`grpunconv`-related test path).
- Depends on parsers honoring `/etc/group` semantics and preserving exact field content.

**Integration role**
- Acts as deterministic input data for a regression test focused on whether group password values are retained correctly during conversion/unconversion flows.

**Risks / edge cases**
- Mixed `*`, `x`, and hashed password values can expose incorrect normalization logic.
- If tooling rewrites password fields aggressively, `foo`’s hash may be lost (core risk implied by test name).
- `$1$...` (MD5-crypt) is legacy/weak crypt format; acceptable for fixture realism but security-weak in real systems.

**Study notes**
- Compare this fixture with expected output files in the same test case to confirm which entries must remain unchanged.
- Pay special attention to whether `foo`’s password field and `users` membership survive conversion intact.


