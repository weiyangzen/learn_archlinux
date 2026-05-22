# Research: sources/arch-packaging/packages/pambase/system-services

- Purpose: PAM policy baseline for non-login service contexts.
- Important symbols/config: `auth sufficient pam_permit.so`; `account include system-auth`; session chain includes `pam_loginuid` (optional), `pam_limits` (required), `pam_unix` (required), `pam_permit` (optional), and required `pam_env`.
- Dependencies: PAM modules `pam_permit`, `pam_loginuid`, `pam_limits`, `pam_unix`, `pam_env`, plus transitively `system-auth` for account checks.
- Integration role: Separates service authentication/session handling from interactive login stack while still sharing account policy.
- Risks: `auth sufficient pam_permit.so` allows auth success at this layer by design; safe operation assumes service-specific access control exists elsewhere.
- Study notes: Useful as a permissive service foundation, but downstream service PAM files must be audited for least privilege.
