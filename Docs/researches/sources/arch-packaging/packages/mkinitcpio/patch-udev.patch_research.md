# Research: sources/arch-packaging/packages/mkinitcpio/patch-udev.patch

## Purpose
Local downstream patch applied during `prepare()` to harden hwdb file inclusion logic in mkinitcpio install hooks.

## Important Symbols / Config
- Touches two upstream files:
  - `install/systemd`
  - `install/udev`
- Behavioral change:
  - Replaces `map add_file /usr/lib/udev/hwdb.bin /etc/udev/hwdb.bin`
  - With looped conditional inclusion:
    - `for f in /usr/lib/udev/hwdb.bin /etc/udev/hwdb.bin; do`
    - `if [[ -f "$f" ]]; then add_file "$f"; fi`

## Dependencies
Applied by `PKGBUILD` via `patch -Np1`; depends on matching upstream file context/hunk offsets.

## Integration Role
Prevents brittle assumptions that both hwdb locations always exist; supports compatibility across systems where one path may be absent.

## Risks
- Can fail to apply when upstream install scripts are refactored.
- Behavior divergence from upstream may require periodic revalidation.

## Study Notes
- Patch is small, targeted, and defensive.
- It likely reduces build/runtime hook failures from missing hwdb binaries in varied environments.
