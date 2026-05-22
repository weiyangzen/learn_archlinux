# Research: sources/arch-packaging/devtools/src/arch-nspawn.in

## Purpose
Wrapper around `systemd-nspawn` for Arch chroots with pacman-aware setup. It injects host mirror/cache/key configuration and executes commands in a validated devtools chroot.

## Important Symbols / Config
- `nspawn_args`: core container arguments (`--directory`, `--as-pid2`, machine/slice naming, timezone off).
- `cache_dirs`: auto-derived from `pacman-conf` and file mirrors; first cache is bind RW, remaining bind RO.
- `copy_hostconf()`: imports host pacman keyring/trustdb, writes `mirrorlist`, optionally copies `pacman.conf`/`makepkg.conf`, copies `-f` files, rewrites `CacheDir`.
- `.arch-chroot` + `CHROOT_VERSION`: hard version gate.
- `CARCH` + `setarch-aliases.d`: optional architecture personality mapping.

## Dependencies
`lib/common.sh`, `lib/archroot.sh`, `systemd-nspawn`, `pacman-conf`, `pacman-key`, `gpg`, `unshare`, `sed`, `readlink`.

## Integration Role
Shared runtime entrypoint used by `mkarchroot`, `makechrootpkg`, and related scripts for consistent chroot execution semantics.

## Risks
- Uses `eval` on `CARCH` line from chroot `makepkg.conf`.
- `-f src:dst` host file copy can overwrite target files in chroot.
- Assumes pacman mirror/cache discovery commands are available and well-formed.

## Study Notes
Key behavior is cache/mirror/key propagation from host to chroot before each run, which is central to reproducible and fast package operations.
