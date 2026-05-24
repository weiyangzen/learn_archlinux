# Research: sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/data/gshadow

Source group: `group-007393-4177a84b119c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/data/group`
- **Purpose**: Seed `/etc/group` fixture for a `usermod` test that combines login rename with supplementary group updates.
- **Important symbols/config**: Standard `name:passwd:GID:members` format. Target account appears as `foo2` in many member lists (`daemon`, `bin`, `adm`, `lp`, `fax`, `floppy`, `users`) and absent in others; group `foo:x:1000:` exists with no members.
- **Dependencies**: Must align with `passwd` for primary GID mapping and with `gshadow` for secure-group metadata.
- **Integration role**: Baseline that lets the test verify member-list rewriting when `foo2` is renamed and when extra supplementary groups are added.
- **Risks/observations**: Real systems require tight `group`/`gshadow` sync; this fixture includes broad membership spread, so partial update bugs are easy to expose.
- **Study notes**: Post-operation checks should confirm every `foo2` token is replaced consistently (or intentionally retained nowhere) and that added groups preserve existing members.

### `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/data/gshadow`
- **Purpose**: Seed `/etc/gshadow` companion data for the same rename+supplementary-group scenario.
- **Important symbols/config**: Format `name:passwd:admins:members`; `*` and `x` placeholders used for group password field. `foo2` appears in member/admin slots for selected groups (`daemon`, `bin`, `adm`, `tty`, `fax`, `cdrom`, `floppy`).
- **Dependencies**: Coupled to `group` by group names and semantics; parsed by shadow-utils group-management code paths.
- **Integration role**: Validates that `usermod` updates secure group membership/admin lists, not only `/etc/group`.
- **Risks/observations**: Contains asymmetries vs `group` (for example `tty`, `users`) that are useful for robustness testing but risky in production if left unresolved.
- **Study notes**: Verify rename logic touches both member and admin columns where applicable and does not clobber unrelated fields.

### `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/data/passwd`
- **Purpose**: Seed `/etc/passwd` account database with a single non-system subject account `foo2`.
- **Important symbols/config**: `foo2:x:1000:1000::/home/foo:/bin/false`; UID/GID 1000, disabled shell-style login (`/bin/false`), home path already `/home/foo` (name/home decoupling).
- **Dependencies**: Must correspond to `shadow` entry for `foo2` and to group GID 1000 (`foo` group in `group` file).
- **Integration role**: Source of truth for login name change (`usermod -l` path) and identity mapping before supplementary-group mutations.
- **Risks/observations**: Rename operations can miss correlated attributes (home/mail/spool naming), so this fixture helps isolate “rename login only” behavior.
- **Study notes**: After test action, confirm account name change propagates while UID/GID stability is preserved unless explicitly requested otherwise.

### `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/data/shadow`
- **Purpose**: Seed `/etc/shadow` authentication/aging data matching the passwd fixture.
- **Important symbols/config**: `foo2:!:` indicates locked password; many system accounts use `*`; root has a hash. Standard aging fields present.
- **Dependencies**: Must remain keyed by the same login names as `passwd`; rename must keep passwd/shadow username keys synchronized.
- **Integration role**: Ensures `usermod` rename path updates shadow username records in addition to group membership files.
- **Risks/observations**: Any username divergence between `passwd` and `shadow` can break authentication/account tooling.
- **Study notes**: Validate renamed shadow key exists exactly once, retains lock/aging fields, and old key `foo2` is removed.

