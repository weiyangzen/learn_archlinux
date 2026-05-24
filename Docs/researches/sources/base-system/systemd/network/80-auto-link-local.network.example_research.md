# Research: sources/base-system/systemd/network/80-auto-link-local.network.example

Source group: `group-008555-a3a9942801ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/network/80-6rd-tunnel.link`
- **Purpose:** Marks auto-created `6rd-*` SIT tunnel links as managed by `systemd-networkd`.
- **Important config:** `[Match] Kind=sit`, `OriginalName=6rd-*`; `[Link] NamePolicy=keep`, `MACAddressPolicy=persistent`, `Property=ID_NET_MANAGED_BY=io.systemd.Network`.
- **Dependencies:** Kernel SIT devices; naming from 6RD flow; `udev` property handling.
- **Integration role:** Pairs with `80-6rd-tunnel.network` to ensure networkd takes ownership of DHCPv4 6RD tunnel interfaces.
- **Risks:** Prefix-based matching (`6rd-*`) can accidentally catch similarly named custom SIT devices.
- **Study notes:** `NamePolicy=keep` avoids renaming generated tunnel names; management tagging is central to auto-management behavior.

### `sources/base-system/systemd/network/80-6rd-tunnel.network`
- **Purpose:** Applies network policy to `6rd-*` SIT devices created from DHCPv4 6RD option.
- **Important config:** `[Match] Kind=sit`, `Name=6rd-*`; `[Network] DHCPPrefixDelegation=yes`.
- **Dependencies:** DHCP client receiving 6RD data; networkd tunnel creation; IPv6 prefix delegation support.
- **Integration role:** Enables delegated-prefix behavior on 6RD tunnel interfaces for downstream IPv6 routing.
- **Risks:** Implicitly trusts upstream 6RD configuration; broad matching may configure unintended `6rd-*` interfaces.
- **Study notes:** This is specialized and narrow; behavior is mostly driven by upstream DHCP option parsing.

### `sources/base-system/systemd/network/80-auto-link-local.network.example`
- **Purpose:** Example for “link-local only” Ethernet links (IPv4LL + IPv6LL, no DHCP/RA).
- **Important config:** Matches `Type=ether` plus `Property=ID_NET_AUTO_LINK_LOCAL_ONLY=1`; enables `LinkLocalAddressing=yes`, disables `IPv6AcceptRA`, enables `MulticastDNS`, `LLDP`, `EmitLLDP`.
- **Dependencies:** `udev` property injection; networkd link-local logic; mDNS/LLDP in local segment.
- **Integration role:** Optional template administrators can activate to isolate selected links to local-only communication.
- **Risks:** If property is set unexpectedly, interface won’t do DHCP/RA and may lose routed connectivity.
- **Study notes:** `.example` file is inert unless copied/symlinked into active config path.

### `sources/base-system/systemd/network/80-container-host0-tun.network`
- **Purpose:** Container-side config for `host0` when provided as TUN via `slirp4netns`/`pasta`.
- **Important config:** Matches `Kind=tun`, `Name=host0`, `Virtualization=container`; enables `DHCP=yes`, `LinkLocalAddressing=yes`; DHCP `UseTimezone=yes`.
- **Dependencies:** Container runtime + userspace networking backend; networkd DHCP client.
- **Integration role:** Brings up default network inside unprivileged containers without requiring veth.
- **Risks:** Hardcoded `Name=host0` assumes backend naming convention.
- **Study notes:** Distinct from veth-based container profile; tuned for user-mode networking tools.

### `sources/base-system/systemd/network/80-container-host0.network`
- **Purpose:** Container-side config for `host0` veth from `systemd-nspawn --network-veth`.
- **Important config:** Match `Kind=veth`, `Name=host0`, `Virtualization=container`; `DHCP=yes`, `LinkLocalAddressing=yes`, `LLDP=yes`, `EmitLLDP=customer-bridge`; DHCP timezone use.
- **Dependencies:** `systemd-nspawn`; networkd DHCP client and LLDP support.
- **Integration role:** Default in-container endpoint behavior for nspawn veth mode.
- **Risks:** Same `host0` name dependency; LLDP emission may expose container presence on L2 domain.
- **Study notes:** Adds more L2 signaling than TUN profile.

### `sources/base-system/systemd/network/80-container-vb.link`
- **Purpose:** Host-side `.link` policy for nspawn `vb-*` veth links (bridge/zone mode).
- **Important config:** Match `Kind=veth`, `OriginalName=vb-*`; keep name; mark managed by networkd.
- **Dependencies:** `systemd-nspawn` naming convention; `udev` properties.
- **Integration role:** Ensures host endpoint of bridged/zone container interfaces is networkd-managed.
- **Risks:** Name-prefix collision with non-nspawn veth devices.
- **Study notes:** Pure metadata/ownership layer; no IP policy here.

### `sources/base-system/systemd/network/80-container-vb.network`
- **Purpose:** Host-side network policy for `vb-*` container veth links.
- **Important config:** `RequiredForOnline=no`; `KeepMaster=yes`; `LinkLocalAddressing=no`; `LLDP=yes`; `EmitLLDP=nearest-bridge`.
- **Dependencies:** Existing master bridge assignment; networkd online-state handling.
- **Integration role:** Keeps `vb-*` enslaved to bridge and prevents standalone addressing.
- **Risks:** If not enslaved correctly, disabling link-local can leave interface unusable.
- **Study notes:** Designed as bridge port profile, not routed/NAT uplink.

### `sources/base-system/systemd/network/80-container-ve.link`
- **Purpose:** Host-side `.link` for nspawn `ve-*` veth links (non-bridge default mode).
- **Important config:** `Kind=veth`, `OriginalName=ve-*`; `NamePolicy=keep`; networkd management property.
- **Dependencies:** nspawn naming.
- **Integration role:** Discovery/ownership for the corresponding NAT+DHCP `.network`.
- **Risks:** Prefix matching may over-capture custom `ve-*` interfaces.
- **Study notes:** Companion to `80-container-ve.network`.

### `sources/base-system/systemd/network/80-container-ve.network`
- **Purpose:** Host-side L3 service profile for `ve-*` links, providing per-container private network.
- **Important config:** `Address=0.0.0.0/28` (auto prefix), `DHCPServer=yes`, `IPMasquerade=both`, `IPv6SendRA=yes`, `IPv6AcceptRA=no`, LLDP; DHCP server lease settings.
- **Dependencies:** networkd built-in DHCP server, IPv6 RA sender, NAT/masquerade.
- **Integration role:** Gives containers private IPv4/IPv6 segment with host-provided DHCP+NAT.
- **Risks:** `/28` limits scale; NAT side effects on firewall/accounting; auto-addressing assumptions may conflict with custom routing.
- **Study notes:** Marked `RequiredForOnline=no` to avoid boot delays from ephemeral container links.

### `sources/base-system/systemd/network/80-container-vz.link`
- **Purpose:** `.link` policy for bridge devices `vz-*` created by `--network-zone=`.
- **Important config:** Match `Kind=bridge`, `OriginalName=vz-*`; keep names; mark networkd-managed.
- **Dependencies:** nspawn zone bridge naming.
- **Integration role:** Makes zone bridges first-class networkd-managed links.
- **Risks:** Prefix overlap with manually created bridge names.
- **Study notes:** Bridge-level equivalent of veth link ownership files.

### `sources/base-system/systemd/network/80-container-vz.network`
- **Purpose:** L3 services for zone bridges `vz-*`.
- **Important config:** `Address=0.0.0.0/24`, `DHCPServer=yes`, `IPMasquerade=both`, `IPv6SendRA=yes`, LLDP; DHCP lease persistence runtime.
- **Dependencies:** networkd bridge handling + DHCP server + NAT.
- **Integration role:** Shared virtual network for many containers (larger `/24` than `ve/ns/vt`).
- **Risks:** `/24` default may clash with site policy; NAT may be undesirable in routed environments.
- **Study notes:** Scales to many members; still excluded from online gating.

### `sources/base-system/systemd/network/80-namespace-ns-tun.link`
- **Purpose:** Host-side `.link` for `ns-*` TAP/TUN devices from `systemd-nsresourced`.
- **Important config:** `Kind=tun`, `OriginalName=ns-*`; keep naming; mark managed.
- **Dependencies:** `systemd-nsresourced` network feature and naming.
- **Integration role:** Ownership marker for namespace networking endpoints.
- **Risks:** Same prefix-collision caveat.
- **Study notes:** Mirrors container/vm link file pattern for namespace case.

### `sources/base-system/systemd/network/80-namespace-ns-tun.network`
- **Purpose:** Host-side L3 profile for namespace TUN/TAP links.
- **Important config:** `/28` auto prefix, `DHCPServer=yes`, `IPMasquerade=both`, `IPv6SendRA=yes`, LLDP; runtime lease persistence.
- **Dependencies:** nsresourced link creation; networkd DHCP/NAT/RA.
- **Integration role:** Provides namespace connectivity similarly to container `ve-*` defaults.
- **Risks:** Limited address pool; NAT policy may not fit all namespace use cases.
- **Study notes:** Nearly identical to `80-namespace-ns.network` except match kind/name context.

### `sources/base-system/systemd/network/80-namespace-ns.link`
- **Purpose:** Host-side `.link` for `ns-*` veth links created by `systemd-nsresourced`.
- **Important config:** `Kind=veth`, `OriginalName=ns-*`; keep naming; managed property.
- **Dependencies:** nsresourced veth mode.
- **Integration role:** Ensures veth namespace endpoints are under networkd policy.
- **Risks:** `ns-*` can be broad if reused outside nsresourced.
- **Study notes:** Comment says “network file” but file is `.link` (minor wording inconsistency only).

### `sources/base-system/systemd/network/80-namespace-ns.network`
- **Purpose:** Host-side network profile for `ns-*` veth namespace links.
- **Important config:** `/28`, DHCP server + masquerade, IPv6 RA sender, LLDP; `RequiredForOnline=no`.
- **Dependencies:** networkd DHCP/RA/NAT stack.
- **Integration role:** Default private namespace networking for veth-based nsresourced setups.
- **Risks:** Same scale/NAT constraints as `ve` and `ns-tun`.
- **Study notes:** Keeps behavior consistent across namespace transport types.

### `sources/base-system/systemd/network/80-vm-vt.link`
- **Purpose:** Marks host `vt-*` TUN/TAP devices (VM-facing) as networkd-managed.
- **Important config:** Match `Kind=tun`, `OriginalName=vt-*`; preserve names; set managed property.
- **Dependencies:** VM manager creating `vt-*` devices with expected naming.
- **Integration role:** Ownership metadata for VM network profile.
- **Risks:** Relies on naming convention; may catch unrelated `vt-*` tun devices.
- **Study notes:** Equivalent pattern to container/namespace link configs.

### `sources/base-system/systemd/network/80-vm-vt.network`
- **Purpose:** Provides DHCP/NAT/RA service on `vt-*` interfaces for VMs.
- **Important config:** `/28` auto prefix, `DHCPServer=yes`, `IPMasquerade=both`, `IPv6SendRA=yes`, LLDP; runtime lease persistence.
- **Dependencies:** networkd L3 services; VM tap/tun endpoint topology.
- **Integration role:** VM analogue of container `ve-*` profile.
- **Risks:** Address pool small for multi-NIC/multi-VM density; NAT hides guest addresses upstream.
- **Study notes:** Explicitly documented as “similar configuration as ve-*”.

### `sources/base-system/systemd/network/80-wifi-adhoc.network`
- **Purpose:** Default policy for WLAN ad-hoc interfaces.
- **Important config:** Match `Type=wlan`, `WLANInterfaceType=ad-hoc`; `LinkLocalAddressing=yes`, `IPv6AcceptRA=no`, `MulticastDNS=yes`.
- **Dependencies:** Wireless interface mode detection.
- **Integration role:** Minimal self-config for peer-to-peer WLAN, no DHCP assumptions.
- **Risks:** No DHCP/static route means connectivity limited unless higher-level config exists.
- **Study notes:** Focused on local discovery and link-local operation.

### `sources/base-system/systemd/network/80-wifi-ap.network.example`
- **Purpose:** Example AP-mode WLAN config with local subnet service.
- **Important config:** `WLANInterfaceType=ap`; `/24` address template, `DHCPServer=yes`, `IPMasquerade=both`, `IPv6SendRA=yes`, `IPv6AcceptRA=no`; DHCP `LocalLeaseDomain=home.arpa`.
- **Dependencies:** AP mode setup elsewhere (`hostapd`/nl80211 orchestration), networkd DHCP/NAT/RA.
- **Integration role:** Turn AP interface into downstream gateway profile.
- **Risks:** `.example` not active by default; NAT defaults may conflict with bridged AP designs.
- **Study notes:** Good baseline for standalone hotspot topology.

### `sources/base-system/systemd/network/80-wifi-station.network.example`
- **Purpose:** Example station/client WLAN profile.
- **Important config:** Match station mode plus `SSID=*`; `DHCP=yes`.
- **Dependencies:** WLAN association handled externally (wpa_supplicant/iwd/etc.); networkd DHCP client.
- **Integration role:** Generic DHCP-on-client-mode template.
- **Risks:** Broad `SSID=*` may match all station links if enabled as-is.
- **Study notes:** Very minimal; intended as user-customizable starter.

### `sources/base-system/systemd/network/89-ethernet.network.example`
- **Purpose:** Example fallback for physical Ethernet DHCPv4/v6.
- **Important config:** `[Match] Kind=!*` (exclude virtual kinds), `Type=ether`; `[Network] DHCP=yes`.
- **Dependencies:** Correct interface typing; networkd DHCP client.
- **Integration role:** Catch-all template for unmanaged physical NICs.
- **Risks:** If activated unmodified, can overlap with more specific site configs.
- **Study notes:** Prefix `89-` implies lower priority than `80-*`, higher than `99-*` style defaults depending lexical order.

### `sources/base-system/systemd/network/99-default.link`
- **Purpose:** Global fallback `.link` policy for all interfaces.
- **Important config:** `OriginalName=*`; `NamePolicy=keep kernel database onboard slot path`; `AlternativeNamesPolicy=database onboard slot path mac`; `MACAddressPolicy=persistent`.
- **Dependencies:** udev naming sources (onboard/slot/path/db), kernel naming, persistent MAC generation support.
- **Integration role:** Baseline naming/MAC behavior when no earlier `.link` takes precedence.
- **Risks:** Persistent MAC can surprise users expecting hardware MAC or fully random behavior.
- **Study notes:** `99-` ordering makes this a late, broad fallback.

### `sources/base-system/systemd/network/meson.build`
- **Purpose:** Build/install manifest for networkd default and example config files.
- **Important symbols/config:**  
  - `if conf.get('ENABLE_NETWORKD') == 1`: install operational `80-*` network/link files.  
  - `example_network_files = files(...)`: defines example templates.  
  - `if get_option('default-network')`: installs example files without `.example` suffix as active configs.  
  - Always installs `99-default.link`.  
  - `install_emptydir(sysconfdir / 'systemd/network')` under `install_sysconfdir`.
- **Dependencies:** Meson options (`ENABLE_NETWORKD`, `default-network`), filesystem helper modules (`fs.*`).
- **Integration role:** Controls whether distro builds ship only examples vs active default network policies.
- **Risks:** Enabling `default-network` can auto-activate broad DHCP profiles unexpectedly on install.
- **Study notes:** Operational behavior in deployed systems strongly depends on Meson build options, not just file contents.

