# Research: sources/arch-packaging/packages/iptables/PKGBUILD

## Purpose
Primary Arch packaging script building and splitting iptables into nft-default and legacy variants.

## Important symbols/config
- Split outputs: `package_iptables` (nft interface) and `package_iptables-legacy`.
- Build source: signed upstream git tag `v$pkgver`; local patch and service/rule helper files.
- `prepare()` applies Arch path patch and runs `autoreconf -fvi`.
- `build()` configures shared libs, bpf compiler, libipq, then compiles in `build/`.
- `_package()` installs binaries and rewires command frontends to `xtables-{nft,legacy}-multi` symlinks.
- Installs systemd units and flush script, plus default `/etc/iptables/{ip,ip6}tables.rules` and shareable templates.

## Dependencies
Toolchain and libs: `git`, `linux-api-headers`, `bash`, `glibc`, `libmnl`, `libnetfilter_conntrack`, `libnfnetlink`, `libnftnl`, `libpcap`; plus `nftables` for nft package.

## Integration role
Central orchestrator connecting patching, compilation, file installation, service behavior, and package metadata consumed by `.SRCINFO`.

## Risks
Symlink strategy and split-package conflicts are fragile: incorrect `provides/conflicts` or frontend mapping can break firewall command behavior system-wide.

## Study notes
Read together with service and flush scripts to understand boot-time rules restore/flush lifecycle differences between nft and legacy modes.
