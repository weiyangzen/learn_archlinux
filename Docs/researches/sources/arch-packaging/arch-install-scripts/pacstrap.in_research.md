# Research: sources/arch-packaging/arch-install-scripts/pacstrap.in

## Purpose
Installs base or user-specified packages into a target root using pacman, including optional keyring/mirrorlist/config propagation.

## Important Symbols/Config
- Includes shared mount/namespace helpers via `m4_include(common)`.
- Defaults:
  - installs `base` when no packages provided,
  - `pacmode=-Sy` (or `-U` via `-U` flag),
  - copies host keyring and mirrorlist unless disabled.
- Major options:
  - `-C` alt pacman config, `-P` copy config into target,
  - `-c` host cache use, `-D` skip dep checks (`-dd`),
  - `-G` skip keyring copy, `-K` init empty keyring,
  - `-M` skip mirrorlist copy,
  - `-N` unshare mode, `-i` interactive install.
- Setup logic creates required target directories and mounts API fs using selected setup function.
- Temporary config patching: comments out `DownloadUser` and passes `--disable-sandbox` to pacman.
- Install invocation: `pacman -b <dbpath> -r <root> ...` under PID namespace wrapper.

## Dependencies
- Root privileges for main execution paths.
- External tools: `pacman`, `pacman-conf`, `pacman-key`, `mktemp`, `sed`, `cp`, `mkdir`, `unshare`.
- Shared functions/variables from `common`.

## Integration Role
Bootstraps the package payload of new installations and works alongside `genfstab` and `arch-chroot` in standard Arch install flows.

## Risks
- Uses host trust state when copying keyring/mirrorlist; stale or misconfigured host settings propagate into target.
- `--disable-sandbox` and `DownloadUser` suppression increase compatibility but reduce isolation.
- Cleanup of temp config is explicit at script end; abnormal termination before removal can leak temp files.

## Study Notes
- Script intentionally supports both privileged direct mode and user-namespace mode for broader deployment contexts.
