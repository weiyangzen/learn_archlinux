# Research: sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config/etc/gshadow

Source group: `group-008143-87242e317563`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `usermod` “change shell” test case; establishes group database state before mutation.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `adm`, etc.) plus test user group `foo:x:1000:`.
  - Supplemental memberships for `foo` appear in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`), useful for detecting unintended membership side effects.
- **Dependencies**: Consumed alongside `gshadow`, `passwd`, `shadow` by shadow-utils test harness and NSS/group parsers.
- **Integration role**: For a shell-change scenario, this file should typically remain unchanged; acts as a regression guard against accidental group edits.
- **Risks**:
  - Minor `group`/`gshadow` membership mismatches (e.g., `users` has `foo` here but not in `gshadow`) can expose sync/merge behavior differences.
  - Parser assumptions about ordering or duplicate semantics could make tests brittle across platforms.
- **Study notes**: Track whether post-test assertions check byte-for-byte equality vs semantic equality; that determines how sensitive this fixture is to formatting/member-order rewrites.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config/etc/gshadow`
- **Purpose**: Baseline `/etc/gshadow` fixture paired with `group` for secure group metadata in the same test scenario.
- **Important symbols/config**:
  - Most entries use locked group passwords (`*`), with some `x` entries (`crontab`, `Debian-exim`).
  - Admin/member fields vary (`fax:*:foo:foo`, `cdrom:*:foo:foo`, etc.), giving coverage for populated optional columns.
- **Dependencies**: Logical companion to `/etc/group`; tooling may validate cross-file consistency when group-aware operations run.
- **Integration role**: In a shell-only `usermod` operation, expected to be inert; helps confirm no collateral writes to group security DB.
- **Risks**:
  - Intentional or accidental divergence from `group` can trigger repair behavior in some utilities, masking shell-change-only intent.
  - Empty vs populated admin/member fields may affect normalization output if files are rewritten.
- **Study notes**: Good fixture for checking whether test framework permits benign `group`/`gshadow` divergence or enforces strict sync.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config/etc/passwd`
- **Purpose**: Primary account database fixture; central target for `usermod -s` style shell changes.
- **Important symbols/config**:
  - Test subject likely `foo:x:1000:1000::/home/foo:/bin/false`.
  - Mix of service users with `/bin/sh` and restricted shells (`Debian-exim` `/bin/false`, `foo` `/bin/false`) provides comparison points.
- **Dependencies**: Must align with `shadow` usernames and UID/GID references in `group`/`gshadow`.
- **Integration role**: This is the file expected to change when shell is updated; other files should usually remain stable.
- **Risks**:
  - Shell path validation behavior depends on `usermod` options and system policy (`/etc/shells` checks may apply in some modes).
  - Rewriting logic can unintentionally alter formatting/order if test compares raw file text.
- **Study notes**: Focus assertions on `foo`’s final shell field and verify no mutation of unrelated accounts.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config/etc/shadow`
- **Purpose**: Password aging/authentication fixture corresponding to `passwd`; included to keep account DB complete during `usermod` runs.
- **Important symbols/config**:
  - `foo:blahblah:...` provides a non-locked test password entry.
  - `Debian-exim:!` shows locked password state; many service accounts use `*`.
  - Standard aging tuple fields (`lastchg:min:max:warn`) are populated uniformly.
- **Dependencies**: Username parity with `passwd` is required; shadow-utils often load both DBs even for non-password operations.
- **Integration role**: Usually not the mutation target for shell changes, but presence prevents partial-account edge cases in tooling.
- **Risks**:
  - If `usermod` implementation unnecessarily rewrites shadow entries, tests may detect unintended side effects.
  - Non-hashed placeholder (`blahblah`) is fine for fixtures but unsuitable outside test context.
- **Study notes**: Validate that shell-change path does not alter password hash/aging fields for `foo` or any service account.

