# Research: sources/base-system/systemd/test/test-network/conf/25-ipv6-prefix-veth-token-prefixstable-without-address.network

Source group: `group-009141-fc4c008c800c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `00-debug-net.rules`
- Purpose: udev rule to raise net subsystem logging (`OPTIONS="log_level=debug"`). Deps/Role: consumed by `systemd-udevd` during test runs. Risks/Study: noisy logs can hide signal; verify debug path coverage only.

### `10-dhcp-client-id-duid.conf`
- Purpose: global DHCPv4 client identity mode set to DUID (`ClientIdentifier=duid`). Deps/Role: networkd DHCPv4 parser default override test. Risks/Study: server lease behavior differs vs MAC mode.

### `10-dhcp-client-id-mac.conf`
- Purpose: global DHCPv4 client identity mode set to MAC. Deps/Role: counterpart to DUID test for default precedence. Risks/Study: lease stickiness tied to L2 addr.

### `10-dropin-test.netdev`
- Purpose: define dummy netdev `hoge` with fixed MAC. Deps/Role: baseline object for drop-in/override tests. Risks/Study: name/MAC collision in parallel test namespaces.

### `11-dummy-mtu.netdev`
- Purpose: dummy `test1` with explicit MTU 1600. Deps/Role: netdev-level MTU application path. Risks/Study: precedence with `.link` MTU settings.

### `11-dummy-unmanaged.link`
- Purpose: match dummy `test1`, mark via property (`ID_NET_MANAGED_BY=hoge`) and keep name. Deps/Role: management ownership tests. Risks/Study: mismatched property can make link unmanaged unexpectedly.

### `11-dummy.netdev`
- Purpose: create dummy `test1`. Deps/Role: base interface fixture for multiple `.network` tests. Risks/Study: requires kernel dummy module.

### `11-dummy.network`
- Purpose: attach network config to `test1`; disable RA. Deps/Role: minimal `.network` application sanity. Risks/Study: no address assigned, so “configured” semantics depend on test.

### `11-test-unit-file.link`
- Purpose: canonical unit-file style link defaults (`NamePolicy`, alt names, persistent MAC). Deps/Role: packaging/unit-file parsing behavior. Risks/Study: ordering against `99-default.link` style files.

### `11-test-unit-file.netdev`
- Purpose: unit-file style dummy netdev `test1`. Deps/Role: install-path + parser checks. Risks/Study: mostly duplication of 11-dummy fixture.

### `11-test-unit-file.network`
- Purpose: unit-file style network for `test1`, RA off. Deps/Role: verifies shipped file readability/behavior. Risks/Study: low functional complexity.

### `12-dummy-altname.link`
- Purpose: add alternative name to matched renamed dummy (`dummy98-2`). Deps/Role: altname matching and link metadata path. Risks/Study: depends on prior rename state.

### `12-dummy-mac.netdev`
- Purpose: create `dummy98` with fixed MAC `...:01`. Deps/Role: MAC-based match branching tests. Risks/Study: interacts with files expecting `...:02`.

### `12-dummy-match-altname.network`
- Purpose: network match by altname + driver + MAC `...:02`; assign IPv4. Deps/Role: composite `[Match]` filter validation. Risks/Study: brittle if rename/altname sequence changes.

### `12-dummy-match-mac-01.network`
- Purpose: match exact MAC `...:01`; set address `10.0.0.1/16`. Deps/Role: positive MAC match behavior. Risks/Study: conflicts if multiple matching files exist.

### `12-dummy-match-mac-02.network`
- Purpose: same as above but for MAC `...:02`. Deps/Role: negative/alternate branch in match logic. Risks/Study: confirms strictness of MAC match.

### `12-dummy-match-renamed.network`
- Purpose: match renamed interface `dummy98-1` + MAC `...:02`; set address. Deps/Role: rename-aware matching. Risks/Study: sensitive to NamePolicy and rename timing.

### `12-dummy-mtu.link`
- Purpose: link-level MTU 1600 for original name `dummy98`. Deps/Role: `.link` MTU write path. Risks/Study: precedence vs netdev/network MTU must be asserted.

### `12-dummy-mtu.netdev`
- Purpose: netdev-level MTU 1600 on `dummy98`. Deps/Role: creation-time MTU config coverage. Risks/Study: override order with `.link`.

### `12-dummy-no-address.network`
- Purpose: minimal network on `dummy98`, RA off, no static IP. Deps/Role: “configured without addresses” state handling. Risks/Study: online-state expectations.

### `12-dummy-rename-to-altname.link`
- Purpose: rename `dummy98` to `dummyalt`, set long altname list. Deps/Role: rename + altname parser/limits. Risks/Study: name length/duplication edge cases.

### `12-dummy.link`
- Purpose: assign long alternative name to `dummy98`. Deps/Role: altname-only configuration path. Risks/Study: kernel altname constraints.

### `12-dummy.netdev`
- Purpose: base dummy `dummy98`. Deps/Role: core fixture reused by many tests. Risks/Study: shared dependency across suite.

### `12-dummy.network`
- Purpose: static dual-stack addressing on `dummy98`. Deps/Role: multi-address application coverage. Risks/Study: duplicate route/prefix interactions.

### `13-dummy.netdev`
- Purpose: create extra dummy `dummy99`. Deps/Role: secondary link for bind/carrier and PD tests. Risks/Study: ordering with other fixtures.

### `13-not-match-udev-property.network`
- Purpose: match `dummy98` plus non-matching property (`INTERFACE=hoge`) to ensure non-application. Deps/Role: udev property match negative case. Risks/Study: relies on property source consistency.

### `14-dummy.netdev`
- Purpose: create dummy `dummy97`. Deps/Role: additional interface for matrix tests. Risks/Study: none beyond fixture presence.

### `14-match-udev-property.network`
- Purpose: positive property match (`INTERFACE=dummy98`) with static address. Deps/Role: validates `Property=` in `[Match]`. Risks/Study: environment-provided property dependency.

### `15-name-conflict-test.netdev`
- Purpose: create `dropin-test` dummy to provoke naming conflict scenarios. Deps/Role: conflict/override resolution coverage. Risks/Study: collision behavior can vary by ordering.

### `21-bond-802.3ad.netdev`
- Purpose: define LACP bond `bond99` with `layer3+4` hash. Deps/Role: bond creation and mode parser. Risks/Study: kernel bonding feature availability.

### `21-bond-802.3ad.network`
- Purpose: network for `bond99`, attach VLAN, bind carriers, disable link-local. Deps/Role: master-device network orchestration. Risks/Study: carrier dependencies can delay config.

### `21-dummy-bond-slave.network`
- Purpose: enslave `test1` and `dummy98` into `bond99`. Deps/Role: multi-`Name=` match and slave attachment. Risks/Study: accidental matching of one name only if fixture missing.

### `21-macvlan.netdev`
- Purpose: create `macvlan99` with MTU and queue threshold settings. Deps/Role: MACVLAN-specific options parser. Risks/Study: extreme threshold values test limits.

### `21-macvtap.netdev`
- Purpose: create `macvtap99`. Deps/Role: basic MACVTAP support validation. Risks/Study: requires corresponding kernel support.

### `21-vlan-on-bond.netdev`
- Purpose: VLAN interface `vlan99` id 20 on top-level stack. Deps/Role: VLAN creation path. Risks/Study: parent attach tested elsewhere.

### `21-vlan-on-bond.network`
- Purpose: configure `vlan99` with static IPv4 and link-local yes. Deps/Role: VLAN L3 config application. Risks/Study: interaction with bond carrier state.

### `21-vlan-test1.network`
- Purpose: empty match file for `test1`. Deps/Role: ensures presence-only file parsing with no Network section effects. Risks/Study: priority/merging behavior.

### `21-vlan.netdev`
- Purpose: define `vlan99` (ID likely from drop-in/other file). Deps/Role: split config/drop-in behavior tests. Risks/Study: incomplete standalone config.

### `21-vlan.network`
- Purpose: same target as `21-vlan-on-bond.network`; static IPv4. Deps/Role: generic VLAN network fixture. Risks/Study: duplicate semantics with other file variants.

### `23-active-slave.network`
- Purpose: set `dummy98` as bond slave and active slave for `bond199`. Deps/Role: bond active-slave flag handling. Risks/Study: meaningful only in active-backup style mode.

### `23-bond199.network`
- Purpose: minimal network for `bond199`, RA off. Deps/Role: bond master baseline. Risks/Study: no address; state assertions must account for that.

### `23-emit-lldp.network`
- Purpose: enable LLDP emission on `veth-peer`. Deps/Role: LLDP TX behavior. Risks/Study: requires peer/packet inspection in tests.

### `23-keep-master.network`
- Purpose: keep existing master relation and apply bridge-port attributes on `dummy98`. Deps/Role: `KeepMaster=` plus `[Bridge]` port knobs. Risks/Study: complex combination; easy regression surface.

### `23-primary-slave.network`
- Purpose: mark `dummy98` as `PrimarySlave` for bond199. Deps/Role: bond primary selection logic. Risks/Study: only relevant for active-backup.

### `24-keep-configuration-static.network`
- Purpose: preserve static config on link reconfig (`KeepConfiguration=static`). Deps/Role: retention policy path. Risks/Study: can mask stale config bugs.

### `24-keep-configuration-yes.network`
- Purpose: preserve both static/dynamic config (`yes`) on `dummy98`. Deps/Role: broader keep-policy behavior. Risks/Study: cleanup logic differences vs `static`.

### `24-lldp.network`
- Purpose: enable LLDP receive/processing on `veth99`. Deps/Role: LLDP client behavior. Risks/Study: depends on external LLDP frames.

### `24-rps-cpu-disable.link`
- Purpose: disable RPS CPU mask via keyword `disable`. Deps/Role: parser special token handling. Risks/Study: kernel sysfs apply failures possible.

### `24-rps-cpu-empty.link`
- Purpose: explicit empty RPS mask assignment. Deps/Role: reset/clear semantics. Risks/Study: interpreted as no-op vs clear depending implementation.

### `24-rps-cpu-invalid.link`
- Purpose: invalid mixed mask token list. Deps/Role: negative parser test. Risks/Study: ensure invalid entry doesn’t partially apply.

### `24-search-domain.network`
- Purpose: static IP + DNS + many search domains. Deps/Role: resolver domain list parsing/order. Risks/Study: whitespace/tokenization edge cases.

### `25-6rd-tunnel.netdev`
- Purpose: SIT tunnel with DHCPv4 6RD prefix parameter. Deps/Role: 6RD netdev parser path. Risks/Study: requires 6RD-capable kernel features.

### `25-6rd.network`
- Purpose: attach tunnel `sittun99` to `dummy98`. Deps/Role: tunnel linking in `[Network]`. Risks/Study: fails if tunnel object unavailable.

### `25-activation-policy.network`
- Purpose: static config on `test1`/`vlan99` for activation-policy tests. Deps/Role: multi-name application baseline. Risks/Study: ambiguous if both names present differently.

### `25-address-ipv4acd-veth99.network`
- Purpose: address section with `DuplicateAddressDetection=ipv4`. Deps/Role: IPv4 ACD behavior in `[Address]`. Risks/Study: timing-sensitive duplicate probes.

### `25-address-link-section.network`
- Purpose: use `[Link]` section inside `.network` to set MAC. Deps/Role: per-network link-attribute application. Risks/Study: conflicts with `.link`/netdev MAC.

### `25-address-peer-ipv4.network`
- Purpose: point-to-point style IPv4 address + peer. Deps/Role: `Peer=` handling. Risks/Study: route semantics differ from subnet addresses.

### `25-address-static.network`
- Purpose: exhaustive static address parser matrix (valid/invalid addresses, labels, broadcast, peers, scope, lifetimes, route metric, flags, netlabel/nftset). Deps/Role: high-coverage parser + sanitization test corpus. Risks/Study: intentionally invalid sections must be ignored cleanly; great reference for edge-case behavior.

### `25-agent-bridge-port.network`
- Purpose: put `client-peer` on bridge relay with RA off. Deps/Role: DHCP relay agent topology. Risks/Study: bridge must exist first.

### `25-agent-bridge.netdev`
- Purpose: define `bridge-relay`. Deps/Role: DHCP relay/agent test topology master. Risks/Study: none beyond bridge support.

### `25-agent-bridge.network`
- Purpose: bridge-relay with DHCP server relay target and remote-id option. Deps/Role: DHCP server relay-agent-option emission. Risks/Study: option formatting correctness.

### `25-agent-client-peer.network`
- Purpose: DHCP server acting as relay with circuit-id/remote-id; bind not strict. Deps/Role: relay-agent behavior variant. Risks/Study: interface-binding semantics.

### `25-agent-client.network`
- Purpose: DHCP client on `client` side. Deps/Role: consumes relay path results. Risks/Study: depends on full topology.

### `25-agent-server-peer.network`
- Purpose: static upstream side for relay tests. Deps/Role: server path endpoint fixture. Risks/Study: simple, but address consistency required.

### `25-agent-veth-client.netdev`
- Purpose: veth pair `client`/`client-peer` with fixed MACs. Deps/Role: deterministic DHCP identity in relay tests. Risks/Study: MAC reuse collisions across tests.

### `25-bareudp.netdev`
- Purpose: create bareudp device with destination/source ports and EtherType. Deps/Role: BareUDP parser + creation path. Risks/Study: unsupported kernel feature in some environments.

### `25-batadv.netdev`
- Purpose: batman-adv netdev with gateway/routing tunables. Deps/Role: advanced mesh option parsing. Risks/Study: module presence required; many knobs version-dependent.

### `25-bind-carrier.network`
- Purpose: bind `test1` config readiness to carrier on `dummy99`/`dummy98`. Deps/Role: `BindCarrier=` logic. Risks/Study: can hold interface in configuring state.

### `25-bond-active-backup-slave.netdev`
- Purpose: define `bond199` in active-backup mode. Deps/Role: prerequisites for active/primary slave tests. Risks/Study: requires slave attachment tests to be meaningful.

### `25-bond-balanced-tlb.netdev`
- Purpose: bond mode `balance-tlb` with dynamic TLB enabled. Deps/Role: mode-specific option path. Risks/Study: kernel may gate by mode compatibility.

### `25-bond-property.netdev`
- Purpose: bond with reselect/MII/ARP miss/peer notify properties. Deps/Role: less-common bond attributes parser. Risks/Study: subtle timing semantics not fully validated by parse-only tests.

### `25-bond-slave.network`
- Purpose: enslave `dummy98`/`test1` to bond99 and ensure unrelated settings are ignored on slaves. Deps/Role: slave-mode ignore list behavior. Risks/Study: regression risk if ignored settings start applying.

### `25-bond.netdev`
- Purpose: full-feature 802.3ad bond with duplicate `AdActorSystem` line for sanitizer path. Deps/Role: robust bond parser test. Risks/Study: duplicate key handling must be deterministic.

### `25-bond99.network`
- Purpose: address bond99 and bind carriers. Deps/Role: bonded L3 master config. Risks/Study: address apply may wait for carrier policy.

### `25-bootp-client.network`
- Purpose: DHCPv4 client with BOOTP compatibility enabled. Deps/Role: BOOTP option path in DHCP client. Risks/Study: behavior depends on server support.

### `25-bridge-configure-without-carrier.network`
- Purpose: allow bridge99 config without carrier. Deps/Role: no-carrier activation path. Risks/Study: may create routes before physical readiness.

### `25-bridge.netdev`
- Purpose: bridge99 with extensive bridge-level timers/STP/VLAN/mcast settings. Deps/Role: bridge option parser coverage. Risks/Study: some options interact and can affect other bridge tests.

### `25-bridge.network`
- Purpose: minimal bridge99 network (RA off). Deps/Role: bridge baseline. Risks/Study: no address assigned.

### `25-bridge99-ignore-carrier-loss.network`
- Purpose: static L3 with `IgnoreCarrierLoss` + policy rule. Deps/Role: resilience across carrier flaps. Risks/Study: stale connectivity state if misused.

### `25-bridge99.network`
- Purpose: bridge99 with jumbo MTU and static gateway. Deps/Role: link+network cross-section test. Risks/Study: MTU mismatch with slaves.

### `25-default.link`
- Purpose: test copy of `99-default.link` defaults including MAC alt names. Deps/Role: default naming/persistent MAC policy checks. Risks/Study: precedence vs other `.link` files.

### `25-dhcp-client-allow-list.network`
- Purpose: DHCPv4 client allow/deny list precedence test (`DenyList` noted ignored). Deps/Role: DHCP offer filtering behavior. Risks/Study: CIDR parsing and precedence regressions.

### `25-dhcp-client-anonymize.network`
- Purpose: DHCPv4 anonymize mode with many conflicting identity knobs. Deps/Role: anonymization override/compatibility logic. Risks/Study: ensure sensitive identifiers are actually suppressed.

### `25-dhcp-client-fqdn-hostname.network`
- Purpose: DHCP client with MAC override to hit specific static lease path. Deps/Role: ties into server hostname option tests. Risks/Study: depends on paired server config.

### `25-dhcp-client-gateway-onlink-implicit.network`
- Purpose: DHCP client plus static routes via same gateway to test implicit onlink handling. Deps/Role: route install validation. Risks/Study: subnet reachability assumptions.

### `25-dhcp-client-ipv4-only.network`
- Purpose: comprehensive DHCPv4 client options matrix incl route tables, allow/deny, label/nftset, tunnel local=dhcp4. Deps/Role: major DHCPv4 parser/integration stress config. Risks/Study: many branches; best file for regression triage.

### `25-dhcp-client-ipv4-use-routes-use-gateway.network`
- Purpose: minimal DHCPv4 baseline variant for default route/gateway behavior. Deps/Role: control case for route-use tests. Risks/Study: behavior inferred from defaults.

### `25-dhcp-client-ipv6-only-custom-client-identifier.network`
- Purpose: DHCPv6-only mode with custom DUID raw data and RA-based route token. Deps/Role: DHCPv6 client ID path. Risks/Study: invalid DUID format handling critical.

### `25-dhcp-client-ipv6-only-mode.network`
- Purpose: DHCPv4 with `IPv6OnlyMode=yes` option handling. Deps/Role: RFC 8925-ish transition behavior path. Risks/Study: server compatibility sensitive.

### `25-dhcp-client-ipv6-only.network`
- Purpose: dual DHCP enabled but IPv4 should stop after IPv6 acquisition; RA DNS disabled to force DHCPv6 DNS. Deps/Role: protocol handover logic. Risks/Study: race-heavy integration scenario.

### `25-dhcp-client-keep-configuration-dynamic-on-stop.network`
- Purpose: keep dynamic config only on service stop. Deps/Role: lifecycle retention policy. Risks/Study: cleanup differences on restart vs stop.

### `25-dhcp-client-keep-configuration-dynamic.network`
- Purpose: always keep dynamic leases/config. Deps/Role: persistence policy variant. Risks/Study: stale lease artifact risks.

### `25-dhcp-client-resolve-hook.network`
- Purpose: DHCP with hostname to trigger resolver hooks. Deps/Role: integration with resolved/update hooks. Risks/Study: side effects in shared test env.

### `25-dhcp-client-simple-hostname.network`
- Purpose: simple DHCPv4 client baseline for hostname-related tests. Deps/Role: control config. Risks/Study: minimal explicit options.

### `25-dhcp-client-simple.network`
- Purpose: basic DHCPv4 client on `client`. Deps/Role: relay/server sanity scenario. Risks/Study: depends on matching server setup.

### `25-dhcp-client-static-lease.network`
- Purpose: DHCP client with MAC identifier for static lease match. Deps/Role: deterministic lease assignment tests. Risks/Study: MAC must align with server static entry.

### `25-dhcp-client-timezone-router.network`
- Purpose: DHCP client consumes routes/timezone options. Deps/Role: option processing coverage. Risks/Study: timezone parsing/OS integration quirks.

### `25-dhcp-client-use-dns-ipv4-and-ra.network`
- Purpose: allow DNS from DHCPv4 and RA simultaneously. Deps/Role: merged DNS source behavior. Risks/Study: ordering/priority conflicts.

### `25-dhcp-client-use-dns-ipv4.network`
- Purpose: accept DNS from DHCPv4 only; disable DHCPv6/RA DNS. Deps/Role: source-selection policy. Risks/Study: ensures disabling paths respected.

### `25-dhcp-client-use-dns-no.network`
- Purpose: disable DNS from all dynamic sources. Deps/Role: negative DNS update path. Risks/Study: stale DNS state should clear.

### `25-dhcp-client-use-dns-yes.network`
- Purpose: enable DNS from both DHCPv4/v6, disable RA DNS. Deps/Role: mixed dynamic DNS policy. Risks/Study: multi-source merge behavior.

### `25-dhcp-client-vrf.network`
- Purpose: DHCP client in VRF `vrf99` with RA enabled. Deps/Role: DHCP/RA routing table scoping. Risks/Study: VRF route leakage checks.

### `25-dhcp-client-with-ipv4ll.network`
- Purpose: DHCPv4 plus IPv4LL fallback/start address. Deps/Role: coexistence of DHCP and link-local. Risks/Study: conflict with acquired lease.

### `25-dhcp-client.network`
- Purpose: generic DHCP dual-stack baseline on `veth99`. Deps/Role: broad default-path test fixture. Risks/Study: default behavior can shift over versions.

### `25-dhcp-pd-downstream-dummy97.network`
- Purpose: downstream PD on `dummy97` from `veth99`, assign token variants, announce off. Deps/Role: PD subnet allocation behavior. Risks/Study: token precedence and subnet-id uniqueness.

### `25-dhcp-pd-downstream-dummy98.network`
- Purpose: similar PD downstream with subnet 0 plus netlabel/nftset metadata. Deps/Role: PD + security label hooks. Risks/Study: metadata acceptance vs no-op.

### `25-dhcp-pd-downstream-dummy99.network`
- Purpose: PD downstream with `Assign=no`/`Announce=no`. Deps/Role: PD disabled-assignment path. Risks/Study: should not configure prefixes locally.

### `25-dhcp-pd-downstream-test1.network`
- Purpose: PD downstream on `test1`. Deps/Role: additional consumer interface coverage. Risks/Study: duplicate SubnetId with other files may be intentional.

### `25-dhcp-pd-downstream-veth97-peer.network`
- Purpose: RA client token behavior on peer side. Deps/Role: downstream RA consumption verification. Risks/Study: multiple Token lines precedence.

### `25-dhcp-pd-downstream-veth97.network`
- Purpose: downstream PD + RA sender with announce=yes and custom token. Deps/Role: delegated prefix re-advertisement path. Risks/Study: RA option emission correctness.

### `25-dhcp-pd-downstream-veth98-peer.network`
- Purpose: RA peer consumer for second downstream segment. Deps/Role: multi-segment PD topology. Risks/Study: token determinism.

### `25-dhcp-pd-downstream-veth98.network`
- Purpose: PD downstream with explicit uplink interface and RA announce. Deps/Role: explicit-uplink PD flow. Risks/Study: upstream availability dependency.

### `25-dhcp-relay-downstream.network`
- Purpose: downstream relay interface with circuit-id/VSS metadata. Deps/Role: DHCP relay agent option injection. Risks/Study: malformed option strings can break relay.

### `25-dhcp-relay-upstream.network`
- Purpose: upstream relay interface with agent address/priority. Deps/Role: relay forwarding selection. Risks/Study: priority semantics in multi-upstream.

### `25-dhcp-relay.conf`
- Purpose: global relay defaults (server address, override identifier, remote-id). Deps/Role: shared relay config consumed with per-link files. Risks/Study: global/per-link override precedence.

### `25-dhcp-server-downstream.network`
- Purpose: DHCP server on `veth-peer` with uplink interface and router option. Deps/Role: downstream-server mode coverage. Risks/Study: requires upstream route reachability.

### `25-dhcp-server-ipv6-only-mode.network`
- Purpose: DHCP server options incl `IPv6OnlyPreferredSec`. Deps/Role: IPv6-only preference option (RFC 8925) emission. Risks/Study: client compatibility.

### `25-dhcp-server-null-server-address.network`
- Purpose: DHCP server with `ServerAddress=0.0.0.0/24` edge case. Deps/Role: null-address handling. Risks/Study: should avoid invalid offer source behavior.

### `25-dhcp-server-resolve-hook.network`
- Purpose: DHCP server local lease domain for resolver integration. Deps/Role: hook/path for dynamic names. Risks/Study: domain collision in test namespace.

### `25-dhcp-server-static-hostname.network`
- Purpose: static lease + hostname scenarios for option 12/81 behaviors. Deps/Role: hostname assignment correctness. Risks/Study: depends on client MAC and FQDN request format.

### `25-dhcp-server-static-lease.network`
- Purpose: static lease mapping by MAC with DNS emission. Deps/Role: fixed assignment path. Risks/Study: pool overlap with static reservation.

### `25-dhcp-server-timezone-router.network`
- Purpose: DHCP server emits router/timezone/DNS/NTP with dual local addresses. Deps/Role: option payload composition. Risks/Study: server address selection ambiguity.

### `25-dhcp-server-uplink.network`
- Purpose: uplink static config providing DNS/NTP endpoints for server tests. Deps/Role: companion for downstream DHCP server scenario. Risks/Study: dependency wiring.

### `25-dhcp-server-veth-peer.network`
- Purpose: static dual-stack on server link + IPv6 forwarding for router flag behavior. Deps/Role: ND/RA side effects during DHCP tests. Risks/Study: broad `/0` IPv6 route scope.

### `25-dhcp-server.network`
- Purpose: standard DHCP server config with pool/router/DNS/NTP. Deps/Role: primary DHCP server baseline. Risks/Study: shared fixture across many client tests.

### `25-dhcp4-6rd-server.network`
- Purpose: IPv4 server-side address fixture for DHCPv4 6RD tests. Deps/Role: provides 6RD option source context. Risks/Study: must pair with upstream client config.

### `25-dhcp4-6rd-upstream.network`
- Purpose: DHCPv4 upstream with `Use6RD=yes` and PD. Deps/Role: 6RD-derived prefix delegation path. Risks/Study: combined DHCPv4+PD complexity.

### `25-dhcp6pd-server.network`
- Purpose: IPv6 server-side address for DHCPv6 PD tests. Deps/Role: upstream DHCPv6 environment. Risks/Study: static-only; relies on external dhcpd config.

### `25-dhcp6pd-upstream-no-address.network`
- Purpose: DHCPv6 PD upstream with `UseAddress=no` and unassigned policy `none`. Deps/Role: PD without IA_NA behavior. Risks/Study: route/install expectations tricky.

### `25-dhcp6pd-upstream-no-assign.network`
- Purpose: DHCPv6 PD upstream with `Assign=no` and blackhole policy. Deps/Role: no local assignment path. Risks/Study: blackhole route correctness.

### `25-dhcp6pd-upstream.network`
- Purpose: standard DHCPv6 PD upstream with solicit without RA. Deps/Role: main PD acquisition path. Risks/Study: upstream daemon compatibility.

### `25-dummy.netdev`
- Purpose: create dummy `test25`. Deps/Role: fixture for IPv6 retrans/time tests. Risks/Study: none.

### `25-dummy.network`
- Purpose: minimal network for `test25`. Deps/Role: base layer before option-specific overlays. Risks/Study: none.

### `25-erspan.network`
- Purpose: attach ERSPAN tunnels 99/98 to `dummy98`. Deps/Role: multi-tunnel linking. Risks/Study: requires corresponding netdev definitions.

### `25-erspan0-tunnel-local-any.netdev`
- Purpose: ERSPAN v0 with `Local=any`; includes ignored v2-only fields. Deps/Role: version-specific option ignore logic. Risks/Study: ensure unsupported fields don’t error.

### `25-erspan0-tunnel.netdev`
- Purpose: ERSPAN v0 standard local/remote. Deps/Role: v0 valid option set coverage. Risks/Study: ignored fields handling.

### `25-erspan1-tunnel-local-any.netdev`
- Purpose: ERSPAN v1 local any with index valid, dir/hwid ignored. Deps/Role: version-gated parser rules. Risks/Study: option gating regressions.

### `25-erspan1-tunnel.netdev`
- Purpose: ERSPAN v1 standard endpoint. Deps/Role: v1 config acceptance. Risks/Study: same gating concerns.

### `25-erspan2-tunnel-local-any.netdev`
- Purpose: ERSPAN v2 with direction/hwid valid, index ignored. Deps/Role: v2 parser behavior. Risks/Study: cross-version field semantics.

### `25-erspan2-tunnel.netdev`
- Purpose: ERSPAN v2 normal endpoint config. Deps/Role: production-like v2 path. Risks/Study: dependent kernel support.

### `25-fibrule-invert.network`
- Purpose: RPDB rule with TOS/protocol/from/table + `InvertRule=true`. Deps/Role: inverted match handling. Risks/Study: invert semantics easy to misapply.

### `25-fibrule-l3mdev.network`
- Purpose: RPDB rules with `L3MasterDevice=true` including unreachable type. Deps/Role: VRF/L3 master scoped routing policy. Risks/Study: kernel feature gating.

### `25-fibrule-port-range.network`
- Purpose: RPDB rule with TCP source/destination port ranges. Deps/Role: sport/dport selector parsing. Risks/Study: requires protocol match (`tcp`) correctness.

### `25-fibrule-uidrange.network`
- Purpose: RPDB rule filtered by UID range. Deps/Role: user-based routing rule support. Risks/Study: only affects locally generated traffic.

### `25-fou-gre.netdev`
- Purpose: GRE tunnel encapsulated in FOU with explicit src/dst ports. Deps/Role: tunnel + FOU integration path. Risks/Study: multiple encapsulation options interplay.

### `25-fou-gretap.netdev`
- Purpose: GRETAP over FOU. Deps/Role: L2 tunnel with UDP encaps. Risks/Study: partial FOU options (no source port) behavior.

### `25-fou-ipip.netdev`
- Purpose: IPIP over FOU with MTU tuning. Deps/Role: IPv4-in-IPv4 UDP encaps path. Risks/Study: MTU/fragmentation edge cases.

### `25-fou-ipproto-gre.netdev`
- Purpose: standalone FOU listener (`fou98`) protocol GRE. Deps/Role: FOU control netdev parser. Risks/Study: protocol enum handling.

### `25-fou-ipproto-ipip.netdev`
- Purpose: standalone FOU listener protocol IPIP. Deps/Role: protocol variant coverage. Risks/Study: same as above.

### `25-fou-sit.netdev`
- Purpose: SIT tunnel over FOU. Deps/Role: IPv6-in-IPv4 with UDP encaps path. Risks/Study: combined tunnel modes increase failure surface.

### `25-gateway-clear-routes.network`
- Purpose: defines gateway/routes then clears gateway in later `[Network]`. Deps/Role: duplicate section merge/reset semantics. Risks/Study: route retention after gateway clear.

### `25-gateway-next-static.network`
- Purpose: static IPv4 with gateway as next host in subnet. Deps/Role: gateway validity and route install checks. Risks/Study: assumptions on host reachability.

### `25-gateway-static.network`
- Purpose: static IPv4 with normal gateway. Deps/Role: control case for gateway behavior. Risks/Study: minimal.

### `25-geneve.netdev`
- Purpose: GENEVE tunnel with checksums/port/TTL. Deps/Role: geneve option parsing. Risks/Study: kernel version dependency.

### `25-global-ipv6-privacy-extensions.conf`
- Purpose: global default `IPv6PrivacyExtensions=prefer-public`. Deps/Role: manager-wide default override tests. Risks/Study: affects all matching interfaces if loaded globally.

### `25-gre-tunnel-any-any.netdev`
- Purpose: GRE with both endpoints `any`. Deps/Role: wildcard endpoint acceptance. Risks/Study: can be non-routable in real deployment.

### `25-gre-tunnel-local-any.netdev`
- Purpose: GRE with local any, fixed remote. Deps/Role: partial wildcard support. Risks/Study: source address selection behavior.

### `25-gre-tunnel-remote-any.netdev`
- Purpose: GRE with remote any, fixed local. Deps/Role: wildcard remote path. Risks/Study: traffic steering ambiguity.

### `25-gre-tunnel.netdev`
- Purpose: GRE tunnel with separate input/output keys and serialization. Deps/Role: keyed GRE parser. Risks/Study: key-format parsing (`1.2.3.103`) edge.

### `25-gretap-tunnel-local-any.netdev`
- Purpose: GRETAP local any variant. Deps/Role: L2 GRE wildcard local. Risks/Study: same wildcard caveats.

### `25-gretap-tunnel.netdev`
- Purpose: GRETAP standard tunnel with DF ignore. Deps/Role: gretap options incl `IgnoreDontFragment`. Risks/Study: fragmentation behavior changes.

### `25-gretap.network`
- Purpose: attach gretap tunnels 99/98 to dummy98. Deps/Role: multiple same-kind tunnel linkage. Risks/Study: ordering and attach failures.

### `25-gretun.network`
- Purpose: attach 4 GRE variants to dummy98. Deps/Role: combinational tunnel manager path. Risks/Study: partial creation should be handled gracefully.

### `25-hsr.netdev`
- Purpose: HSR interface over `test1` and `dummy98`. Deps/Role: HSR parser and port list handling. Risks/Study: specialized kernel module required.

### `25-hsr.network`
- Purpose: minimal network for HSR master. Deps/Role: post-create L3 behavior. Risks/Study: no address, mostly state test.

### `25-ifb.netdev`
- Purpose: create IFB device. Deps/Role: ingress redirect/qdisc scenarios. Risks/Study: kernel ifb module needed.

### `25-ip6gre-tunnel-any-any.netdev`
- Purpose: IPv6 GRE with wildcard endpoints. Deps/Role: ip6gre wildcard handling. Risks/Study: similar route ambiguity.

### `25-ip6gre-tunnel-local-any.netdev`
- Purpose: ip6gre local any, remote fixed. Deps/Role: source selection. Risks/Study: environment-specific chosen source.

### `25-ip6gre-tunnel-remote-any.netdev`
- Purpose: ip6gre remote any. Deps/Role: wildcard remote behavior. Risks/Study: control-plane resolution.

### `25-ip6gre-tunnel.netdev`
- Purpose: standard ip6gre endpoint pair. Deps/Role: baseline ip6gre creation. Risks/Study: IPv6 reachability prereq.

### `25-ip6gretap-tunnel-local-any.netdev`
- Purpose: ip6gretap local any. Deps/Role: L2 IPv6 GRE variant. Risks/Study: wildcard limitations.

### `25-ip6gretap-tunnel.netdev`
- Purpose: standard ip6gretap endpoints. Deps/Role: baseline ip6gretap parser. Risks/Study: module support.

### `25-ip6gretap.network`
- Purpose: attach ip6gretap 99/98 to dummy98. Deps/Role: tunnel attach path. Risks/Study: missing netdevs cause partial failures.

### `25-ip6gretun.network`
- Purpose: attach four ip6gre tunnel variants. Deps/Role: bulk attach scenario. Risks/Study: ensure idempotent reconfiguration.

### `25-ip6tnl-slaac.network`
- Purpose: RA-enabled uplink with prefix allow-list, attaches `ip6tnl-slaac` tunnel. Deps/Role: local=slaac tunnel source resolution. Risks/Study: RA timing critical.

### `25-ip6tnl-tunnel-external.netdev`
- Purpose: ip6tnl external mode (`External=yes`). Deps/Role: externally managed tunnel path. Risks/Study: limited in-kernel capability matrix.

### `25-ip6tnl-tunnel-local-any.netdev`
- Purpose: ip6tnl local any. Deps/Role: wildcard local behavior. Risks/Study: source address selection.

### `25-ip6tnl-tunnel-local-slaac.netdev`
- Purpose: ip6tnl with `Local=slaac`. Deps/Role: dynamic local address binding from RA. Risks/Study: fails without SLAAC address.

### `25-ip6tnl-tunnel-local-slaac.network`
- Purpose: network for tunnel interface itself, link-local on, default route. Deps/Role: post-tunnel route behavior. Risks/Study: default route on tunnel can alter test routing globally.

### `25-ip6tnl-tunnel-remote-any.netdev`
- Purpose: ip6tnl remote any variant. Deps/Role: wildcard remote coverage. Risks/Study: ambiguous destination.

### `25-ip6tnl-tunnel.netdev`
- Purpose: standard ip6tnl endpoint pair. Deps/Role: base ip6tnl parser. Risks/Study: none beyond support.

### `25-ip6tnl.network`
- Purpose: attach ip6tnl99/98/97 to dummy98. Deps/Role: multi-ip6tnl attach path. Risks/Study: sequencing across netdev creation.

### `25-ipip-tunnel-any-any.netdev`
- Purpose: IPIP any-any with MTU. Deps/Role: wildcard ipip coverage. Risks/Study: mostly parser edge case.

### `25-ipip-tunnel-independent-loopback.netdev`
- Purpose: independent IPIP plus `AssignToLoopback=yes`. Deps/Role: loopback-bound tunnel path. Risks/Study: unusual mode; regression-prone.

### `25-ipip-tunnel-independent.netdev`
- Purpose: independent IPIP without loopback assign. Deps/Role: independent flag behavior. Risks/Study: route ownership differences.

### `25-ipip-tunnel-local-any.netdev`
- Purpose: IPIP local any variant. Deps/Role: local wildcard. Risks/Study: source choice.

### `25-ipip-tunnel-remote-any.netdev`
- Purpose: IPIP remote any variant. Deps/Role: remote wildcard. Risks/Study: destination ambiguity.

### `25-ipip-tunnel.netdev`
- Purpose: standard IPIP tunnel. Deps/Role: baseline IPIP creation. Risks/Study: endpoint reachability.

### `25-ipip.network`
- Purpose: attach four IPIP variants to dummy98. Deps/Role: network-managed tunnel list behavior. Risks/Study: partial attach handling.

### `25-ipv6-address-label-section.network`
- Purpose: valid + invalid `[IPv6AddressLabel]` sections matrix. Deps/Role: label parser validation and rejection of bad prefix/label combos. Risks/Study: ensure invalid sections are dropped without side effects.

### `25-ipv6-neigh-retrans-time-0s.network`
- Purpose: set IPv6 neighbor retrans timer to 0. Deps/Role: boundary value handling. Risks/Study: kernel may clamp.

### `25-ipv6-neigh-retrans-time-3s.network`
- Purpose: retrans timer set to 3s. Deps/Role: normal path value. Risks/Study: compare with other variants.

### `25-ipv6-neigh-retrans-time-4s.network`
- Purpose: retrans timer 4s. Deps/Role: neighboring value for parser/runtime diff checks. Risks/Study: none.

### `25-ipv6-neigh-retrans-time-infinity.network`
- Purpose: retrans timer infinity keyword. Deps/Role: special value parsing. Risks/Study: kernel may reject; networkd should handle.

### `25-ipv6-neigh-retrans-time-invalid.network`
- Purpose: invalid negative retrans timer. Deps/Role: parser rejection path. Risks/Study: must not partially apply.

### `25-ipv6-neigh-retrans-time-toobig.network`
- Purpose: overflow-sized retrans timer literal. Deps/Role: integer overflow protection. Risks/Study: sanitizer/parse robustness.

### `25-ipv6-prefix-veth-static-route.network`
- Purpose: RA-enabled client with explicit static route and metric alignment. Deps/Role: coexistence of RA and static IPv6 route. Risks/Study: metric precedence.

### `25-ipv6-prefix-veth-token-prefixstable-without-address.network`
- Purpose: RA token set to `prefixstable` forms without static addresses. Deps/Role: stable IID generation path. Risks/Study: secret input handling.

### `25-ipv6-prefix-veth-token-prefixstable.network`
- Purpose: extensive valid/invalid `Token=` forms for prefixstable/static, including reset. Deps/Role: token parser + reset semantics. Risks/Study: malformed tokens must not poison later valid values.

### `25-ipv6-prefix-veth-token-static.network`
- Purpose: static IID token variants including `static:::` syntax. Deps/Role: static token parsing/canonicalization. Risks/Study: repeated tokens precedence.

### `25-ipv6-prefix-veth.network`
- Purpose: RA client with `UseDomains=yes`, plus netlabel/nftset metadata. Deps/Role: RA DNS/domain integration and metadata hooks. Risks/Study: metadata acceptance and RA dependency.

### `25-ipv6-prefix.network`
- Purpose: RA sender with two prefixes, DNS/domains/lifetimes/reachability/retransmit options. Deps/Role: rich RA emission coverage. Risks/Study: timer/lifetime correctness essential.

### `25-ipv6-proxy-ndp.network`
- Purpose: configure proxy NDP addresses plus mixed IPv4/IPv6 routes/addresses. Deps/Role: NDP proxy setup path. Risks/Study: complex route interactions; requires IPv6 proxy kernel support.

### `25-ipv6ra-prefix-client-deny-list.network`
- Purpose: RA client with router/prefix/route deny lists. Deps/Role: RA filtering logic. Risks/Study: allow/deny precedence correctness.

### `25-ipv6ra-prefix-client.network`
- Purpose: RA client with prefix allow list (duplicate values), route deny list, PREF64 use. Deps/Role: RA prefix route selection behavior. Risks/Study: duplicate token normalization.

### `25-ipv6ra-prefix.network`
- Purpose: RA sender with multiple prefixes, route prefixes, PREF64, uplink inheritance. Deps/Role: advanced RA advertisement generation. Risks/Study: token assignment on prefix and uplink dependencies.

### `25-ipv6ra-uplink.network`
- Purpose: static IPv6 uplink providing DNS/domain for RA uplink tests. Deps/Role: source of propagated RA options. Risks/Study: must align with `UplinkInterface=dummy98`.

### `25-ipvlan.netdev`
- Purpose: define `ipvlan99`. Deps/Role: ipvlan create path. Risks/Study: mode defaults untested here.

### `25-ipvlan.network`
- Purpose: attach IPVLAN child to `test1`. Deps/Role: `[Network] IPVLAN=` linkage. Risks/Study: parent interface readiness needed.

### `25-ipvtap.netdev`
- Purpose: define `ipvtap99`. Deps/Role: ipvtap creation. Risks/Study: kernel feature availability.

### `25-ipvtap.network`
- Purpose: attach IPVTAP to `test1`. Deps/Role: child-link management. Risks/Study: similar to ipvlan/macvtap paths.

### `25-isatap-tunnel.netdev`
- Purpose: SIT tunnel with `ISATAP=true`. Deps/Role: ISATAP mode parser. Risks/Study: niche protocol support.

### `25-isatap.network`
- Purpose: attach ISATAP tunnel to dummy98. Deps/Role: tunnel linkage test. Risks/Study: relies on tunnel definition.

### `25-l2tp-dummy.network`
- Purpose: static L3 on `test1` for L2TP local endpoint. Deps/Role: backing interface fixture. Risks/Study: address must match L2TP `Local=static@test1`.

### `25-l2tp-ip.netdev`
- Purpose: L2TP over IP tunnel with two sessions. Deps/Role: multi-session L2TP parser path. Risks/Study: session/tunnel ID uniqueness.

### `25-l2tp-udp.netdev`
- Purpose: L2TP over UDP with checksum options and two sessions. Deps/Role: UDP encaps variant coverage. Risks/Study: checksum option compatibility.

### `25-l2tp.network`
- Purpose: network policy for session interfaces matching `l2tp-ses*`. Deps/Role: post-session interface config application. Risks/Study: wildcard match correctness.

### `25-link-local-addressing-no.network`
- Purpose: disable link-local on dummy98. Deps/Role: LLA-off behavior. Risks/Study: impacts protocols needing LL addresses.

### `25-link-local-addressing-yes.network`
- Purpose: enable link-local on test1 with stable secret and RA off. Deps/Role: IPv6 stable secret behavior. Risks/Study: secret format correctness.

### `25-link-section-unmanaged.network`
- Purpose: set MAC and `Unmanaged=true` in `[Link]` section of `.network`. Deps/Role: link-unmanaged via network file path. Risks/Study: networkd should stop managing promptly.

### `25-macsec.key`
- Purpose: external MACsec key material fixture. Deps/Role: consumed by `KeyFile=` in MACsec netdev config. Risks/Study: plaintext key in test tree (intentional).

### `25-macsec.netdev`
- Purpose: full MACsec config with multiple TX/RX associations, keyfile usage, and one intentionally dropped section. Deps/Role: deep MACsec parser and association limits. Risks/Study: strict validation of key ID lengths/association caps.

### `25-macsec.network`
- Purpose: L3 config for `macsec99`. Deps/Role: verifies MACsec interface behaves like normal link for addressing. Risks/Study: depends on successful MACsec creation.

### `25-macvlan.network`
- Purpose: attach `macvlan99` to `test1`. Deps/Role: macvlan linkage. Risks/Study: parent MAC behavior variations.

### `25-macvtap.network`
- Purpose: attach `macvtap99` to `test1`. Deps/Role: macvtap linkage path. Risks/Study: permissions for tap device nodes in runtime tests.

### `25-neighbor-dummy.network`
- Purpose: dummy98 network with GRE/IP6GRE tunnels used for neighbor tests. Deps/Role: setup for ARP/NDP static neighbor entries on tunnel links. Risks/Study: prerequisite ordering.

### `25-neighbor-ip.network`
- Purpose: static IPv4 neighbor entries on gretun97, including invalid LL address length case. Deps/Role: neighbor section validation. Risks/Study: bad entries should be skipped cleanly.

### `25-neighbor-ipv6.network`
- Purpose: static IPv6 neighbor entries on ip6gretun97 with one invalid LL addr length. Deps/Role: NDP neighbor parser checks. Risks/Study: IPv6 LL format validation.

### `25-netdevsim.link`
- Purpose: link policy for `netdevsim` with fixed altname workaround (`sim99`). Deps/Role: deterministic naming for SR-IOV/netdevsim tests. Risks/Study: tied to known kernel bug workaround.

### `25-nexthop-1.network`
- Purpose: define numerous nexthops (gateway, blackhole, onlink, implicit IDs) and routes using them, including invalid references. Deps/Role: next-hop object parser/install behavior. Risks/Study: unresolved `NextHop=21` should error predictably.

### `25-nexthop-2.network`
- Purpose: remapped nexthop IDs and routes to test reconfiguration/update semantics. Deps/Role: diff/apply behavior for changed IDs. Risks/Study: stale kernel nexthop objects cleanup.

### `25-nexthop-dummy-1.network`
- Purpose: define base nexthop 20 and grouped nexthop 21 on dummy98. Deps/Role: group nexthop weight parsing. Risks/Study: group references must resolve.

### `25-nexthop-dummy-2.network`
- Purpose: swapped IDs/group composition variant for reconfigure tests. Deps/Role: nexthop mutation handling. Risks/Study: ID churn bugs.

### `25-nexthop-nothing.network`
- Purpose: control config with addresses + classic gateway, no nexthop sections. Deps/Role: baseline comparison vs nexthop-enabled behavior. Risks/Study: none.

### `25-nexthop-test1.network`
- Purpose: route on `test1` using grouped nexthop 21 from other interface context. Deps/Role: cross-interface nexthop resolution. Risks/Study: ordering between dummy/test1 files.

### `25-nlmon.netdev`
- Purpose: create `nlmon99`. Deps/Role: nlmon netdev parser coverage. Risks/Study: niche interface type availability.

### `25-prefix-route-with-vrf.network`
- Purpose: mix of /128,/64,/32,/24 addresses in VRF with and without `AddPrefixRoute`. Deps/Role: automatic prefix-route behavior in VRF context. Risks/Study: route-table scoping correctness.

### `25-prefix-route-without-vrf.network`
- Purpose: same prefix-route matrix outside VRF on `test1`. Deps/Role: control comparison for VRF path. Risks/Study: default table pollution if wrong.

### `25-qdisc-cake.network`
- Purpose: configure CAKE qdisc with broad tuning set. Deps/Role: TC/qdisc section parser for CAKE. Risks/Study: kernel qdisc module/version capability differences.

### `25-qdisc-clsact.network`
- Purpose: attach `clsact` qdisc parent. Deps/Role: classifier/action hook qdisc config path. Risks/Study: interacts with BPF/tc filters not shown here.

### `25-qdisc-codel.network`
- Purpose: CoDel parameters including ECN/CE threshold. Deps/Role: AQM qdisc parser. Risks/Study: handle format and unit parsing.

### `25-qdisc-drr.network`
- Purpose: DRR root + class with quantum. Deps/Role: classful scheduler and class section parsing. Risks/Study: parent/class ID consistency.

### `25-qdisc-ets.network`
- Purpose: ETS qdisc with repeated/cleared `QuantumBytes` and `PriorityMap`. Deps/Role: list accumulation/reset semantics. Risks/Study: empty assignment reset behavior.

### `25-qdisc-fq.network`
- Purpose: FQ qdisc with pacing, CE threshold, bucket tuning. Deps/Role: fq parameter mapping. Risks/Study: high sensitivity to kernel support for each knob.

### `25-qdisc-fq_codel.network`
- Purpose: fq_codel tuning matrix. Deps/Role: hybrid qdisc parser coverage. Risks/Study: memory/flow defaults vs explicit values.

### `25-qdisc-fq_pie.network`
- Purpose: flowqueue PIE minimal config. Deps/Role: fq_pie parser path. Risks/Study: minimal but module-dependent.

### `25-qdisc-gred.network`
- Purpose: GRED qdisc with virtual queue settings. Deps/Role: RED-family advanced options. Risks/Study: rarely used; higher regression risk.

### `25-qdisc-hhf.network`
- Purpose: HHF qdisc packet limit setting. Deps/Role: heavy-hitter filter support test. Risks/Study: feature availability.

### `25-qdisc-htb-fifo.network`
- Purpose: complex HTB tree with multiple leaf FIFO variants (pfifo/bfifo/head-drop/pfifofast). Deps/Role: classful TC hierarchy parsing and attachments. Risks/Study: many IDs/parents; easy for ordering bugs.

### `25-qdisc-ingress.network`
- Purpose: ingress qdisc attach on `test1`. Deps/Role: ingress parent special-case handling. Risks/Study: only one ingress qdisc allowed.

### `25-qdisc-mq.network`
- Purpose: classful multi-queue qdisc on tun/tap links. Deps/Role: mq qdisc config path for multi-queue devices. Risks/Study: requires multiqueue-capable netdevs.

### `25-qdisc-multiq.network`
- Purpose: band multiqueue qdisc on tun/tap. Deps/Role: multiq parser path. Risks/Study: similar capability dependency.

### `25-qdisc-netem-compat.network`
- Purpose: legacy compatibility section for netem parameters. Deps/Role: backward-compatible key translation. Risks/Study: deprecation behavior.

### `25-qdisc-netem.network`
- Purpose: modern netem section with delay/jitter/loss/limit. Deps/Role: current netem parser path. Risks/Study: units and percentages parsing.

### `25-qdisc-pie.network`
- Purpose: PIE qdisc minimal tuning. Deps/Role: PIE parser path. Risks/Study: module support.

### `25-qdisc-qfq.network`
- Purpose: QFQ root with two classes and weights. Deps/Role: quick fair queueing class parser. Risks/Study: class ID math validity.

### `25-qdisc-sfb.network`
- Purpose: stochastic fair blue qdisc config. Deps/Role: sfb parser path. Risks/Study: uncommon qdisc coverage.

### `25-qdisc-sfq.network`
- Purpose: SFQ with perturb period. Deps/Role: sfq parameter mapping. Risks/Study: timing unit parsing.

### `25-qdisc-tbf.network`
- Purpose: TBF with peak/latency/burst + child pfifo. Deps/Role: shaper + child qdisc linkage. Risks/Study: high numeric values test overflow edges.

### `25-qdisc-teql.network`
- Purpose: TEQL qdisc with id. Deps/Role: trivial link equalizer parser. Risks/Study: niche feature support.

### `25-route-congctl.network`
- Purpose: per-route TCP congestion control and retrans timeout (v4+v6). Deps/Role: route TCP metric extensions. Risks/Study: kernel support for route metrics.

### `25-route-ipv6-src.network`
- Purpose: IPv6 route preferred source test on `bond199` (non-dummy requirement noted). Deps/Role: source-address route attribute behavior. Risks/Study: address tentative-state assumptions matter.

### `25-route-preferred-source.network`
- Purpose: v4+v6 routes with explicit preferred sources including peer-address case. Deps/Role: `PreferredSource=` parser/install. Risks/Study: source must exist and match family.

### `25-route-static-issue-35047.network`
- Purpose: regression reproducer for static route issue #35047. Deps/Role: minimal failing pattern preservation. Risks/Study: route with gateway but no local address context.

### `25-route-static-issue-37714.network`
- Purpose: large regression scenario for issue #37714 covering dual-family addresses/routes/RPDB/table 249/onlink cases. Deps/Role: complex policy-routing correctness. Risks/Study: high combinatorial risk; key file for future regressions.

### `25-route-static-issue-40106-dummy.network`
- Purpose: reproducer setup dummy99 with VLAN and no-carrier config. Deps/Role: part of issue #40106 triad. Risks/Study: depends on VLAN companion files.

### `25-route-static-issue-40106-vlan.netdev`
- Purpose: define VLAN99 id 99 for issue #40106. Deps/Role: reproducer object creation. Risks/Study: none.

### `25-route-static-issue-40106-vlan.network`
- Purpose: VLAN network with bind-carrier and multicast link-scope route. Deps/Role: reproducer for static route on VLAN without carrier. Risks/Study: route type/scope handling corner case.

### `25-route-static-test1.network`
- Purpose: static v4/v6 addresses on test1 plus two IPv6 destination routes. Deps/Role: counterpart path for multipath references from other files. Risks/Study: no gateways here by design.

### `25-route-static.network`
- Purpose: exhaustive route test corpus: on-device default route, LL route, many route types, gateway/onlink, TCP metrics, multipath (with interface refs), peer route, and mixed-family invalid-ish combinations. Deps/Role: central static-route parser/integration stress file. Risks/Study: most important regression hotspot in this group.

### `25-route-via-ipv6.network`
- Purpose: IPv4 destination route via IPv6 gateway scenario. Deps/Role: cross-family route-via behavior. Risks/Study: kernel support and validation strictness.

### `25-route-vrf.network`
- Purpose: interface in VRF with IPv4 gateway. Deps/Role: VRF route table routing baseline. Risks/Study: ensures gateway installed in VRF table not main.

### `25-routing-policy-rule-dummy98.network`
- Purpose: RPDB rule on dummy98 with iif/oif, TOS, table, priority. Deps/Role: interface-qualified rule path. Risks/Study: rule matching semantics.

### `25-routing-policy-rule-manual.network`
- Purpose: manual activation policy on test1/test2 plus two RPDB rules (suppress prefix, fwmark invert). Deps/Role: rule handling on manually activated links. Risks/Study: activation policy may delay application.

### `25-routing-policy-rule-reconfigure1.network`
- Purpose: first RPDB config revision (fwmark/oif/iif/source families). Deps/Role: baseline for reconfigure diff test. Risks/Study: family mismatches intentionally varied.

### `25-routing-policy-rule-reconfigure2.network`
- Purpose: second revision with changed families for oif/iif rules. Deps/Role: mutation/update behavior for RPDB rules. Risks/Study: stale rule cleanup.

### `25-routing-policy-rule-test1.network`
- Purpose: broad RPDB matrix (table/goto/nop/firewallmark/family/to-prefix issue #35874). Deps/Role: comprehensive policy rule parser and uniqueness behavior. Risks/Study: duplicate-ish rules and ordering are critical.

### `25-rps-cpu-0-1.link`
- Purpose: set RPS CPUs to `0 1`. Deps/Role: mask parsing. Risks/Study: CPU index bounds vary by host.

### `25-rps-cpu-0-empty.link`
- Purpose: set then clear RPS mask in same file. Deps/Role: repeated key override/reset semantics. Risks/Study: clear semantics consistent?

### `25-rps-cpu-0-invalid.link`
- Purpose: valid mask then invalid token. Deps/Role: partial failure behavior. Risks/Study: ensure invalid second entry doesn’t corrupt first.

### `25-rps-cpu-0.link`
- Purpose: RPS mask single CPU 0. Deps/Role: basic apply path. Risks/Study: minimal.

### `25-rps-cpu-1.link`
- Purpose: RPS mask CPU 1. Deps/Role: variant coverage. Risks/Study: single-core environments.

### `25-rps-cpu-all.link`
- Purpose: RPS mask keyword `all`. Deps/Role: special token handling. Risks/Study: expands per host CPU topology.

### `25-rps-cpu-multi.link`
- Purpose: multiple RPS lines with space and comma forms. Deps/Role: accumulation/parsing of list syntax. Risks/Study: normalization correctness.

### `25-sit-dhcp4.netdev`
- Purpose: SIT tunnel with `Local=dhcp4`. Deps/Role: dynamic local endpoint from DHCP lease. Risks/Study: lifecycle tied to DHCP state.

### `25-sit-dhcp4.network`
- Purpose: match SIT type for `sit-dhcp4`. Deps/Role: minimal network binding for dynamic SIT tunnel. Risks/Study: no L3 config intentionally.

### `25-sit-tunnel-any-any.netdev`
- Purpose: SIT any-any wildcard endpoints. Deps/Role: wildcard SIT support. Risks/Study: non-deterministic routing in real use.

### `25-sit-tunnel-local-any.netdev`
- Purpose: SIT local any, remote fixed. Deps/Role: partial wildcard coverage. Risks/Study: source selection.

### `25-sit-tunnel-remote-any.netdev`
- Purpose: SIT remote any, local fixed. Deps/Role: wildcard remote coverage. Risks/Study: destination ambiguity.

### `25-sit-tunnel.netdev`
- Purpose: standard SIT tunnel pair. Deps/Role: baseline SIT netdev creation. Risks/Study: endpoint reachability.

### `25-sit.network`
- Purpose: attach four SIT variants to dummy98. Deps/Role: multi-SIT attachment. Risks/Study: handles mixed wildcard variants together.

### `25-sriov-udev.network`
- Purpose: static config for `sim99` when named via `.link`/udev path. Deps/Role: SR-IOV + naming integration scenario. Risks/Study: relies on netdevsim naming workaround.

### `25-sriov.link`
- Purpose: `.link`-based SR-IOV VF config (three VF blocks) on netdevsim driver. Deps/Role: SR-IOV in link stage configuration coverage. Risks/Study: host must expose VFs; unsupported attributes should fail cleanly.

### `25-sriov.network`
- Purpose: `.network`-based SR-IOV VF config equivalent to link variant. Deps/Role: stage/location parity checks. Risks/Study: duplication helps detect behavioral drift.

### `25-state-file-tests.network`
- Purpose: broad state serialization fixture (online requirements, DNS with SNI/port, NTP, domains, LLMNR/mDNS/DNSSEC, multi-address). Deps/Role: state-file write/read and networkctl status tests. Risks/Study: parser for complex DNS endpoints.

### `25-sysctl-disable-ipv6.network`
- Purpose: mix v4 config with IPv6 entries that should be ignored when sysctl disables IPv6. Deps/Role: conditional-apply logic. Risks/Study: ensure no noisy failures when IPv6 unavailable.

### `25-sysctl-mpls.network`
- Purpose: enable MPLS routing sysctl via network config. Deps/Role: sysctl write path for MPLS. Risks/Study: kernel MPLS support needed.

### `25-sysctl.network`
- Purpose: wide sysctl matrix (forwarding, DAD, hop limit, proxy ARP/NDP, rp_filter, IGMP version). Deps/Role: per-link sysctl application coverage. Risks/Study: may affect host-level behavior if not namespace-isolated.

### `25-tap.netdev`
- Purpose: TAP device with multiqueue, packet info, vnet header, keep-carrier. Deps/Role: tun/tap feature flags parser. Risks/Study: privilege/device node requirements.

### `25-test1.network`
- Purpose: static IPv4 + gateway baseline on `test1`. Deps/Role: common peer fixture for routes/multipath. Risks/Study: reused widely.

### `25-tun.netdev`
- Purpose: TUN device with multiqueue and vnet options. Deps/Role: tun feature coverage. Risks/Study: same as tap.

### `25-tunnel-any-any.network`
- Purpose: shared network profile for `*tun96` wildcard links. Deps/Role: confirms wildcard name matching across tunnel types. Risks/Study: may match unintended interfaces.

### `25-tunnel-local-any.network`
- Purpose: profile for `*tun98/*tap98/ip6tnl98/erspan98`. Deps/Role: wildcard + explicit multi-name match behavior. Risks/Study: matcher precedence complexity.

### `25-tunnel-remote-any.network`
- Purpose: profile for `*tun97 ip6tnl97`. Deps/Role: counterpart of remote-any tunnel set. Risks/Study: same match-risk.

### `25-tunnel.network`
- Purpose: profile for main `*tun99/*tap99/ip6tnl99/erspan99` links. Deps/Role: default tunnel L3 setup baseline. Risks/Study: broad wildcard scope.

### `25-vcan.netdev`
- Purpose: VCAN interface with MTU 16. Deps/Role: CAN virtual interface creation. Risks/Study: CAN subsystem support required.

### `25-vcan98.netdev`
- Purpose: second VCAN fixture. Deps/Role: pair with link MTU override test. Risks/Study: simple fixture.

### `25-vcan98.network`
- Purpose: set MTU in `[Link]` for `vcan98`. Deps/Role: link-setting via `.network` on CAN device. Risks/Study: MTU constraints on CAN.

### `25-veth-bridge-captive.network`
- Purpose: bridge membership for captive test peers with IPv6 RA send enabled. Deps/Role: captive-portal RA option test topology. Risks/Study: bridge and router peers must exist.

### `25-veth-bridge.network`
- Purpose: bridge membership for client/router peer ports. Deps/Role: shared L2 domain for RA preference tests. Risks/Study: no LLDP/RA settings except off.

### `25-veth-client-captive.network`
- Purpose: RA client enabling captive portal option usage only. Deps/Role: RFC captive portal RA option handling. Risks/Study: depends on router advertisements.

### `25-veth-client.netdev`
- Purpose: veth `client` + `client-p` pair. Deps/Role: RA/DHCP client topology endpoint. Risks/Study: MAC determinism for identity tests.

### `25-veth-client.network`
- Purpose: RA client disabling DNS/domains import. Deps/Role: control case for captive variant. Risks/Study: no static fallback DNS.

### `25-veth-downstream-veth97.netdev`
- Purpose: downstream veth pair for PD segment 97. Deps/Role: delegated-prefix topology. Risks/Study: none.

### `25-veth-downstream-veth98.netdev`
- Purpose: downstream veth pair for PD segment 98. Deps/Role: second delegated segment. Risks/Study: none.

### `25-veth-mtu.netdev`
- Purpose: veth pair with explicit MTU 1800. Deps/Role: veth MTU propagation checks. Risks/Study: peer MTU expectations.

### `25-veth-peer-no-address.network`
- Purpose: minimal no-address config for veth-peer. Deps/Role: negative/control scenario for DHCP server tests. Risks/Study: service needing address will fail.

### `25-veth-peer.network`
- Purpose: server-side veth with wide IPv6 and IPv4 address. Deps/Role: common upstream endpoint. Risks/Study: `/0` IPv6 can affect routing assumptions.

### `25-veth-router-captive.netdev`
- Purpose: router veth pair for captive portal RA test. Deps/Role: captive router fixture. Risks/Study: none.

### `25-veth-router-captive.network`
- Purpose: router interface with forwarding enabled, no RA send. Deps/Role: captive behavior routing-only path. Risks/Study: intentionally no RA.

### `25-veth-router-high.netdev`
- Purpose: high-preference router veth pair. Deps/Role: RA preference competition tests. Risks/Study: MAC overlaps with other router fixtures by design.

### `25-veth-router-high.network`
- Purpose: RA sender with `RouterPreference=high` and prefix. Deps/Role: RA preference selection on clients. Risks/Study: simultaneous routers needed.

### `25-veth-router-hop-limit.network`
- Purpose: RA sender with explicit hop-limit 42. Deps/Role: RA hop-limit option emission. Risks/Study: verify client adoption behavior.

### `25-veth-router-low.netdev`
- Purpose: low-preference router veth pair. Deps/Role: counterpart for preference tests. Risks/Study: none.

### `25-veth-router-low.network`
- Purpose: RA sender with low preference and prefix. Deps/Role: preference downgrade scenario. Risks/Study: relies on competing high router.

### `25-veth-router.netdev`
- Purpose: normal router veth pair fixture. Deps/Role: generic RA router endpoint. Risks/Study: shared MAC with high variant in separate scenarios.

### `25-veth.netdev`
- Purpose: primary `veth99`/`veth-peer` pair used by many DHCP/RA tests. Deps/Role: core topology backbone. Risks/Study: high fan-out dependency.

### `25-vrf.netdev`
- Purpose: define VRF device table 42. Deps/Role: prerequisite for VRF attachment tests. Risks/Study: table ID collisions.

### `25-vrf.network`
- Purpose: minimal network for VRF link. Deps/Role: ensures VRF interface is managed. Risks/Study: no L3 set.

### `25-vti-tunnel-any-any.netdev`
- Purpose: VTI tunnel wildcard endpoints. Deps/Role: vti parser edge case. Risks/Study: wildcard usability limited.

### `25-vti-tunnel-local-any.netdev`
- Purpose: VTI with `Local=remote` (intentional odd token) and fixed remote. Deps/Role: invalid/special parsing path. Risks/Study: likely negative test for value validation.

### `25-vti-tunnel-remote-any.netdev`
- Purpose: VTI local fixed remote any. Deps/Role: wildcard remote variant. Risks/Study: ambiguity.

### `25-vti-tunnel.netdev`
- Purpose: standard VTI endpoints. Deps/Role: baseline vti creation. Risks/Study: IPsec/xfrm context often needed for traffic.

### `25-vti.network`
- Purpose: attach four VTI variants to dummy98. Deps/Role: vti attach matrix. Risks/Study: mixed valid/edge variants.

### `25-vti6-tunnel-local-any.netdev`
- Purpose: vti6 local any variant. Deps/Role: IPv6 VTI wildcard support. Risks/Study: module support.

### `25-vti6-tunnel-remote-any.netdev`
- Purpose: vti6 remote any variant. Deps/Role: wildcard remote for IPv6. Risks/Study: similar.

### `25-vti6-tunnel.netdev`
- Purpose: standard vti6 endpoints. Deps/Role: baseline vti6 parser. Risks/Study: none beyond support.

### `25-vti6.network`
- Purpose: attach vti6 variants to dummy98. Deps/Role: network linkage coverage. Risks/Study: creation ordering.

### `25-vxcan.netdev`
- Purpose: VXCAN pair `vxcan99` ↔ `vxcan-peer`. Deps/Role: CAN tunnel-like virtual pair setup. Risks/Study: CAN support.

### `25-vxlan-external.netdev`
- Purpose: VXLAN external mode with many flags and custom dst port. Deps/Role: externally controlled VXLAN options parser. Risks/Study: advanced flags kernel-version dependent.

### `25-vxlan-external.network`
- Purpose: assign IPv6 address to external VXLAN device. Deps/Role: confirms interface can receive L3 config. Risks/Study: unusual `::/64` address.

### `25-vxlan-independent.netdev`
- Purpose: VXLAN with `Independent=yes` and rich feature flags. Deps/Role: independent VXLAN mode path. Risks/Study: option compatibility matrix.

### `25-vxlan-ipv6.netdev`
- Purpose: VXLAN with IPv6 local endpoint. Deps/Role: v6-based VXLAN creation. Risks/Study: link-local endpoint scoping.

### `25-vxlan-ipv6.network`
- Purpose: configure vxlan97 and populate bridge FDB entries with IPv6 destinations and VNI. Deps/Role: static FDB programming path. Risks/Study: interface reference (`test1`) must exist.

### `25-vxlan-local-slaac.netdev`
- Purpose: VXLAN local address from SLAAC. Deps/Role: dynamic local endpoint selection. Risks/Study: requires RA.

### `25-vxlan-local-slaac.network`
- Purpose: minimal network for vxlan-slaac, LL yes. Deps/Role: attachable L3 profile for SLAAC-local VXLAN. Risks/Study: no RA on this link.

### `25-vxlan-test1.network`
- Purpose: attach VXLAN devices to `test1`. Deps/Role: parent-link VXLAN association path. Risks/Study: multiple VXLAN attach semantics.

### `25-vxlan-veth99.network`
- Purpose: RA-enabled `veth99` with VXLAN slaac attachment and prefix allow list. Deps/Role: provides SLAAC source for VXLAN local=slaac. Risks/Study: RA dependency.

### `25-vxlan.netdev`
- Purpose: standard VXLAN `vxlan99` with feature flags and dst port 5555. Deps/Role: core VXLAN netdev fixture. Risks/Study: feature flag support differs by kernel.

### `25-vxlan.network`
- Purpose: configure `vxlan99` and install three IPv4 FDB entries (one with explicit outgoing iface). Deps/Role: bridge FDB provisioning tests. Risks/Study: FDB programming failures if parent iface missing.

### `25-wireguard-23-peers.netdev`
- Purpose: stress-test WireGuard parser with 23 peers, private key override via file, route table/metric. Deps/Role: scalability and repeated section parsing. Risks/Study: key handling precedence and large peer list performance.

### `25-wireguard-23-peers.network`
- Purpose: assign IPv4/IPv6 addresses to `wg98`. Deps/Role: completes large-peer WireGuard interface setup. Risks/Study: none significant.

### `25-wireguard-endpoint-peer0-cred.txt`
- Purpose: credential value for peer endpoint. Deps/Role: consumed by `@network.wireguard.peer0.endpoint`. Risks/Study: secret-like data in test fixture.

### `25-wireguard-no-peer-private-key-cred.txt`
- Purpose: credential file containing WG private key. Deps/Role: credential injection tests for no-peer config. Risks/Study: test key exposure intentional.

### `25-wireguard-no-peer.netdev`
- Purpose: WireGuard interface without peers and private key commented out. Deps/Role: negative/incomplete config handling. Risks/Study: interface may fail to bring up without key.

### `25-wireguard-no-peer.network`
- Purpose: minimal match for `wg97`. Deps/Role: ensures no extra network config affects no-peer tests. Risks/Study: none.

### `25-wireguard-preshared-key-peer2-cred.txt`
- Purpose: credential fixture for peer preshared key. Deps/Role: WG credential substitution tests. Risks/Study: sensitive test material.

### `25-wireguard-preshared-key.txt`
- Purpose: multiline/whitespace-heavy preshared key fixture. Deps/Role: key normalization/parsing robustness. Risks/Study: whitespace trimming correctness.

### `25-wireguard-private-key.txt`
- Purpose: multiline/whitespace private key fixture. Deps/Role: file-based key parser robustness. Risks/Study: malformed whitespace handling.

### `25-wireguard-public-key.txt`
- Purpose: public key fixture file. Deps/Role: external key reference tests. Risks/Study: minimal.

### `25-wireguard.netdev`
- Purpose: primary WG config with endpoint via credential reference, allowed IPs, keepalive, per-peer route table/metric. Deps/Role: WG parser + credential plumbing + peer route policy. Risks/Study: `RouteTable/Metric` in `[WireGuard]` intentionally ignored; validates ignore behavior.

### `25-wireguard.network`
- Purpose: assign mixed IPv4/link-local/IPv6 addresses to `wg99`. Deps/Role: WG interface L3 baseline. Risks/Study: link-local IPv4 (169.254/24) coexistence.

### `25-wwan-ipv4v6.network`
- Purpose: MobileNetwork APN config with dual-stack IP family. Deps/Role: WWAN modem integration parser path. Risks/Study: depends on modem manager/mock service.

### `25-xfrm-independent.netdev`
- Purpose: XFRM interface with `Independent=yes`. Deps/Role: independent xfrm netdev mode. Risks/Study: kernel/IPsec stack support.

### `25-xfrm.netdev`
- Purpose: standard XFRM interface id 0x98. Deps/Role: baseline xfrm device creation. Risks/Study: none beyond support.

### `25-xfrm.network`
- Purpose: attach xfrm98 to dummy98. Deps/Role: `[Network] Xfrm=` linkage behavior. Risks/Study: requires prior xfrm netdev.

### `26-bridge-configure-without-carrier.network`
- Purpose: bridge99 with LLA yes/static IPv4 and no-carrier configure. Deps/Role: bridge bring-up without ports. Risks/Study: early route install side effects.

### `26-bridge-issue-20373.netdev`
- Purpose: bridge options reproducer for issue #20373. Deps/Role: regression fixture for bridge multicast/STP/VLAN settings. Risks/Study: option interaction complexity.

### `26-bridge-mac-master.network`
- Purpose: minimal master network for bridge MAC behavior tests. Deps/Role: companion with slave/link/netdev MAC configs. Risks/Study: no explicit MAC in file.

### `26-bridge-mac-slave.network`
- Purpose: attach dummy98 as bridge slave in MAC behavior scenario. Deps/Role: verifies master/slave MAC policy interplay. Risks/Study: depends on master setup.

### `26-bridge-mac.link`
- Purpose: disable MAC policy (`none`) for bridge99. Deps/Role: preserve explicit/none MAC semantics. Risks/Study: policy conflict with netdev MAC setting.

### `26-bridge-mac.netdev`
- Purpose: bridge99 with `MACAddress=none`. Deps/Role: explicit “no MAC assignment” path. Risks/Study: kernel default MAC selection behavior.

### `26-bridge-mdb-master.network`
- Purpose: configure multicast DB entries on bridge master (IPv6, IPv4, MAC group). Deps/Role: BridgeMDB parser for master links. Risks/Study: VLAN IDs and group formats must validate.

### `26-bridge-mdb-slave.network`
- Purpose: bridge slave MDB entries on `test1`. Deps/Role: per-port MDB programming. Risks/Study: master/slave distinction critical.

### `26-bridge-slave-interface-1.network`
- Purpose: bridge slave port settings matrix (cost/hairpin/isolated/learning/etc.) with MTU. Deps/Role: per-port bridge attributes coverage. Risks/Study: many booleans, high regression surface.

### `26-bridge-slave-interface-2.network`
- Purpose: second slave with `Locked` and MAB settings. Deps/Role: security-oriented bridge port attributes. Risks/Study: kernel feature gating.

### `26-bridge-vlan-master-issue-20373.network`
- Purpose: master bridge VLAN config regression fixture (#20373) incl LLDP and bridge options. Deps/Role: VLAN+bridge interaction path. Risks/Study: no-carrier behavior integrated.

### `26-bridge-vlan-master.network`
- Purpose: bridge master VLAN ranges, PVID, egress-untagged ranges. Deps/Role: range parser and VLAN bitmap programming. Risks/Study: off-by-one/range parsing bugs.

### `26-bridge-vlan-slave-issue-20373.network`
- Purpose: slave VLAN config for issue #20373 including LLDP emit mode and bridge options. Deps/Role: regression pair with master file. Risks/Study: requires consistent VLAN IDs.

### `26-bridge-vlan-slave.network`
- Purpose: generic slave VLAN range/PVID/untagged settings. Deps/Role: standard port VLAN programming. Risks/Study: overlaps/invalid ranges can regress parser.

### `26-bridge-vlan-tunnel.network`
- Purpose: enable `VLANTunnel=true` on bridge slave dummy97. Deps/Role: VLAN tunnel attribute handling. Risks/Study: requires kernel support.

### `26-bridge.netdev`
- Purpose: basic bridge99 definition for 26-series tests. Deps/Role: foundational object. Risks/Study: reused by many bridge files.

### `26-link-local-addressing-ipv6.network`
- Purpose: set link-local mode to IPv6-only. Deps/Role: LLA mode parser. Risks/Study: IPv4LL should remain off.

### `26-macsec.network`
- Purpose: set base MAC then attach MACsec child (`MACsec=macsec99`) on dummy98. Deps/Role: parent-to-macsec linkage integration. Risks/Study: MAC inheritance interactions.

### `26-netdev-link-local-addressing-yes.network`
- Purpose: mass match list of many netdev types with `LinkLocalAddressing=yes` and RA off. Deps/Role: broad cross-type link-local capability coverage. Risks/Study: giant matcher can unintentionally catch extra links.

### `80-6rd-tunnel.network`
- Purpose: default unit file matching auto-created `6rd-*` SIT devices and enabling DHCP PD. Deps/Role: integration path for DHCPv4 6RD auto tunnel handling. Risks/Study: wildcard could match unintended names if reused.

### `85-static-ipv6.network`
- Purpose: static IPv6 addresses with differing preferred lifetimes and default route, `KeepConfiguration=yes`. Deps/Role: lifetime semantics and persistent static config. Risks/Study: route source/destination broadness (`::/0`) impacts routing.

### `85-unmanaged.link`
- Purpose: shipped-style unmanaged-link marker for `unmanaged0` dummy via ownership property. Deps/Role: ensure networkd does not touch managed-by-systemd-udev interface unexpectedly. Risks/Study: property semantics easy to invert.

### `isc-dhcpd-dhcp6pd-no-range.conf`
- Purpose: ISC dhcpd6 config for PD-only (no IA_NA range). Deps/Role: external DHCPv6 server fixture for “prefix delegation without address” tests. Risks/Study: requires dhcpd harness and subnet alignment.

### `isc-dhcpd-dhcp6pd.conf`
- Purpose: ISC dhcpd6 config with both address range and PD prefix pool. Deps/Role: upstream server for standard DHCPv6+PD scenarios. Risks/Study: lease timing values affect test determinism.

### `mock-modem-manager.conf`
- Purpose: D-Bus policy allowing root/default context access to mock ModemManager service. Deps/Role: WWAN/mobile tests needing fake modem daemon. Risks/Study: permissive policy acceptable only in test sandbox.

### `networkd-address-label.conf`
- Purpose: global IPv6 address label entry (label 5555, prefix `2004:da8:2::/64`). Deps/Role: manager-level address label table augmentation. Risks/Study: global scope can affect multiple tests.

### `networkd-manage-foreign-nexthops-no.conf`
- Purpose: disable management of foreign nexthops globally. Deps/Role: ownership boundary tests for externally created nexthops. Risks/Study: can leave stale objects unmanaged.

### `networkd-manage-foreign-routes-no.conf`
- Purpose: disable management of foreign routes globally. Deps/Role: verifies non-destructive behavior toward external routes. Risks/Study: expected cleanup won’t occur.

### `networkd-manage-foreign-rules-no.conf`
- Purpose: disable management of foreign RPDB rules globally. Deps/Role: rule ownership isolation tests. Risks/Study: stale policy rules may persist across tests.

### `persist-leases-no.conf`
- Purpose: DHCP server global setting `PersistLeases=no`. Deps/Role: lease storage lifecycle behavior. Risks/Study: restarts should drop leases.

### `persist-leases-runtime.conf`
- Purpose: DHCP server lease persistence in runtime storage. Deps/Role: restart/resume semantics with tmpfs-like persistence. Risks/Study: path cleanup and reboot semantics differ from permanent persistence.

