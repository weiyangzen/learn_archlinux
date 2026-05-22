# Research: sources/arch-packaging/packages/pambase/system-local-login

- Purpose: Local login PAM entrypoint delegating all stages to `system-login`.
- Important symbols/config: Four `include system-login` lines for `auth`, `account`, `password`, `session`.
- Dependencies: Direct dependency on `/etc/pam.d/system-login` policy definition.
- Integration role: Thin indirection layer allowing local-login consumers to target a stable service name while inheriting shared login rules.
- Risks: Any breakage in `system-login` propagates fully to local login paths.
- Study notes: Content is intentionally minimal and currently identical to `system-remote-login`.
