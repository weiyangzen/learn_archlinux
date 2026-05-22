# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-wlan.network

## Purpose
Defines default `systemd-networkd` behavior for Wi-Fi interfaces in the ArchISO releng environment, with DHCP-based connectivity and an intermediate route preference below Ethernet and above WWAN.

## Important symbols and configuration
- `[Match] Type=wlan`: scopes this profile to wireless LAN interfaces.
- `[Link] RequiredForOnline=routable`: marks the link relevant for online readiness once routable.
- `[Network]`
- `DHCP=yes`: requests dynamic addressing.
- `MulticastDNS=yes`: enables mDNS on Wi-Fi.
- `[DHCPv4] RouteMetric=600` and `[IPv6AcceptRA] RouteMetric=600`: assigns higher cost than Ethernet to keep wired routes preferred.

## Dependencies
- `systemd-networkd` and companion wait-online behavior.
- Wi-Fi device availability/driver stack at runtime.
- DHCP server and IPv6 RA presence on the WLAN.
- Cross-file dependency on coordinated metric policy with Ethernet/WWAN network units.

## Integration role
Serves as the middle tier in releng live-ISO route arbitration. When multiple links are up, WLAN routes (600) lose to Ethernet (100) but win over WWAN (700), supporting stable fallback order without dynamic policy engines.

## Risks and caveats
- If Ethernet is unavailable, WLAN becomes primary; if WLAN quality degrades, static metric alone does not adapt to link quality.
- mDNS on public/untrusted WLANs can expand local discovery surface.
- Route metric assumptions may conflict with custom deployments that treat Wi-Fi as preferred.

## Study notes
- The file mirrors comment rationale found in sibling units, indicating intentional, documented policy alignment.
- IPv4 DHCP and IPv6 RA both carry identical metric policy, preventing protocol-family route preference drift.
