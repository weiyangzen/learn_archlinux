# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-wwan.network

## Purpose
Configures mobile broadband (`wwan`) interfaces for ArchISO releng with DHCP and lowest route priority among the three default access types.

## Important symbols and configuration
- `[Match] Type=wwan`: applies to wireless wide-area/mobile interfaces.
- `[Link] RequiredForOnline=routable`: includes WWAN in online-readiness decisions when routable.
- `[Network] DHCP=yes`: enables dynamic address acquisition.
- No `MulticastDNS` key is present (unlike Ethernet/WLAN), reflecting narrower service-discovery expectations on mobile links.
- `[DHCPv4] RouteMetric=700` and `[IPv6AcceptRA] RouteMetric=700`: highest metric of the set, making WWAN the last-choice default route.

## Dependencies
- `systemd-networkd` unit ingestion.
- WWAN modem stack exposure as network interfaces.
- DHCP/RA availability from carrier or intermediary network.
- Coordinated behavior with `20-ethernet.network` and `20-wlan.network` metric values.

## Integration role
Acts as fallback connectivity in the releng live environment. Its higher metrics ensure expensive/limited mobile links are not chosen when Ethernet or Wi-Fi are simultaneously available.

## Risks and caveats
- Static deprioritization could be undesirable in edge cases where WWAN is the only stable path.
- Absence of `MulticastDNS` may affect local discovery expectations for tools assuming mDNS across all links.
- `RequiredForOnline=routable` may influence wait-online timing on systems with intermittently initialized modems.

## Study notes
- Metric alignment with NetworkManager defaults (as cited in comments) suggests intentional portability of routing semantics.
- Equal metrics for IPv4 and IPv6 keep family-neutral fallback behavior on WWAN.
