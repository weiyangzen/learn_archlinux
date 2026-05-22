# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/ssh/sshd_config.d/10-archiso.conf

## Purpose
This drop-in OpenSSH server config for the ArchISO baseline image explicitly enables password-based SSH authentication and allows root account login. It is intended for live environment accessibility rather than hardened production defaults.

## Important Symbols / Config
- `PasswordAuthentication yes`: permits SSH login with passwords.
- `PermitRootLogin yes`: permits direct root login over SSH.
- Header comment: documents the intent as enabling root login with password auth.

## Dependencies
- Consumed by `sshd` through the `sshd_config.d` include mechanism (OpenSSH server configuration layering).
- Effective behavior depends on other base SSH settings in the image (for example, whether root has a password set and whether other directives override later in load order).

## Integration Role
- Located under `airootfs/etc/ssh/sshd_config.d/`, so it is baked into the ArchISO baseline live filesystem.
- Acts as an image-level policy override for remote access during ISO runtime.

## Risks
- High security risk if reused outside controlled live-install contexts: enabling both root login and password auth materially increases brute-force/credential-stuffing exposure.
- Can conflict with hardening expectations where upstream/default SSH configs disable these options.
- Operational risk: if retained in derived images unintentionally, it may create noncompliant remote-access posture.

## Study Notes
- Filename prefix `10-` suggests early drop-in ordering; later drop-ins may still override.
- Small, explicit override file (96 bytes) is easy to audit and should be reviewed whenever baseline ISO security posture is discussed.
