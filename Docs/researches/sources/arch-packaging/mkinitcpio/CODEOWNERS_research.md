# Research: sources/arch-packaging/mkinitcpio/CODEOWNERS

## Purpose
Assigns reviewer/maintainer ownership by subsystem and path.

## Important symbols/config
- Sections cover `kernel-install`, `test suite`, `cryptsetup`, `lvm2`, `mdadm`, `systemd`, and `sd-encrypt PKCS11` paths.
- Uses GitLab handle mentions for responsible maintainers.

## Dependencies
- Consumed by GitLab review workflows.

## Integration role
- Routes merge requests to domain experts for sensitive boot/initramfs areas.

## Risks
- Ownership may become stale if maintainers rotate.
- Files outside listed patterns rely on default reviewer behavior.

## Study notes
- Strong focus on storage/crypto/systemd paths, matching operational risk areas in early boot.
