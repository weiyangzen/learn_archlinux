# Research: sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/config/etc/pam.d/chsh

Source group: `group-004819-b811684a60c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/config/etc/pam.d/chsh`

**Purpose**
- PAM service policy for `chsh` in a Shadow test fixture.
- Models authentication/account/session gating for shell-change operations, likely to isolate `chsh` behavior in test scenario `13_chsh_warning_non_executable`.

**Important symbols / configuration**
- `auth required pam_shells.so`
  - Enforces that the user’s current shell is in `/etc/shells`; failure is fatal (`required`).
- `auth sufficient pam_rootok.so`
  - Allows root to pass auth without password prompt (`sufficient`).
- `@include common-auth`
- `@include common-account`
- `@include common-session`
  - Pull in shared PAM stacks for standard auth/account/session handling.

**Dependencies**
- PAM runtime and parser support for service files.
- Modules: `pam_shells.so`, `pam_rootok.so`.
- Included stack files: `/etc/pam.d/common-auth`, `common-account`, `common-session`.
- `/etc/shells` content materially affects auth path.

**Integration role**
- Serves as test-controlled PAM input for `chsh` in Shadow’s test suite.
- Combines a strict shell policy (`pam_shells`) with privileged bypass (`pam_rootok`) before handing off to common system policies.

**Risks / edge cases**
- Test portability risk: `@include common-*` is distro/layout dependent and may not exist in minimal test environments.
- Behavior sensitivity to module ordering/control flags (`required` then `sufficient`).
- If module files are missing or differently configured, failures may reflect PAM environment issues rather than `chsh` logic under test.

**Study notes**
- Verify expected auth flow in this case: non-root should hit `pam_shells` and shared auth; root should short-circuit via `pam_rootok`.
- Cross-check companion test assets (`/etc/shells`, passwd/shadow fixtures, target shell binary mode bits) to understand why this case is specifically “warning_non_executable.”

