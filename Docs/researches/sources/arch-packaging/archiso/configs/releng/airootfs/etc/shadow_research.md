# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/shadow

## Purpose
Stores root authentication aging/password metadata for the live image.

## Important Symbols / Config
- Entry: `root::14871::::::`
- Empty password hash field for `root`.
- Last password change field: `14871` (days since epoch format).
- Remaining aging/expiry fields unset.
- File type: ASCII text
- Size: 18 bytes

## Dependencies
- Must align with `/etc/passwd` root account mapping.
- Interpreted by PAM/shadow-aware authentication tooling.

## Integration Role
Controls effective root password policy behavior in the ISO runtime, complementing the minimal passwd definition.

## Risks
- Empty hash semantics are security-sensitive and depend on PAM/login policy; misconfiguration could permit unexpected passwordless access patterns.
- Field interpretation can vary across tools if defaults/policies diverge.

## Study Notes
- Very compact shadow schema reflects live-media bootstrap assumptions.
- Should always be reviewed together with PAM configuration when assessing real login exposure.
