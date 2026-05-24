# Research: sources/base-system/shadow/tests/newusers/36_create_user_encrypted/data/newusers.list

Source group: `group-006731-408e4845f539`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/36_create_user_encrypted/data/group)
- **Purpose**: Baseline expected `/etc/group` state for the `newusers` encrypted-user creation test.
- **Important symbols/config**: `foo:x:1000:` confirms creation of a new primary group for user `foo`; system groups keep fixed GIDs (`root` 0, `users` 100, `nogroup` 65534, etc.).
- **Dependencies**: Must stay consistent with `passwd` (user’s primary GID), `gshadow` (matching group names), and `newusers.list` input.
- **Integration role**: Used as golden test data to verify group database updates after `newusers` runs.
- **Risks**: Hard-coded distro-style group inventory/GIDs can be brittle across environments; mismatch with `passwd`/`gshadow` would indicate partial or broken account provisioning.
- **Study notes**: Focus on whether only `foo` is newly introduced and legacy groups remain unchanged.

### [gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/36_create_user_encrypted/data/gshadow)
- **Purpose**: Expected `/etc/gshadow` companion state for the same test.
- **Important symbols/config**: Mostly `*` locked group passwords; `crontab` and `Debian-exim` use `x`; `foo:*::` added for new group.
- **Dependencies**: One-to-one group-name alignment with `group`; format compatibility with shadow-utils parsing.
- **Integration role**: Verifies secure-group metadata is updated alongside `/etc/group` when adding `foo`.
- **Risks**: Inconsistent entries between `group` and `gshadow` can cause group-management failures or test false negatives.
- **Study notes**: Check that `foo` appears in both files with expected locked/no-member defaults.

### [newusers.list](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/36_create_user_encrypted/data/newusers.list)
- **Purpose**: Input fixture for `newusers`, describing one user to create.
- **Important symbols/config**: `foo:fo9LtdQDLJ8Fs:::User Foo - Gecos Field::/bin/sh` supplies pre-encrypted password hash, gecos, and shell; blank fields rely on defaults for UID/GID/home policy.
- **Dependencies**: Parsed by `newusers`; expected outputs reflected in `passwd` and `shadow`.
- **Integration role**: Primary test driver for “create user with encrypted password”.
- **Risks**: Field-position sensitivity (colon-delimited format) is high; malformed or ambiguous blanks can alter default behavior.
- **Study notes**: Validate that encrypted password is preserved verbatim into `shadow` (not re-hashed).

### [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/36_create_user_encrypted/data/passwd)
- **Purpose**: Expected `/etc/passwd` result after processing `newusers.list`.
- **Important symbols/config**: New account `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`; password placeholder `x` indicates real hash stored in `shadow`.
- **Dependencies**: `foo` UID/GID ties to `group`; gecos/shell from `newusers.list`; shadow entry must exist.
- **Integration role**: Confirms identity/account metadata creation independent of password storage.
- **Risks**: Empty home field for `foo` may be intentional test behavior but can be nonstandard operationally.
- **Study notes**: Compare exact field propagation from input (gecos/shell) and expected default UID/GID assignment.

### [shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/36_create_user_encrypted/data/shadow)
- **Purpose**: Expected `/etc/shadow` output proving encrypted password handling.
- **Important symbols/config**: `foo:fo9LtdQDLJ8Fs:@TODAY@:0:99999:7:::`; `@TODAY@` is a test token placeholder for current day number, while hash is carried through unchanged.
- **Dependencies**: Password hash originates from `newusers.list`; account name must match `passwd`.
- **Integration role**: Core assertion file for this test case: encrypted credential is accepted as-is and aging fields are initialized.
- **Risks**: Date token replacement logic can make tests time-sensitive; crypt-hash algorithm assumptions may vary by build/runtime crypt backend.
- **Study notes**: Key check is literal hash equality and correct substitution of `@TODAY@`, not just user presence.

