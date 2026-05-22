# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/docker.py

## Purpose
Defines a Docker server profile and provisions user group membership for Docker access.

## Important symbols/config
- `DockerProfile(Profile)`
- Constructor: profile name `Docker`, type `ProfileType.ServerType`.
- `packages`: `['docker']`
- `services`: `['docker']`
- `provision(self, install_session, users)`: runs `usermod -a -G docker <username>` for each user.

## Dependencies
- Runtime: `Profile`, `ProfileType`
- Type-checking only: `Installer`, `User`
- Uses `install_session.arch_chroot(...)` for chrooted command execution.

## Integration role
- Adds a server preset that both installs/starts Docker and configures user access post-account creation.
- Hooks into profile provisioning phase rather than post-install phase.

## Risks
- Group-add command can fail if usernames contain unsafe shell characters (string interpolation is direct).
- Security tradeoff: adding users to `docker` group grants elevated host control.
- No explicit idempotency checks; repeated runs rely on `usermod` tolerance.

## Study notes
- This is the only module in this set using a `users` loop and per-user mutation.
