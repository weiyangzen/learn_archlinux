# Research: sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_common

## Purpose
Shared PXE networking hook that configures early network access from kernel `ip=` args, supports `BOOTIF` NIC selection, exports PXE server metadata, and handles late-stage network teardown/resolver propagation.

## Important symbols and config
- `run_hook()`:
  - Activates only if `ip` arg is present.
  - Parses `BOOTIF` (`01-xx-xx...`) and maps to interface by matching `/sys/class/net/*/address`.
  - Normalizes ipconfig syntax (`ip=...::<iface>` or DHCP form).
  - Calls `ipconfig -t 60` and sources `/tmp/net-*.conf`.
  - Exports `pxeserver="${ROOTSERVER}"`.
  - Writes `/etc/resolv.conf` from `IPV4DNS0/1` and `DNSDOMAIN`.
- `run_latehook()`:
  - Reads `copy_resolvconf` (default `y`).
  - If `copytoram=y`, flushes addresses and brings all interfaces down.
  - Else optionally copies initramfs `/etc/resolv.conf` into `/new_root/etc/resolv.conf`.

## Dependencies
- Network tools: `ipconfig`, `ip`.
- Filesystem/OS: `/tmp/net-*.conf`, `/sys/class/net`, `/etc/resolv.conf`, `/new_root`.
- mkinitcpio helpers: `getarg`, `launch_interactive_shell`.

## Integration role
- Provides networking baseline used by PXE transport-specific hooks (`http`, `nbd`, `nfs`).
- Influences later root stage behavior through DNS setup and optional resolver carry-over.

## Risks and edge cases
- Depends on generated `/tmp/net-*.conf`; malformed or missing files break variable import.
- BOOTIF mapping assumes MAC formatting conversion and interface presence in initramfs.
- In `copytoram=y`, forcibly taking all interfaces down can surprise workflows that expect network persistence into userspace.

## Study notes
- `bootif_dev` is intentionally non-local for `run_latehook()` visibility.
- 60-second ipconfig timeout is chosen to tolerate STP delays during PXE boot.
