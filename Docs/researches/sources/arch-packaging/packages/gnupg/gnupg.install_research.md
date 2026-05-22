# Research: sources/arch-packaging/packages/gnupg/gnupg.install

## Purpose
Pacman install/upgrade hook script for one-time daemon bootstrap and migration cleanup.

## Important Symbols/Config
- `post_install()`: runs `dirmngr` once to create `/root/.gnupg` (historic bug workaround).
- `post_upgrade()`: for upgrades from `< 2.2.37-1`, removes legacy user-scope socket symlinks under `/etc/systemd/user/sockets.target.wants/` and prints migration notice.

## Dependencies
- `vercmp` from pacman hook environment.
- `dirmngr` and systemd user socket paths.

## Integration Role
Smooths transition from legacy local enables to vendor-provided socket enables in `/usr/lib/systemd/user`.

## Risks
- Implicitly executing `dirmngr` during install may surprise minimal/container installs.
- Cleanup path assumes historical symlink locations.

## Study Notes
- Script preserves backward compatibility for users who configured sockets pre-vendor-move.
