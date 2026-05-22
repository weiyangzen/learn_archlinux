# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/shadow

## Purpose
Defines password-aging/auth shadow entry for `root` in the baseline ArchISO `airootfs`.

## Important Symbols / Config
- Raw entry: `root::14871::::::`
- Empty password hash field (`::`) indicates no stored hash in this file entry.
- `14871` is the last password change day count (days since Unix epoch) in standard shadow format.

## Dependencies
- Consumed by PAM/shadow-aware authentication stack at runtime.
- Effective login policy also depends on other image settings (e.g., SSH, PAM config, boot-time user handling).

## Integration Role
Supplies baseline root account shadow metadata in the live filesystem image; participates in local authentication defaults and account state.

## Risks
- Security posture depends on surrounding auth controls; empty hash field requires careful interpretation with PAM and service configs.
- Static day-count metadata can appear stale across long maintenance windows.

## Study Notes
- Extremely compact, single-line file (18 bytes) suggests intentional minimal baseline account definition.
- Must be analyzed together with sibling auth configs for complete security assessment.
