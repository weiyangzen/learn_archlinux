# Research: sources/arch-packaging/packages/pambase/system-auth

- Purpose: Core shared PAM authentication/account/password/session policy included by other login/service stacks.
- Important symbols/config: `pam_faillock` preauth/authfail/authsucc sequence; optional `pam_systemd_home` checks (prefixed with `-` for fail-open when module unavailable); `pam_unix` for auth/account/password/session; `pam_time` account restriction; `pam_limits` in session; `pam_env` required in auth and session.
- Dependencies: PAM modules `pam_faillock`, `pam_systemd_home`, `pam_unix`, `pam_time`, `pam_limits`, `pam_env`, `pam_permit`.
- Integration role: Reusable policy nucleus for `system-login` and indirectly local/remote login wrappers plus `system-services` account flow.
- Risks: Ordering/control-flag changes can weaken lockout behavior or cause unintended authentication denial; `nullok` permits empty-password acceptance where account configuration allows it.
- Study notes: Comments document optional stricter `requisite` behavior and implications of removing `pam_faillock authsucc`.
