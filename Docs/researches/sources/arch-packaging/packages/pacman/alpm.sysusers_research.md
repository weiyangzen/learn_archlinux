# Research: sources/arch-packaging/packages/pacman/alpm.sysusers

## Purpose
Systemd-sysusers declaration for the `alpm` account used by pacman download sandboxing.

## Important Symbols / Config
- Entry: `u! alpm - "Arch Linux Package Management" -`.
- `u!` indicates a user entry with strict semantics handled by `systemd-sysusers`.

## Dependencies
- Installed by `PKGBUILD` to `/usr/lib/sysusers.d/alpm.conf`.
- Referenced at runtime by `pacman.conf` option `DownloadUser = alpm`.

## Integration Role
Provides least-privilege user identity for package download operations, reducing risk when fetching remote artifacts.

## Risks
- If user creation fails or sysusers is not executed, pacman download sandbox behavior may degrade or fail.
- Changing username requires coordinated update with `pacman.conf`.

## Study Notes
- Tiny file but security-relevant due privilege boundary effect.
