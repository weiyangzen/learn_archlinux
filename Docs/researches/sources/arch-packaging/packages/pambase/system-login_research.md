# Research: sources/arch-packaging/packages/pambase/system-login

- Purpose: Main interactive login PAM stack, combining prechecks, shared auth policy, and session setup modules.
- Important symbols/config: `pam_shells` and `pam_nologin` auth gates; `pam_access` account ACL enforcement; `include system-auth` in auth/account/password/session; session modules `pam_loginuid`, `pam_keyinit force revoke`, `pam_lastlog2 silent`, `pam_motd`, `pam_mail dir=/var/spool/mail standard quiet`, `pam_umask`; optional `-pam_systemd`; required trailing `pam_env`.
- Dependencies: Relies heavily on `system-auth`; requires multiple PAM modules from `pam` package set.
- Integration role: Shared login policy consumed by both `system-local-login` and `system-remote-login` wrappers.
- Risks: Misordered modules can alter account checks/audit/session semantics; optional `-pam_systemd` means systemd session management may be skipped if module unavailable.
- Study notes: Acts as policy hub where user-facing login hardening and environment/session initialization are centralized.
