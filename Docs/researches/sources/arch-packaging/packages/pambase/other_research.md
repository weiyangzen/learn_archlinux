# Research: sources/arch-packaging/packages/pambase/other

- Purpose: Fallback PAM policy for services lacking explicit service-specific PAM configuration.
- Important symbols/config: For `auth`, `account`, `password`, `session`: `required pam_deny.so` plus `required pam_warn.so`.
- Dependencies: PAM stack modules `pam_deny` and `pam_warn`.
- Integration role: Secure default-deny guardrail in `/etc/pam.d/other`, preventing silent auth bypass for undefined service policies.
- Risks: If service PAM configs are missing/misnamed, access will fail hard (intended), potentially causing operational lockouts until corrected.
- Study notes: `pam_warn` ensures audit visibility while `pam_deny` enforces rejection.
