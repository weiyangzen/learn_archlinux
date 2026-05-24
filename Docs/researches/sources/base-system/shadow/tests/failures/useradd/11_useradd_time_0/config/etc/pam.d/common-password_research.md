# Research: sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/pam.d/common-password

Source group: `group-005505-b230926babec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/pam.d/common-password`

### Purpose
PAM `common-password` policy fixture used by this Shadow test scenario. It defines the password-change stack that service-specific PAM files can include, mirroring a Debian/Ubuntu-style default.

### Important Symbols / Configuration
- `password [success=1 default=ignore] pam_unix.so obscure sha512`
  - Primary password backend.
  - `sha512`: hash algorithm choice.
  - `obscure`: local complexity checks in `pam_unix`.
  - Control flag `[success=1 ...]` skips the next rule on success.
- `password requisite pam_deny.so`
  - Immediate failure if reached.
- `password required pam_permit.so`
  - Ensures a non-error success path when prior modules only “jump” and do not set success.
- Comments indicate expected management by `pam-auth-update`, with “Primary” and “Additional” block structure.

### Dependencies
- PAM framework (`libpam`) and these modules must exist in runtime:
  - `pam_unix.so`
  - `pam_deny.so`
  - `pam_permit.so`
- Indirect dependency on service PAM files that `include` this file.

### Integration Role
Acts as shared password-policy config in the test root/config tree. It provides deterministic PAM behavior for password operations during test execution, rather than relying on host PAM state.

### Risks
- Environment drift if module versions/options differ from assumed distro defaults.
- `sha512`/`obscure` are legacy-ish policy choices; modern hosts may prefer stronger/default alternatives, causing behavior differences if compared to real systems.
- If included incorrectly (or not included), test outcomes could silently diverge.

### Study Notes
- Key control-flow pattern to remember:
  1. Try `pam_unix`; on success jump over `pam_deny`.
  2. If not successful, hit `pam_deny` and fail.
  3. `pam_permit` stabilizes return codes for stack semantics.
- This file is policy/config, not executable test logic; meaningful behavior comes from how other PAM service files include it.

