# Research: sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config/etc/gshadow

Source group: `group-008119-a10435724429`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config/etc/group`
- **Purpose**: Fixture `group` database for a `usermod` test case (directory name suggests invalid `-e`/expire-date input handling).
- **Important symbols/config**: Standard Debian-like system groups plus test user/group `foo` (`GID 1000`). `foo` is in multiple supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Parsed together with `gshadow`; names/GIDs must align with `passwd` primary groups and with `usermod` group-write logic.
- **Integration role**: Baseline group membership state before/after test command; enables assertions about whether invalid `usermod` args leave group files unchanged.
- **Risks**: Cross-file membership drift is present (some memberships differ vs `gshadow`), so tests may be sensitive to implementation rules for reconciling `group` and `gshadow`.
- **Study notes**: Check whether test expects strict consistency checks or tolerant behavior when only one of `group`/`gshadow` lists a member.

### `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture (`gshadow`) paired with `group`.
- **Important symbols/config**: Many `*` password fields (locked/no group password), but `crontab` and `Debian-exim` use `x`; admin/member columns intentionally vary (`fax:*:foo:foo`, `cdrom:*:foo:foo`, etc.).
- **Dependencies**: Consumed with `group` by shadow-utils group update code; format is `group:passwd:admins:members`.
- **Integration role**: Lets test cover whether `usermod` touches only intended account-expiry fields and does not corrupt privileged group metadata.
- **Risks**: Deliberate inconsistencies vs `group` (`tty`, `users`, `cdrom`, etc.) can trigger edge paths; brittle if parser/normalizer behavior changes between versions.
- **Study notes**: Validate whether test harness compares full-file equality or only targeted fields, because mismatch normalization could cause false failures.

### `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config/etc/passwd`
- **Purpose**: Account identity fixture for the same test scenario.
- **Important symbols/config**: System accounts plus `foo:x:1000:1000::/home/foo:/bin/false`; primary group linkage requires `group` entry `foo:x:1000:`.
- **Dependencies**: Must remain coherent with `shadow` (same usernames) and `group` (GID references).
- **Integration role**: Provides the account target set for `usermod`; especially the `foo` user likely used for option-validation behavior.
- **Risks**: Any UID/GID/name mismatch with `shadow`/`group` can shift failure mode away from “invalid `-e` value” into unrelated parse/update errors.
- **Study notes**: Track whether test invokes `usermod` on `foo` and asserts no mutation of non-expiry fields in `passwd`.

### `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config/etc/shadow`
- **Purpose**: Password-aging/expiry fixture where `usermod -e` effects should land.
- **Important symbols/config**: `foo:blahblah:12977:0:99999:7::2:` has explicit account expiry day `2` (very old epoch-relative date), plus `Debian-exim:!` locked password; field layout follows shadow aging columns.
- **Dependencies**: Must match `passwd` usernames; modified by `usermod` when processing expiration options.
- **Integration role**: Primary verification target for this case: invalid `-e` input should fail and preserve expected `shadow` state.
- **Risks**: Non-crypt placeholder hash (`blahblah`) and extreme expiry value may interact with strict validators; parser differences could alter expected error path.
- **Study notes**: Focus assertions on return code/error text and whether `foo`’s expiry field remains unchanged after invalid input.

