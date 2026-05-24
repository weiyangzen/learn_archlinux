# Research: sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/config/etc/pam.d/chsh

Source group: `group-004815-a9037b8cf71e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/config/etc/pam.d/chsh`

**Purpose**
- PAM policy for Shadow’s `chsh` service in this test fixture.
- Defines who can authenticate and under what conditions shell changes are allowed.

**Important symbols / configuration**
- `auth required pam_shells.so`
  - Enforces that the user’s **current shell** must be listed in `/etc/shells` before allowing shell change flow.
- `auth sufficient pam_rootok.so`
  - Allows `root` to pass auth immediately without password prompt.
- `@include common-auth`, `@include common-account`, `@include common-session`
  - Pulls in system-wide PAM stacks for authentication, account checks, and session handling.
- Control flags used:
  - `required`: module must succeed overall.
  - `sufficient`: success can short-circuit remaining auth modules (if no prior required failure).

**Dependencies**
- PAM runtime and module availability:
  - `pam_shells.so`
  - `pam_rootok.so`
- External files / stacks:
  - `/etc/shells`
  - Included PAM files: `common-auth`, `common-account`, `common-session`.

**Integration role in this test**
- Acts as the test-specific `chsh` PAM configuration under `tests/chsh/.../config/etc/pam.d/chsh`.
- Supports scenarios around shell validation behavior (including cases where shell metadata is missing/misaligned in fixture state).

**Risks / edge behavior**
- If `/etc/shells` is incomplete or missing expected entries, non-root users may be blocked from changing shells.
- Behavior depends on included `common-*` stacks; distro differences in those files can alter outcomes.
- `pam_rootok.so` being `sufficient` may bypass later auth checks for root by design.

**Study notes**
- For debugging test outcomes, inspect effective `/etc/shells` in fixture first, then confirm included `common-*` files resolved in the test environment.
- PAM control-flow ordering here is significant: `pam_shells.so` is evaluated before root short-circuit logic.

