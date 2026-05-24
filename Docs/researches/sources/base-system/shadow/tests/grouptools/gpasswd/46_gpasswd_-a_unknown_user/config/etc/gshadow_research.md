# Research: sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/config/etc/gshadow

Source group: `group-005919-f2a1797712ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for test `46_gpasswd_-a_unknown_user`; defines valid groups and current memberships before invoking `gpasswd -a`.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Real member target present: `foo` appears in several groups (`adm`, `lp`, `fax`, `floppy`, `users`) and has its own primary group `foo:x:1000:`.
  - System groups and Debian-style defaults are populated (`root`, `daemon`, `nogroup`, `Debian-exim`, etc.).
- **Dependencies**: Must be interpreted together with `passwd` (user existence/UID mapping) and `gshadow` (shadow group metadata).
- **Integration role**: Primary writable group membership source for `gpasswd`; test likely checks behavior when adding a **nonexistent user** to a group.
- **Risks**:
  - If a username accidentally exists in `passwd`, this case stops being “unknown user.”
  - Group/gshadow inconsistencies can affect expected outcomes depending on tool sync behavior.
- **Study notes**: Verify target group used by the test script and whether file must remain unchanged after command failure.

### `config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture; controls secure/admin/member fields used by `gpasswd`.
- **Important symbols/configuration**:
  - Format: `group:password:admins:members`.
  - Most entries locked (`*`), some use `x` (`crontab`, `Debian-exim`), and some include explicit admins/members (`fax`, `cdrom`).
  - `foo:*::` exists, matching group name presence.
- **Dependencies**: Coupled to `/etc/group`; `gpasswd` may update both files atomically/consistently.
- **Integration role**: Ensures test exercises real dual-file update path, not only `/etc/group`.
- **Risks**:
  - Existing mismatches vs `group` (e.g., membership differences) can mask or complicate assertions if test expects strict parity.
  - Password markers (`*`, `x`) may trigger code paths unrelated to unknown-user handling.
- **Study notes**: Check whether the harness validates both files post-run or only command exit/error text.

### `config/etc/passwd`
- **Purpose**: User account fixture used to determine whether a user passed to `gpasswd -a` is known.
- **Important symbols/configuration**:
  - Standard entries plus test account: `foo:x:1000:1000::/home/foo:/bin/false`.
  - Many service/system accounts retained for realism.
- **Dependencies**: Queried by `gpasswd` user lookup (typically local files in this test environment).
- **Integration role**: Defines the existence boundary: `foo` is valid; any other injected test username can be treated as unknown.
- **Risks**:
  - If NSS resolution is not isolated to fixture files, host users could interfere with “unknown” semantics.
- **Study notes**: Confirm harness isolation/chroot or env vars that force lookups to this `config/etc/passwd`.

### `config/etc/shadow`
- **Purpose**: Password-shadow fixture for account completeness; supports consistent passwd/shadow pairing in test root.
- **Important symbols/configuration**:
  - Format includes aging fields; most system users use `*`, while `Debian-exim` and `foo` use `!` (locked).
  - `root` has a hashed password entry; others mostly non-login/locked.
- **Dependencies**: Paired with `passwd`; usually not directly modified by `gpasswd` but relevant for full account DB validity.
- **Integration role**: Stabilizes test environment so account tooling doesn’t fail due to malformed or missing shadow records.
- **Risks**:
  - Not central to unknown-user logic; however malformed entries could cause unrelated lookup/auth library errors.
- **Study notes**: Treat as environmental support fixture; focus assertions on group/gshadow changes and error handling for unknown user.

