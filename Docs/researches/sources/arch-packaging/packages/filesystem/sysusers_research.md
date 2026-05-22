# Research: sources/arch-packaging/packages/filesystem/sysusers

## Purpose
Systemd-sysusers declaration for default system groups/users and memberships.

## Important symbols/config
- Group definitions (`g`) for canonical IDs: `root`, `sys`, `mem`, `ftp`, `mail`, etc.
- User definitions (`u!`) including `bin`, `daemon`, `mail`, `ftp`, `http`.
- Membership rules (`m`) such as `m bin daemon`, `m daemon adm`.
- Comment notes group-first ordering due to ftp/mail ID mismatch.

## Dependencies
- Consumed by `systemd-sysusers` during early boot/image initialization.

## Integration role
Creates consistent low-level service accounts without shipping a fully populated static `/etc/passwd`/`group`.

## Risks
- UID/GID collisions or changed IDs can break file ownership expectations across packages.

## Study notes
- Works in tandem with minimal `passwd/group` seed files and NSS `systemd` source.
