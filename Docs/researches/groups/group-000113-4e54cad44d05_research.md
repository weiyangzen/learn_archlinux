# Group Research Trace: group-000113-4e54cad44d05

## Scope summary
This group covers three `systemd-networkd` `.network` units in the ArchISO releng `airootfs` tree:
- Ethernet (`20-ethernet.network`)
- Wi-Fi (`20-wlan.network`)
- WWAN (`20-wwan.network`)

Collectively they implement deterministic default-route prioritization via explicit `RouteMetric` values due to missing per-interface-type defaults in `systemd-networkd`, with ordering Ethernet (100) < WLAN (600) < WWAN (700).

## Cross-file integration observations
- All three files set `RequiredForOnline=routable`, coupling link readiness to routability.
- All three define both `[DHCPv4]` and `[IPv6AcceptRA]` metrics, preventing IPv4/IPv6 preference divergence.
- `MulticastDNS=yes` appears on Ethernet and WLAN but not WWAN, implying selective service-discovery enablement by interface type.

## Per-file research docs written
1. `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-ethernet.network_research.md`
2. `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-wlan.network_research.md`
3. `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-wwan.network_research.md`

## Manifest compliance
- Read all manifest-listed files fully from local workspace.
- Produced exactly one final research document per source file.
- Preserved source-tree-shaped output paths under `Docs/researches/sources/...`.
- Added required group trace file under `Docs/researches/groups/`.
