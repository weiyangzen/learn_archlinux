# Research: sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_common

## Purpose
Common mkinitcpio install hook for PXE boot. It stages broad network-driver coverage, early userspace IP configuration, and DNS-capable name service files required for network root discovery.

## Important Symbols And Config
- `build()`: main assembly routine.
- `add_checked_modules -f "(irda|phy|wimax|wireless|ppp_|plip|pppoe)" "/drivers/net/"`:
  excludes low-value/legacy network module families while adding net drivers from kernel tree.
- `add_runscript`: includes runtime PXE logic.
- `add_binary /usr/lib/initcpio/ipconfig /usr/bin/ipconfig`: guarantees initramfs `ipconfig` location.
- `add_binary /usr/lib/libnss_files.so.2` and `libnss_dns.so.2`: enables `files` and `dns` NSS backends.
- `printf 'hosts: files dns\n' | add_file - '/etc/nsswitch.conf' 644`: writes deterministic NSS policy for hostname resolution.
- `help()`: marks use for PXE boot.

## Dependencies
- mkinitcpio API and kernel module metadata availability.
- `ipconfig` helper from initcpio package layout.
- NSS shared libraries from glibc userspace.

## Integration Role
Shared foundation for transport-specific PXE hooks (`http`, `nbd`, `nfs`): provides network bring-up and resolver behavior before those hooks fetch or mount remote media.

## Risks
- Regex-based module exclusion may omit needed drivers in edge hardware setups.
- Hardcoded library paths can break if distro layout changes.
- Custom `nsswitch.conf` is minimal and purpose-built; unexpected name service needs are not covered in initramfs.

## Study Notes
- This is the key dependency hook among PXE scripts; others are additive and smaller.
