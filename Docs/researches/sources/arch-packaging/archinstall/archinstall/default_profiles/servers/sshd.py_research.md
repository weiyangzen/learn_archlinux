# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/sshd.py

## Purpose
Defines an OpenSSH daemon profile for remote access.

## Important symbols/config
- `SshdProfile(Profile)`
- Constructor name: `sshd`, type `ProfileType.ServerType`.
- `packages`: `['openssh']`
- `services`: `['sshd']`

## Dependencies
- `Profile`, `ProfileType`, `typing.override`

## Integration role
- Enables a common baseline server capability (SSH remote administration) via default profile selection.

## Risks
- No configuration hardening (e.g., root login policy, auth method restrictions).
- Enabling SSH by default can increase attack surface if networking is exposed.

## Study notes
- Minimal declarative profile consistent with web-server modules.
