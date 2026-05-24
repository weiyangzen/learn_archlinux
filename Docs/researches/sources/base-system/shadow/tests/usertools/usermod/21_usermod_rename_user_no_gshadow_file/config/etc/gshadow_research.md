# Research: sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/config/etc/gshadow

Source group: `group-008095-61fbbf000a47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `usermod` rename test, defining secondary group memberships that may need username rewrites.
- **Important symbols/config**: Standard `name:x:GID:members` format. `foo` is explicitly listed in multiple member lists (`adm`, `lp`, `fax`, `floppy`, `users`) and has a primary private group `foo:x:1000:`.
- **Dependencies**: Must stay aligned with `passwd` (`foo` UID/GID 1000) and, if used, `gshadow` group names/membership semantics.
- **Integration role**: Provides the source of truth for visible supplementary memberships that `usermod -l` should migrate from old username to new username.
- **Risks**: Rename logic can miss comma-separated member rewrites, especially with many groups and mixed memberships (`root,foo` ordering cases).
- **Study notes**: Track every `foo` token in member fields before/after rename; verify group name `foo` (group entry) is distinct from member references.

### `config/etc/gshadow`
- **Purpose**: Shadow-group fixture for privileged/admin/member metadata tied to groups during rename behavior.
- **Important symbols/config**: `name:passwd:admins:members` layout, mostly `*` locked group passwords; some entries include `foo` in admin/member columns (`tty`, `disk`, `fax`, `cdrom`, `floppy`), while others are empty.
- **Dependencies**: Should correspond to `group` by group name; member/admin references may need username rewrites when `foo` is renamed.
- **Integration role**: Exercises whether `usermod` updates gshadow references consistently, or gracefully handles absence (test name suggests a no-gshadow scenario may be simulated by harness steps).
- **Risks**: `group` and `gshadow` membership asymmetries can expose parser/update edge cases; failure to update one file can desynchronize auth/group tooling.
- **Study notes**: Compare `group` vs `gshadow` for each group containing `foo`; identify intentional inconsistencies as potential robustness checks.

### `config/etc/passwd`
- **Purpose**: Account identity fixture; primary username record for rename operation.
- **Important symbols/config**: `foo:x:1000:1000::/home/foo:/bin/false` is the target account. System users use low UIDs; `Debian-exim` present as service account.
- **Dependencies**: Must align with `shadow` by login name and with `group` by primary GID (`1000`).
- **Integration role**: `usermod -l` should change login name here while preserving UID/GID/home/shell unless explicitly modified.
- **Risks**: Partial rename can break NSS/account resolution if `passwd` updates but `shadow`/group references do not.
- **Study notes**: Validate post-rename record key change only (name field), with numeric IDs and home path unchanged unless test expects otherwise.

### `config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired to `passwd` accounts, including `foo`.
- **Important symbols/config**: `foo:!:` indicates locked password; most non-root accounts are locked (`*`/`!`). Root has a hash and standard aging fields.
- **Dependencies**: One-to-one name key with `passwd`; rename must update the `foo` entry key in `shadow`.
- **Integration role**: Confirms `usermod` propagates login rename into secure auth database, not just public account file.
- **Risks**: Missing shadow rename causes login/auth mismatch (`passwd` name not found in `shadow`), potentially breaking account operations.
- **Study notes**: After rename, ensure exactly one entry exists for old/new login, with aging/hash fields preserved byte-for-byte except username key.

