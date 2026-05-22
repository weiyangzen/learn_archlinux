# Research: sources/arch-packaging/packages/openssh/sshd.pam

## Purpose
PAM policy for `sshd`, delegating auth/account/password/session handling to Arch’s shared remote-login stack.

## Important symbols/config
- Uses `include system-remote-login` for all four PAM phases: `auth`, `account`, `password`, `session`.

## Dependencies
Depends on system PAM configuration providing `system-remote-login` include target.

## Integration role
Keeps sshd authentication policy centralized with distro-wide remote login defaults.

## Risks
- Changes in `system-remote-login` propagate directly to SSH access behavior.
- Missing/broken include target can block logins.

## Study notes
Same file is installed both as active config and factory baseline.
