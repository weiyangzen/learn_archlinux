# Research: sources/arch-packaging/packages/pacman/pacman.conf

## Purpose
Default pacman runtime configuration installed to `/etc/pacman.conf`, defining package manager behavior and official repository stanzas.

## Important Symbols / Config
- `[options]` sets `HoldPkg = pacman glibc`, `Architecture = auto`, `CheckSpace`, `ParallelDownloads = 5`, `DownloadUser = alpm`.
- Signature policy: `SigLevel = Required DatabaseOptional`, `LocalFileSigLevel = Optional`.
- Enabled repos: `[core]` and `[extra]` using `/etc/pacman.d/mirrorlist` include.
- Testing and multilib repos remain commented.

## Dependencies
- Depends on `pacman-mirrorlist` to provide `/etc/pacman.d/mirrorlist`.
- Relies on initialized keyring (`pacman-key --init` and `--populate archlinux`) for signed package verification.
- Tied to `alpm` user created via sysusers config.

## Integration Role
Defines out-of-box package source universe and security defaults for system package transactions.

## Risks
- Incorrect signature/keyring setup blocks updates.
- Enabling optional repos without awareness can introduce instability.
- If `DownloadUser` user is absent, download sandbox may fail.

## Study Notes
- Conservative defaults emphasize signature enforcement while allowing optional local-file signatures.
- `HoldPkg` protects foundational package manager and libc from accidental replacement patterns.
