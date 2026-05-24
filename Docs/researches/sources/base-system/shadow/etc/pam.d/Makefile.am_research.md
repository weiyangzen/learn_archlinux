# Research: sources/base-system/shadow/etc/pam.d/Makefile.am

Source group: `group-004427-218fad501d19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/etc/pam.d/Makefile.am`
- **Purpose**: Automake stub for packaging/installing PAM service files in `etc/pam.d`, mainly for `make dist` and conditional install.
- **Important symbols/config**:
  - `pamd_files`: base list (`chpasswd`, `chfn`, `chsh`, `login`, `newusers`, `passwd`).
  - `if USE_PAM`: installs to `$(sysconfdir)/pam.d` via `pamd_DATA`.
  - `if WITH_SU`: appends `su`.
  - `EXTRA_DIST = $(pamd_files)`: ensures files are shipped in tarball.
- **Dependencies**: Autotools conditionals `USE_PAM`, `WITH_SU`; install path via `sysconfdir`.
- **Integration role**: Build-time switchboard controlling which PAM policy files are distributed/installed.
- **Risks**:
  - `groupmems` file exists in this work item but is **not** listed in `pamd_files`, so likely not distributed/installed by this make fragment.
- **Study notes**: Verify where `groupmems` is handled (another makefile or packaging layer), and whether `WITH_SU` is expected default in target distro.

## `sources/base-system/shadow/etc/pam.d/chfn`
- **Purpose**: PAM policy for `chfn`.
- **Important symbols/config**:
  - `auth sufficient pam_rootok.so`: root bypasses further auth.
  - `account required pam_permit.so`: unconditional account success.
  - `password include system-auth`: defers password stack to shared policy.
- **Dependencies**: `pam_rootok.so`, `pam_permit.so`, shared `system-auth`.
- **Integration role**: Thin wrapper delegating core auth logic to distro-wide `system-auth`.
- **Risks**: Heavy reliance on `system-auth`; local file does little account control beyond permit.
- **Study notes**: Compare with distro baseline to confirm intended `pam_permit` usage for account phase.

## `sources/base-system/shadow/etc/pam.d/chpasswd`
- **Purpose**: PAM policy for `chpasswd`.
- **Important symbols/config**: Same structure as `chfn` (`pam_rootok`, `pam_permit`, `password include system-auth`).
- **Dependencies**: Same module/shared-stack dependencies.
- **Integration role**: Shared-policy delegation for batch password changes.
- **Risks**: Security posture largely inherited from `system-auth`; account phase always permits.
- **Study notes**: Confirm whether non-root invocation paths are expected and how `system-auth` enforces them.

## `sources/base-system/shadow/etc/pam.d/chsh`
- **Purpose**: PAM policy for `chsh`.
- **Important symbols/config**: Same 3-line model (`pam_rootok`, `pam_permit`, include `system-auth` for password).
- **Dependencies**: `pam_rootok.so`, `pam_permit.so`, `system-auth`.
- **Integration role**: Minimal service policy; centralized behavior in shared stack.
- **Risks**: Any misconfiguration in `system-auth` immediately affects shell-change auth.
- **Study notes**: Check whether shell allow/deny logic is enforced outside PAM (e.g., `/etc/shells`) in target flow.

## `sources/base-system/shadow/etc/pam.d/groupmems`
- **Purpose**: PAM policy for `groupmems`.
- **Important symbols/config**: Same pattern (`pam_rootok` sufficient, `pam_permit` required, `password include system-auth`).
- **Dependencies**: Same PAM modules and shared stack.
- **Integration role**: Service-level hook for group membership utility auth.
- **Risks**:
  - Packaging/build risk: not present in `Makefile.am` `pamd_files`, so may be orphaned.
- **Study notes**: Trace whether this file is consumed/installed by another build or distro packaging script.

## `sources/base-system/shadow/etc/pam.d/login`
- **Purpose**: Full PAM stack for interactive `login`.
- **Important symbols/config**:
  - `auth required pam_securetty.so`: root login restricted to secure TTYs.
  - `auth/account/password include system-auth`: central stack reuse.
  - `account required pam_nologin.so`: blocks non-root when `nologin` is active.
  - SELinux session close/open lines with bracketed control flags.
  - `session required pam_loginuid.so`; optional `pam_console.so`.
- **Dependencies**: `pam_securetty`, `pam_nologin`, `pam_selinux`, `pam_loginuid`, `pam_console`, `system-auth`.
- **Integration role**: Entry-point policy combining local hard checks with shared auth/session policy.
- **Risks**:
  - Module availability mismatch (`pam_console.so`, SELinux modules) can affect session behavior.
  - Control-flag expressions are sensitive; small edits can alter failure handling.
- **Study notes**: Validate module presence in target system and confirm SELinux/loginuid expectations for non-SELinux deployments.

## `sources/base-system/shadow/etc/pam.d/newusers`
- **Purpose**: PAM policy for `newusers`.
- **Important symbols/config**: Same simplified stack (`pam_rootok`, `pam_permit`, `password include system-auth`).
- **Dependencies**: Same as other shadow admin tools.
- **Integration role**: Delegated auth policy for bulk user creation/password setup.
- **Risks**: Account stage is permissive by design; enforcement depends on caller privileges and shared stack.
- **Study notes**: Confirm operational model (typically privileged execution) to assess practical exposure.

## `sources/base-system/shadow/etc/pam.d/passwd`
- **Purpose**: PAM policy for `passwd`.
- **Important symbols/config**:
  - `auth include system-auth`
  - `account include system-auth`
  - `password include system-auth`
- **Dependencies**: Entirely depends on `system-auth`.
- **Integration role**: Pure delegation; no service-specific overrides.
- **Risks**: Any `system-auth` regression directly impacts password change path.
- **Study notes**: Review `system-auth` for password quality/history/lockout behavior, since this file adds none locally.

## `sources/base-system/shadow/etc/pam.d/su`
- **Purpose**: PAM policy for `su` privilege switching.
- **Important symbols/config**:
  - `auth sufficient pam_rootok.so`: root bypass.
  - Active `auth required pam_wheel.so use_uid`: requires wheel-group membership.
  - Commented alternative trust mode for wheel (`trust use_uid`).
  - Includes `system-auth` for auth/account/password/session.
  - SELinux close/open session hooks; optional `pam_xauth.so`.
- **Dependencies**: `pam_rootok`, `pam_wheel`, `pam_selinux`, `pam_xauth`, `system-auth`.
- **Integration role**: Enforces local authorization gate (`wheel`) before shared auth flow.
- **Risks**:
  - Behavior depends on `wheel` group population; misgrouping can lock out intended admins.
  - Enabling the commented trust line would materially weaken auth for wheel users.
- **Study notes**: Confirm intended admin model (strict wheel gate vs trusted wheel) and audit group membership policy.

