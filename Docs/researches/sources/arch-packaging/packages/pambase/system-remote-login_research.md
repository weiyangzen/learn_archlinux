# Research: sources/arch-packaging/packages/pambase/system-remote-login

- Purpose: Remote login PAM entrypoint delegating all control groups to `system-login`.
- Important symbols/config: `auth/account/password/session` each set to `include system-login`.
- Dependencies: Fully dependent on `/etc/pam.d/system-login` behavior.
- Integration role: Provides a dedicated service name for remote login paths while reusing one canonical login policy.
- Risks: No independent safeguards beyond `system-login`; regressions there affect remote authentication immediately.
- Study notes: File is structurally identical to `system-local-login`, preserving local/remote policy parity.
