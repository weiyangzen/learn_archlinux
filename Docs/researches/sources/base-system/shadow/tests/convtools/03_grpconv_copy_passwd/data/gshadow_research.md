# Research: sources/base-system/shadow/tests/convtools/03_grpconv_copy_passwd/data/gshadow

Source group: `group-005037-09fcadcceaab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/03_grpconv_copy_passwd/data/group`

- **Purpose**: Test fixture for classic `/etc/group` content in a `grpconv` conversion scenario (`03_grpconv_copy_passwd`), likely serving as the plain-group input or baseline.
- **Important symbols/configuration**: Uses standard 4-field group format `name:passwd:gid:members`.
- **Notable entries**:
  - System groups with `x` in password field (shadowed group passwords), e.g. `root:x:0:`.
  - `users:x:100:foo` includes explicit member list (`foo`).
  - `foo:x:1000:` provides a non-system/custom group.
  - `nogroup:x:65534:` high UID/GID sentinel-style group.
- **Dependencies**: Consumed by shadow suite conversion tooling that parses group-file syntax and maps group names/GIDs/members into shadow-group state.
- **Integration role**: Defines source-side group metadata to compare against `gshadow` fixture behavior, especially membership propagation and password-field handling.
- **Risks/edge cases**:
  - Mixed system and custom groups can expose ordering/ID assumptions.
  - Presence of member list only on `users` can hide bugs that appear with multi-member groups.
  - `x` placeholder handling must remain consistent with shadow conversion expectations.
- **Study notes**: Focus on whether conversion preserves group ordering, GID mapping, and member lists exactly; verify how `x` is interpreted when corresponding `gshadow` entries vary (`*`, `x`, hashed).

## FILE: `sources/base-system/shadow/tests/convtools/03_grpconv_copy_passwd/data/gshadow`

- **Purpose**: Companion `gshadow` fixture for the same conversion test; represents expected or prepared shadow-group state during `grpconv` password-copy behavior.
- **Important symbols/configuration**: Uses standard 4-field gshadow format `name:passwd:admins:members`.
- **Notable entries**:
  - Most groups use `*` (locked/no valid group password), e.g. `root:*::`.
  - `users:*::foo` mirrors member `foo` from group file.
  - `crontab:x::` and `Debian-exim:x::` keep literal `x` instead of `*`.
  - `foo:$1$foogroupPassword::` contains an explicit hashed group password (MD5-crypt style prefix `$1$`).
- **Dependencies**: Parsed by shadow utilities/tests that validate conversion semantics between `/etc/group` and `/etc/gshadow`.
- **Integration role**: Provides the shadow-side truth table for password-field behavior, especially distinguishing locked (`*`), placeholder (`x`), and real hash values.
- **Risks/edge cases**:
  - Different password tokens (`*`, `x`, hash) may be interpreted differently across tools or policy defaults.
  - Hash algorithm marker (`$1$`) may trigger policy/lint concerns in modern setups if tests assume stronger hashes.
  - Empty admin/member fields (`::`) rely on strict parser handling of empty columns.
- **Study notes**: Verify test intent around “copy passwd”: likely checks whether group password material is preserved or transformed correctly while membership (`foo`) remains stable across both files.

