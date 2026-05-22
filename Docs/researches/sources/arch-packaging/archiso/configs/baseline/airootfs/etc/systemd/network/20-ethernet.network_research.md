# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/systemd/network/20-ethernet.network

## Purpose
Provides a baseline `systemd-networkd` configuration for Ethernet links in Archiso baseline images. It enables automatic network configuration via DHCP and basic local-network service discovery.

## Important Symbols / Config
- `[Match]`
- `Type=ether`: Applies this unit to Ethernet interfaces.
- `Kind=!*`: Explicitly excludes virtual Ethernet interface kinds (comment indicates intent to avoid virtual Ethernet devices).
- `[Link]`
- `RequiredForOnline=routable`: Considers the link "online" only when routable, influencing boot/service ordering for units waiting on network-online.
- `[Network]`
- `DHCP=yes`: Enables DHCPv4/v6 address provisioning as available.
- `MulticastDNS=yes`: Enables mDNS participation on matched links.

## Dependencies
- `systemd-networkd` must be enabled/active to consume `.network` units.
- DHCP availability depends on upstream network DHCP servers.
- `systemd-networkd-wait-online` behavior is affected by `RequiredForOnline`.
- mDNS behavior may rely on the surrounding resolver stack (for example `systemd-resolved`) in the image runtime.

## Integration Role
- Lives under Archiso baseline airootfs, so it is baked into the live ISO root filesystem.
- Acts as default wired-network policy for the baseline profile.
- Supports early connectivity for package retrieval, remote access workflows, and network-dependent install steps in live environments.

## Risks / Caveats
- If DHCP is unavailable, interfaces may remain unconfigured, delaying or failing network-dependent services.
- `RequiredForOnline=routable` can increase wait-online delays in restricted or disconnected networks.
- Enabling mDNS by default may be undesirable in tightly controlled or security-sensitive environments.
- Broad Ethernet matching could apply to interfaces that operators expect to configure manually.

## Study Notes
- File is minimal (137 bytes) and intentionally policy-focused.
- Key design choice: prioritize plug-and-play wired connectivity in live media over strict/explicit interface targeting.
- Useful follow-up comparison: other Archiso profiles may differ in `RequiredForOnline`, DHCP strategy, or mDNS defaults.
