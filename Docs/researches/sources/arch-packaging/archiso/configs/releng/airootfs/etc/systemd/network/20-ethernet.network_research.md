# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-ethernet.network

## Purpose
Defines the default `systemd-networkd` policy for physical Ethernet interfaces in the ArchISO releng live environment. It enables automatic addressing and biases route selection so wired links are preferred over wireless/mobile links.

## Important symbols and configuration
- `[Match]`
- `Type=ether`: targets Ethernet interfaces.
- `Kind=!*`: excludes virtual Ethernet devices (for example `veth`-style virtual links), reducing accidental application to container/virtual plumbing.
- `[Link]`
- `RequiredForOnline=routable`: counts this link toward online-state readiness when it can route traffic.
- `[Network]`
- `DHCP=yes`: enables DHCP-based IPv4 setup.
- `MulticastDNS=yes`: enables mDNS participation on this interface.
- `[DHCPv4] RouteMetric=100` and `[IPv6AcceptRA] RouteMetric=100`: sets low metrics for both IPv4 DHCP and IPv6 RA routes so Ethernet wins default-route arbitration.

## Dependencies
- `systemd-networkd` parses and applies `.network` units.
- DHCP and IPv6 router advertisements from upstream network infrastructure.
- Route-metric behavior references upstream systemd issue and NetworkManager defaults noted in comments.

## Integration role
Works with sibling files `20-wlan.network` (metric 600) and `20-wwan.network` (metric 700) to form a deterministic interface-priority ladder:
1. Ethernet (`100`)
2. Wi-Fi (`600`)
3. Mobile broadband (`700`)

This ensures predictable routing in multi-homed live sessions.

## Risks and caveats
- If a virtual interface should be routable in a custom ISO workflow, `Kind=!*` may unintentionally exclude it.
- Static metrics are policy assumptions; unusual topologies may prefer different costs.
- `RequiredForOnline=routable` can influence boot-time online waits depending on `systemd-networkd-wait-online` usage.

## Study notes
- This file encodes explicit route metrics as a workaround for absent per-interface-type defaults in `systemd-networkd`.
- It mirrors NetworkManager-style defaults, aiding behavioral consistency between tooling stacks.
