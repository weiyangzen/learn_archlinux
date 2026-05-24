# Research: sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/config/etc/gshadow

Source group: `group-007439-30a7b0ad821a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` usertools test case (`33_usermod-u_existing_UID`), providing baseline supplementary groups and GID namespace.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `adm`, etc.) with low GIDs.
  - Test principals: `foo:x:1000:` and `foo2:x:1001:`.
  - `foo` is present in several supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`), creating non-trivial membership state.
- **Dependencies**:
  - Must align with usernames from `passwd`.
  - Should correspond with `gshadow` group names/membership/admin fields.
- **Integration role**:
  - Provides group-side state before `usermod` actions; useful for verifying UID-change behavior does not corrupt group membership records.
- **Risks**:
  - Cross-file membership drift (vs `gshadow`) can cause ambiguous failures if test expects strict consistency.
  - Hardcoded legacy distro groups/GIDs make fixtures sensitive to parser/validation strictness changes.
- **Study notes**:
  - Focus on how `foo`/`foo2` identities propagate through supplemental groups when UID operations are attempted.
  - Check whether harness normalizes or tolerates `group`/`gshadow` mismatches.

### `sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/config/etc/gshadow`
- **Purpose**: Secure group database fixture complementing `group`, including password/admin/member fields.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (no valid group password); some use `x` (`crontab`, `Debian-exim`).
  - `foo` appears in selected admin/member slots (for example `disk:*:foo:`, `fax:*:foo:foo`, `cdrom:*:foo:foo`).
- **Dependencies**:
  - Group names must map to `group`.
  - Member/admin usernames must exist in `passwd`.
- **Integration role**:
  - Lets tests validate that account-modification tooling preserves or updates shadow-group metadata correctly.
- **Risks**:
  - Intentional or accidental divergence from `group` membership (e.g., `tty`, `disk`, `users`) can mask root cause unless assertions are explicit.
  - Mixed `*` vs `x` password markers may trigger behavior differences in strict tools.
- **Study notes**:
  - Compare post-test `group` and `gshadow` together, not independently.
  - Track whether UID-related operations should affect this file at all (typically name-based memberships remain stable).

### `sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/config/etc/passwd`
- **Purpose**: Primary account fixture defining usernames, UIDs, primary GIDs, homes, and shells.
- **Important symbols/config**:
  - Test users: `foo` (`UID/GID 1000`) and `foo2` (`UID/GID 1001`).
  - System/service users occupy common low UIDs; `nobody` at `65534`.
  - Many non-login shells (`/bin/false` for `foo`, `foo2`, `Debian-exim`) reduce side effects.
- **Dependencies**:
  - Usernames must match `shadow`.
  - Primary GIDs should exist in `group`.
- **Integration role**:
  - Core dataset for `usermod -u` conflict scenario: existing UID occupancy (`foo2` at 1001) is central to “existing UID” semantics.
- **Risks**:
  - If test mutates UID/GID without synchronizing related files, fixture integrity may break.
  - Assumptions about default system accounts can vary across environments/tools.
- **Study notes**:
  - Verify which account is target of `usermod -u` and which UID is considered “already existing.”
  - Observe whether primary GID handling is in scope or explicitly out of scope for this case.

### `sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/config/etc/shadow`
- **Purpose**: Password/aging fixture paired with `passwd`.
- **Important symbols/config**:
  - `root` has a real hash (`$1$...`); many system accounts use `*` (disabled login).
  - `Debian-exim`, `foo`, `foo2` use `!` (locked password).
  - Aging fields are mostly uniform (`12977:0:99999:7`), minimizing unrelated variance.
- **Dependencies**:
  - One-to-one username mapping with `passwd`.
- **Integration role**:
  - Supports account modification tests while keeping authentication state deterministic; UID-focused operations should generally leave password-aging data unchanged.
- **Risks**:
  - Any unintended edits here during UID operations indicate regression in file-update targeting.
  - Legacy hash format (`$1$`, MD5 crypt) may be flagged by modern policy checks, though acceptable for fixture use.
- **Study notes**:
  - In result validation, treat changes to `shadow` as suspicious unless test explicitly expects them.
  - Use this file as a control surface to detect over-broad rewrite behavior by usermod tooling.

