# Research: etc-pacman.d-gnupg.mount

## Source
- File: `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/etc-pacman.d-gnupg.mount`
- Type: systemd mount unit (`.mount`), 141 bytes, text

## Purpose
Provides a temporary `tmpfs` mount for `/etc/pacman.d/gnupg`, ensuring live-session pacman keyring state is ephemeral and writable.

## Important Symbols / Config
- `What=tmpfs`: in-memory filesystem backend.
- `Where=/etc/pacman.d/gnupg`: mount target for pacman keyring directory.
- `Type=tmpfs`
- `Options=mode=0755,noswap`: directory permissions and no swap backing.

## Dependencies
- Consumed by `pacman-init.service` via `Requires=`, `After=`, and `BindsTo=`.
- Requires kernel tmpfs support.

## Integration Role
Establishes volatile keyring storage before pacman key initialization. This is foundational for safe/repeatable live media behavior where key material should not persist across boots.

## Risks
- If mount fails, downstream keyring initialization units fail.
- `tmpfs` sizing defaults apply; extremely constrained RAM could impact operations.

## Study Notes
Critical companion unit for pacman key bootstrap in live environments. Read together with `pacman-init.service` to understand ordering and lifecycle coupling.
