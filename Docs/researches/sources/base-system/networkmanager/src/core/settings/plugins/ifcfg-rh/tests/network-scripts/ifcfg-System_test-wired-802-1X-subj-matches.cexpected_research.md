# Research: sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/tests/network-scripts/ifcfg-System_test-wired-802-1X-subj-matches.cexpected

Source group: `group-003983-7b78bbdc73df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ifcfg-System_test-bridge-component-a.cexpected`
Purpose: golden write-output for a bridge slave profile.  
Key: `TYPE=Ethernet`, `BRIDGE=br0`, `BRIDGING_OPTS="priority=28 hairpin_mode=1"`, `ONBOOT=no`.  
Deps/Role: compared by ifcfg-rh writer tests.  
Risks/Study: bridge-port options are filtered/normalized (not all input opts preserved).

### `ifcfg-System_test-bridge-component-b.cexpected`
Purpose: golden for same bridge component after bridge-port opts removed from output path.  
Key: no `BRIDGING_OPTS`; standard IPv4/IPv6 DHCP defaults retained.  
Deps/Role: validates writer behavior split between bridge-port vs normal ethernet settings.  
Risks/Study: subtle regressions if bridge metadata is lost or emitted in wrong profile variant.

### `ifcfg-System_test-wired-802-1X-subj-matches.cexpected`
Purpose: expected serialized wired 802.1X with TLS subject/altSubject match constraints.  
Key: `KEY_MGMT=IEEE8021X`, `IEEE_8021X_*SUBJECT_MATCH*`, PEAP + phase2 auth.  
Deps/Role: tests auth settings mapping to ifcfg keys.  
Risks/Study: quoting and list formatting of alt-subject matches is strict.

### `ifcfg-Test_User_1.cexpected`
Purpose: golden for user-data key encoding/escaping into `NM_USER_*`.  
Key: many transformed keys (`_053`, `_137`, etc.) and empty value handling (`NM_USER_MY__VAL1=`).  
Deps/Role: validates deterministic escaping algorithm for arbitrary metadata keys.  
Risks/Study: collisions/normalization bugs possible if encoder changes.

### `ifcfg-Test_Write_Bond_Main.cexpected`
Purpose: expected bond master write output.  
Key: `TYPE=Bond`, `BONDING_MASTER=yes`, `BONDING_OPTS=...`, static IPv4 (`BOOTPROTO=none`).  
Deps/Role: bond serialization contract for NM ifcfg plugin.  
Risks/Study: ordering/format of `BONDING_OPTS` must stay stable for roundtrip tests.

### `ifcfg-Test_Write_Bridge_Component.cexpected`
Purpose: bridge port write fixture with VLAN-aware bridge-port options.  
Key: `BRIDGING_OPTS`, `BRIDGE_PORT_VLANS`, `MTU`, `BRIDGE=br0`.  
Deps/Role: validates bridge-port VLAN token grammar emission.  
Risks/Study: parser/writer must preserve pvid/untagged/range semantics.

### `ifcfg-Test_Write_Permissions.cexpected`
Purpose: expected write of per-connection user allowlist.  
Key: `USERS="blahblah foobar asdfasdf"`.  
Deps/Role: integration with NM connection permissions property.  
Risks/Study: whitespace and quoting in users list impacts auth behavior.

### `ifcfg-Test_Write_Proxy_Basic.cexpected`
Purpose: expected proxy config serialization.  
Key: `PROXY_METHOD=auto`, `PAC_URL=...`, `BROWSER_ONLY=no`.  
Deps/Role: maps NM proxy setting to legacy ifcfg variables.  
Risks/Study: PAC URL quoting/URL validity and default fallback behavior.

### `ifcfg-Test_Write_Routing_Rules.cexpected`
Purpose: expected output for policy-routing rules.  
Key: `ROUTING_RULE_*` and `ROUTING_RULE6_*` with priorities/tables.  
Deps/Role: tests rule-indexing and IPv4/IPv6 split persistence.  
Risks/Study: index ordering and string rendering must stay deterministic.

### `ifcfg-Test_Write_Team_Infiniband_Port.cexpected`
Purpose: team port serialization for InfiniBand slave.  
Key: `TYPE=InfiniBand`, `TEAM_PORT_CONFIG=JSON`, `TEAM_MASTER=team0`, `DEVICETYPE=TeamPort`.  
Deps/Role: ensures non-Ethernet team slaves are supported.  
Risks/Study: JSON escaping + IB-specific fields (`CONNECTED_MODE`) interplay.

### `ifcfg-Test_Write_Team_Port.cexpected`
Purpose: standard Ethernet team-port golden output.  
Key: `TEAM_PORT_CONFIG`, `TEAM_MASTER`, `DEVICETYPE=TeamPort`.  
Deps/Role: baseline team slave writer test.  
Risks/Study: missing `DEVICE` in expected suggests name inference path worth checking.

### `ifcfg-Test_Write_VLAN_reorder_hdr.cexpected`
Purpose: expected VLAN interface output with reorder header behavior.  
Key: `VLAN=yes`, `REORDER_HDR=yes`, `GVRP=no`, `MVRP=no`, `VLAN_ID=444`.  
Deps/Role: tests VLAN defaults and flags.  
Risks/Study: `REORDER_HDR` semantics can also be represented via `VLAN_FLAGS`; consistency matters.

### `ifcfg-Test_Write_WiFi_AP_Mode.cexpected`
Purpose: AP-mode Wi-Fi write output.  
Key: `MODE=Ap`, `CHANNEL=52`, `BAND=a`, `AP_ISOLATION=yes`.  
Deps/Role: maps NM Wi-Fi AP settings to ifcfg script keys.  
Risks/Study: channel-band validity checks are region-sensitive in runtime, but static here.

### `ifcfg-Test_Write_WiFi_Band_6ghz.cexpected`
Purpose: write output for managed Wi-Fi locked to 6 GHz band.  
Key: `BAND=6GHz`, `MODE=Managed`, randomization `default`.  
Deps/Role: validates newer band token support in writer.  
Risks/Study: backward compatibility with older consumers lacking `6GHz` token.

### `ifcfg-Test_Write_WiFi_Band_a.cexpected`
Purpose: write output for 5 GHz (`a`) managed network.  
Key: `BAND=a`, standard DHCP defaults.  
Deps/Role: legacy band mapping coverage.  
Risks/Study: case/value normalization (`a` vs `A`) consistency.

### `ifcfg-Test_Write_WiFi_Hidden.cexpected`
Purpose: hidden SSID serialization.  
Key: `SSID_HIDDEN=yes`.  
Deps/Role: ensures hidden-network flag survives write path.  
Risks/Study: hidden SSID discovery behavior differs by supplicant/driver.

### `ifcfg-Test_Write_WiFi_MAC_always.cexpected`
Purpose: Wi-Fi MAC randomization “always” write case.  
Key: `MAC_ADDRESS_RANDOMIZATION=always`, `MACADDR=random`.  
Deps/Role: verifies dual representation used by ifcfg backend.  
Risks/Study: ambiguity between runtime MAC and policy flags.

### `ifcfg-Test_Write_WiFi_MAC_default.cexpected`
Purpose: Wi-Fi randomization default-policy output.  
Key: only `MAC_ADDRESS_RANDOMIZATION=default` (no forced `MACADDR`).  
Deps/Role: validates default behavior emission.  
Risks/Study: defaults can drift across NM versions.

### `ifcfg-Test_Write_WiFi_MAC_missing.cexpected`
Purpose: output when randomization disabled/never with permanent MAC marker.  
Key: `MAC_ADDRESS_RANDOMIZATION=never`, `MACADDR=permanent`.  
Deps/Role: tests fallback emission when input setting absent.  
Risks/Study: “missing” naming indicates policy inference edge-case.

### `ifcfg-Test_Write_WiFi_MAC_never.cexpected`
Purpose: explicit never-randomize output.  
Key: `MAC_ADDRESS_RANDOMIZATION=never`, `MACADDR=permanent`.  
Deps/Role: control case vs “missing”.  
Risks/Study: writer should not diverge between explicit never and inferred never unless intended.

### `ifcfg-Test_Write_Wifi_LEAP.cexpected`
Purpose: LEAP Wi-Fi auth write fixture.  
Key: `KEY_MGMT=IEEE8021X`, `SECURITYMODE=leap`, identity set.  
Deps/Role: legacy enterprise Wi-Fi auth mapping.  
Risks/Study: LEAP is legacy/insecure; retained for compatibility tests.

### `ifcfg-Test_Write_Wifi_WEP_104_ASCII.cexpected`
Purpose: WEP open-mode write fixture (104-bit ASCII key case).  
Key: `SECURITYMODE=open`, `DEFAULTKEY=1`.  
Deps/Role: verifies WEP key-mode metadata serialization.  
Risks/Study: key material in separate `keys-*` file coupling is critical.

### `ifcfg-Test_Write_Wired_Auto-Negotiate.cexpected`
Purpose: Ethernet ethtool write for forced speed/duplex without autoneg.  
Key: `ETHTOOL_OPTS="autoneg off speed 10 duplex half"`.  
Deps/Role: tests conversion from NM wired setting to ethtool CLI-style string.  
Risks/Study: parser/writer roundtrip fragile to token ordering.

### `ifcfg-Test_Write_Wired_Static_Routes.cexpected`
Purpose: static IPv4 + multiple DNS/domains + ARP probing tunables write fixture.  
Key: `IPADDR/PREFIX`, extra `IPADDR1`, `ACD_TIMEOUT`, `ARPING_WAIT`, `IPV6_ADDR_GEN_MODE=eui64`.  
Deps/Role: broad wired static config writer coverage.  
Risks/Study: mixed `NETMASK`/`PREFIX` ecosystems and DNS comment-like tokens.

### `ifcfg-Test_Write_Wired_Wake-on-LAN.cexpected`
Purpose: expected WOL ethtool serialization.  
Key: `ETHTOOL_OPTS="wol umgs sopass ..."`  
Deps/Role: maps NM wake settings to legacy string field.  
Risks/Study: exact letter set (`u/m/g/s`) semantics must remain stable.

### `ifcfg-Test_Write_Wired_match.cexpected`
Purpose: expected output for device-match criteria.  
Key: `MATCH_DRIVER`, `MATCH_INTERFACE_NAME`, `MATCH_KERNEL_COMMAND_LINE`.  
Deps/Role: tests rule-based connection matching serialization.  
Risks/Study: escaping (`eth\\ 1?`) and negation tokens are easy to regress.

### `ifcfg-Vlan_test-vlan-interface.cexpected`
Purpose: full VLAN expected output with protocol/priority maps and static IPv4.  
Key: `VLAN_PROTOCOL=802.1ad`, ingress/egress maps, `VLAN_FLAGS=LOOSE_BINDING`.  
Deps/Role: comprehensive VLAN writer contract.  
Risks/Study: map ordering normalization and bool defaults (`GVRP/MVRP`) matter.

### `ifcfg-aliasem0`
Purpose: base alias parent interface fixture for IPv4 alias tests.  
Key: static IPv4 + `DEVICE=aliasem0`, `ONBOOT=yes`.  
Deps/Role: consumed with `ifcfg-aliasem0:*` alias files.  
Risks/Study: contains both `PREFIX` and `NETMASK`; precedence must be deterministic.

### `ifcfg-aliasem0:1`
Purpose: valid alias child address.  
Key: `DEVICE=aliasem0:1`, `IPADDR=...`.  
Deps/Role: tests secondary IPv4 import.  
Risks/Study: alias indexing rules and parent linkage.

### `ifcfg-aliasem0:2`
Purpose: second valid alias child.  
Key: `DEVICE=aliasem0:2`.  
Deps/Role: multiple alias aggregation behavior.  
Risks/Study: ordering/index-gap handling.

### `ifcfg-aliasem0:99`
Purpose: high-index alias child case.  
Key: `DEVICE=aliasem0:99`.  
Deps/Role: stress alias index parsing, not just low ordinals.  
Risks/Study: potential sorting/parsing assumptions.

### `ifcfg-aliasem1`
Purpose: second parent for alias validation with invalid child variant.  
Key: same static baseline as aliasem0.  
Deps/Role: pairs with `ifcfg-aliasem1:1` missing `DEVICE`.  
Risks/Study: invalid child should be ignored safely.

### `ifcfg-aliasem1:1`
Purpose: intentionally malformed alias (missing `DEVICE`).  
Key: only `IPADDR`.  
Deps/Role: negative parser test.  
Risks/Study: parser must reject without poisoning parent config.

### `ifcfg-aliasem2`
Purpose: parent interface for wrong-device alias negative case.  
Key: static baseline for alias tests.  
Deps/Role: pairs with `ifcfg-aliasem2:1` mismatch.  
Risks/Study: child-device mismatch detection.

### `ifcfg-aliasem2:1`
Purpose: malformed alias with wrong parent prefix.  
Key: `DEVICE=aliasem0:1` while file belongs to aliasem2 set.  
Deps/Role: parser consistency check between filename and `DEVICE`.  
Risks/Study: trust boundary between path-based and content-based identity.

### `ifcfg-aliasem3`
Purpose: parent with mismatched `DEVICE=aliasem0` (intentionally odd).  
Key: no gateway in parent.  
Deps/Role: combined with child carrying default route/gateway.  
Risks/Study: gateway from alias child should not incorrectly become primary route.

### `ifcfg-aliasem3:1`
Purpose: alias child that sets `DEFROUTE`/`GATEWAY`.  
Key: `DEVICE=aliasem3:1`, `GATEWAY=...`.  
Deps/Role: tests route handling for alias interfaces.  
Risks/Study: legacy scripts sometimes misuse alias gateways; NM should sanitize.

### `ifcfg-dcb-test.cexpected`
Purpose: expected write for full DCB profile.  
Key: `DCB_*` app/PFC/PG matrices and bitmasks.  
Deps/Role: validates large structured DCB serialization.  
Risks/Study: fixed-length bit/hex/percentage encoding highly error-prone.

### `ifcfg-netmask-1`
Purpose: input fixture for netmask-to-prefix and quote cleanup behavior.  
Key: quoted values, bogus extras (`PREFIX1`, `NETMASK0`) comments preserved.  
Deps/Role: parser normalization test baseline.  
Risks/Study: comment and malformed key retention behavior.

### `ifcfg-netmask-1.cexpected`
Purpose: expected normalized output from `ifcfg-netmask-1`.  
Key: unquoted normalized values, computed `PREFIX=15`, default NM fields appended.  
Deps/Role: validates read+write roundtrip transformation.  
Risks/Study: legacy junk lines should be dropped/retained exactly as expected markers.

### `ifcfg-random_wifi_connection.cexpected`
Purpose: generic Wi-Fi managed-profile expected output.  
Key: `ESSID=blahblah`, `IPV6INIT=no`, `IPV6_ADDR_GEN_MODE=eui64`.  
Deps/Role: baseline writer behavior for simple Wi-Fi.  
Risks/Study: default IPv6 mode differences across fixtures can indicate policy splits.

### `ifcfg-random_wifi_connection_2.cexpected`
Purpose: variant Wi-Fi expected output with users/default key.  
Key: `USERS=superman`, `DEFAULTKEY=1`.  
Deps/Role: tests write of permission + WEP-related metadata together.  
Risks/Study: joining security and permission fields without clobbering either.

### `ifcfg-team-port-enp31s0f1-142.cexpected`
Purpose: expected VLAN-on-team-port profile.  
Key: `VLAN_ID=142`, `TEAM_MASTER=team142`, `DEVICETYPE=TeamPort`.  
Deps/Role: integration of VLAN and TeamPort roles.  
Risks/Study: stacked abstractions (VLAN+team slave) can confuse type inference.

### `ifcfg-test-bond-eth-type`
Purpose: bond master declared as `TYPE=Ethernet` legacy variant.  
Key: `BONDING_MASTER=yes`, `BONDING_OPTS` with mode/lacp.  
Deps/Role: parser compatibility with historical type usage.  
Risks/Study: type normalization must still classify as bond.

### `ifcfg-test-bond-main`
Purpose: minimal bond master input.  
Key: `TYPE=Bond`, `BONDING_OPTS="miimon=100"`.  
Deps/Role: baseline bond reader behavior.  
Risks/Study: missing extras should map to sensible defaults.

### `ifcfg-test-bond-mode-numeric`
Purpose: bond mode numeric syntax coverage.  
Key: `mode=4` in `BONDING_OPTS`.  
Deps/Role: tests numeric-to-symbolic handling support.  
Risks/Study: mode parsing consistency across kernel/NM representations.

### `ifcfg-test-bond-port`
Purpose: explicit bond slave profile with queue id metadata.  
Key: `MASTER=bond99`, `SLAVE=yes`, `BOND_PORT_QUEUE_ID=1`.  
Deps/Role: validates slave property import.  
Risks/Study: slave port options should be ignored on non-slave contexts.

### `ifcfg-test-bond-port-bond0`
Purpose: bond slave with extra irrelevant keys.  
Key: comment says `BOOTPROTO` should be ignored.  
Deps/Role: negative test for slave-key filtering.  
Risks/Study: leakage of IP config from slave file.

### `ifcfg-test-bond-port-ib`
Purpose: InfiniBand bond slave variant.  
Key: `TYPE=InfiniBand`, `MASTER=bond0`.  
Deps/Role: bond-slave detection across media types.  
Risks/Study: IB MAC/HWADDR format validation.

### `ifcfg-test-bridge-component`
Purpose: bridge slave input with full bridge port opts.  
Key: `BRIDGE=br0`, `BRIDGING_OPTS="priority=28 hairpin_mode=1 path_cost=100"`.  
Deps/Role: read-path bridge-port option extraction.  
Risks/Study: parser may split recognized/unrecognized bridge opts differently.

### `ifcfg-test-bridge-main`
Purpose: bridge master with STP/timers and advanced bridge opts.  
Key: `TYPE=Bridge`, `STP=on`, `DELAY=2`, `BRIDGING_OPTS=...vlan_filtering...`.  
Deps/Role: comprehensive bridge controller parsing test.  
Risks/Study: integer bounds/unit expectations for timers and masks.

### `ifcfg-test-bridge-missing-stp`
Purpose: minimal bridge main missing explicit STP key.  
Key: `TYPE=Bridge`, DHCP only.  
Deps/Role: default STP policy inference test.  
Risks/Study: default changed behavior can break backward compatibility.

### `ifcfg-test-dcb`
Purpose: rich DCB input with comments and complete field matrix.  
Key: `DCB_APP_*`, `DCB_PG_*`, `DCB_PFC_*`, `DCB=yes`.  
Deps/Role: parser for structured DCB text into NM dcb setting.  
Risks/Study: validation of lengths/ranges/willing booleans.

### `ifcfg-test-dcb-bad-booleans`
Purpose: negative DCB strict bits test (`02030101`).  
Key: invalid boolean-bitstring for `DCB_PG_STRICT`.  
Deps/Role: parser rejection/partial acceptance behavior.  
Risks/Study: malformed strings must not crash parser.

### `ifcfg-test-dcb-bad-percent`
Purpose: negative DCB percentage >100 component case.  
Key: `DCB_PG_PCT=...110...`.  
Deps/Role: range validation path.  
Risks/Study: if unchecked, invalid QoS config could be emitted to kernel.

### `ifcfg-test-dcb-bad-uints`
Purpose: invalid uint digit in `DCB_PG_UP2TC`.  
Key: starts with `9`, outside expected 0-7 mapping.  
Deps/Role: parser bounds check coverage.  
Risks/Study: malformed mapping acceptance would corrupt traffic classes.

### `ifcfg-test-dcb-default-app-priorities`
Purpose: DCB apps enabled without explicit priorities.  
Key: `DCB_APP_FCOE/ISCSI/FIP_ENABLE=yes`.  
Deps/Role: tests default priority fill-in behavior.  
Risks/Study: default priorities must match documented policy.

### `ifcfg-test-dcb-pgpct-not-100`
Purpose: DCB PG percentages not summing to 100.  
Key: `DCB_PG_PCT=...` invalid total.  
Deps/Role: validation error/repair behavior.  
Risks/Study: ambiguous handling (reject vs normalize) needs clear contract.

### `ifcfg-test-dcb-short-booleans`
Purpose: too-short strict bitfield negative test.  
Key: `DCB_PG_STRICT=0111010`.  
Deps/Role: fixed-width parser expectations.  
Risks/Study: padding assumptions could mask invalid inputs.

### `ifcfg-test-dcb-short-percent`
Purpose: too-few percent entries negative test.  
Key: 7 entries instead of 8.  
Deps/Role: vector length validation path.  
Risks/Study: incomplete vectors should not be silently accepted.

### `ifcfg-test-dcb-short-uints`
Purpose: too-short mapping digits negative case.  
Key: `DCB_PG_UP2TC=7654321`.  
Deps/Role: checks strict length enforcement.  
Risks/Study: truncation bugs in parser.

### `ifcfg-test-dns-options`
Purpose: DNS/domain/resolver-options parsing fixture incl IPv6 options.  
Key: `RES_OPTIONS`, `IPV6_RES_OPTIONS`, multiple DNS/secondary IPv6 addresses.  
Deps/Role: map ifcfg resolver fields to NM IP settings.  
Risks/Study: whitespace in resolver options must be preserved correctly.

### `ifcfg-test-fcoe-fabric`
Purpose: DCB/FCoE mode fixture (fabric).  
Key: `DCB_APP_FCOE_MODE=fabric`.  
Deps/Role: FCoE-specific option parsing coverage.  
Risks/Study: mode token validation.

### `ifcfg-test-fcoe-vn2vn`
Purpose: DCB/FCoE mode fixture (vn2vn).  
Key: `DCB_APP_FCOE_MODE=vn2vn`.  
Deps/Role: alternate mode parsing case.  
Risks/Study: ensure accepted enum list is complete and strict.

### `ifcfg-test-ibft`
Purpose: iBFT-generated boot config fixture from initrd.  
Key: `BOOTPROTO=ibft`, `NETBOOT=yes`, fixed UUID.  
Deps/Role: special handling for firmware-provided boot networking.  
Risks/Study: iBFT profiles often immutable; writer should avoid destructive rewrites.

### `ifcfg-test-ibft-dhcp`
Purpose: minimal iBFT DHCP-ish marker fixture.  
Key: `BOOTPROTO=ibft`.  
Deps/Role: parser path for BOOTPROTO ibft without full metadata.  
Risks/Study: may rely on external firmware tables not in file.

### `ifcfg-test-ibft-static`
Purpose: sibling iBFT fixture with different HWADDR.  
Key: still `BOOTPROTO=ibft`.  
Deps/Role: tests identical parse regardless static/dhcp naming in filename.  
Risks/Study: naming vs content mismatch can confuse test readers.

### `ifcfg-test-infiniband0`
Purpose: baseline InfiniBand static profile.  
Key: `CONNECTED_MODE=yes`, MTU 65520, IPv4 static.  
Deps/Role: IB device parser coverage.  
Risks/Study: IB hardware addr format and large MTU assumptions.

### `ifcfg-test-infiniband1`
Purpose: IB P_Key child interface (hex with leading zeros).  
Key: `DEVICE=ib0.80c1`, `PKEY=yes`, `PKEY_ID=0x00c1`, `PHYSDEV=ib0`.  
Deps/Role: ipoib partition key parsing.  
Risks/Study: normalization of device suffix vs pkey id.

### `ifcfg-test-infiniband2`
Purpose: second P_Key representation variant.  
Key: `DEVICE=ib0.00c1` with same `PKEY_ID`.  
Deps/Role: tests alternate naming canonicalization.  
Risks/Study: duplicate identity detection across name forms.

### `ifcfg-test-ip6-disabled.cexpected`
Purpose: expected write for fully disabled IPv6.  
Key: `IPV6_DISABLED=yes`, `IPV6INIT=no`.  
Deps/Role: explicit disable-path writer behavior.  
Risks/Study: must not accidentally enable SLAAC defaults.

### `ifcfg-test-ipoib`
Purpose: concise IPoIB fixture with decimal `PKEY_ID`.  
Key: `TYPE=InfiniBand`, `PKEY=yes`, `PKEY_ID=12`, `PHYSDEV=ib0`.  
Deps/Role: parser support for decimal pkey values.  
Risks/Study: decimal/hex conversion consistency.

### `ifcfg-test-link_local`
Purpose: IPv4 link-local mode toggle fixture.  
Key: `BOOTPROTO=dhcp`, `IPV4_LINK_LOCAL=enabled`.  
Deps/Role: tests NM map for IPv4LL behavior.  
Risks/Study: semantics differ when DHCP also enabled; precedence important.

### `ifcfg-test-minimal`
Purpose: minimal recognized ethernet profile input.  
Key: only `DEVICE` + `HWADDR`.  
Deps/Role: tests default population when many fields absent.  
Risks/Study: default ONBOOT/autoconnect inference differences.

### `ifcfg-test-misc-variables`
Purpose: miscellaneous parser fixture for blacklist/autoconnect retries.  
Key: `HWADDR_BLACKLIST`, `AUTOCONNECT_RETRIES=100`.  
Deps/Role: tests non-IP, non-security metadata import.  
Risks/Study: invalid MAC tokens in blacklist should be handled robustly.

### `ifcfg-test-nm-controlled`
Purpose: NM_CONTROLLED opt-out fixture on normal ethernet.  
Key: `NM_CONTROLLED=no`, `IPV6INIT=no`.  
Deps/Role: determines whether profile should be managed by NM.  
Risks/Study: legacy behavior around unmanaged devices can surprise users.

### `ifcfg-test-nm-controlled-unrecognized`
Purpose: unmanaged unknown `TYPE=IPoAC` fixture.  
Key: unrecognized type + `NM_CONTROLLED=no`.  
Deps/Role: tests ignore/unmanaged path for unsupported types.  
Risks/Study: parser should not misclassify unsupported types as ethernet.

### `ifcfg-test-noip`
Purpose: profile with BOOTPROTO none and no addresses.  
Key: `BOOTPROTO=none`, `DEVICE/HWADDR`.  
Deps/Role: tests manual method without IP data.  
Risks/Study: connection may be valid L2-only; must not force DHCP.

### `ifcfg-test-onboot-no`
Purpose: minimal fixture for disabled autoconnect.  
Key: `ONBOOT=no`.  
Deps/Role: ONBOOT-to-autoconnect mapping test.  
Risks/Study: ONBOOT handling differs for legacy service scripts vs NM.

### `ifcfg-test-permissions`
Purpose: permission list parse fixture.  
Key: `USERS="dcbw ssmith johnny5"`.  
Deps/Role: checks user allowlist import.  
Risks/Study: token split/escaping.

### `ifcfg-test-read-proxy-basic`
Purpose: proxy read-path fixture.  
Key: `PROXY_METHOD=auto`, `PAC_URL=...`, `BROWSER_ONLY=yes`.  
Deps/Role: maps file values into NM proxy setting.  
Risks/Study: `PEERDNS=no` coexistence with proxy semantics.

### `ifcfg-test-sit-ignore`
Purpose: unsupported SIT tunnel marker that should be ignored.  
Key: `IPV6TUNNELIPV4=*` without supported type.  
Deps/Role: guardrail test for non-NM-managed tunnel configs.  
Risks/Study: false-positive parsing could create broken connection entries.

### `ifcfg-test-sriov`
Purpose: SR-IOV read fixture with per-VF attributes.  
Key: `SRIOV_TOTAL_VFS`, `SRIOV_AUTOPROBE_DRIVERS`, multiple `SRIOV_VF*`.  
Deps/Role: parses VF config grammar (MAC, VLAN, trust, spoof-check, rates).  
Risks/Study: VF option parser must handle spacing and mixed token syntaxes.

### `ifcfg-test-sriov-write.cexpected`
Purpose: expected write for SR-IOV settings.  
Key: `SRIOV_TOTAL_VFS=64`, `SRIOV_VF2=...`, `SRIOV_VF19=...`.  
Deps/Role: validates serializer emits compact/normalized VF tokens.  
Risks/Study: order and punctuation (`;`) in VLAN specs are fragile.

### `ifcfg-test-static-routes-legacy`
Purpose: profile paired with legacy `route-*` file parser.  
Key: normal DHCP ethernet core metadata.  
Deps/Role: base ifcfg for legacy route file integration tests.  
Risks/Study: route semantics mostly in companion route file, not here.

### `ifcfg-test-static-routes-legacy.cexpected`
Purpose: expected normalized output of above fixture.  
Key: adds defaults (`PROXY_METHOD`, failure flags) preserves name/uuid/device.  
Deps/Role: confirms roundtrip normalization.  
Risks/Study: preservation of explicit UUID/NAME while injecting defaults.

### `ifcfg-test-tc`
Purpose: traffic control read fixture.  
Key: `QDISC1`, `FILTER1`.  
Deps/Role: parser for tc qdisc/filter strings into NM tc setting.  
Risks/Study: free-form tc syntax is broad; parser usually treats as opaque strings.

### `ifcfg-test-tc-write-empty.cexpected`
Purpose: expected write when TC setting exists but empty.  
Key: `TC_COMMIT=yes` only.  
Deps/Role: ensures empty tc config still triggers commit marker.  
Risks/Study: missing marker could leave stale qdisc state.

### `ifcfg-test-tc-write.cexpected`
Purpose: expected write with explicit TC qdisc/filter.  
Key: `QDISC1`, `FILTER1`.  
Deps/Role: serializer fidelity for tc statements.  
Risks/Study: quoting and ordering are semantically relevant.

### `ifcfg-test-team-controller-1`
Purpose: Team controller fixture with explicit `DEVICETYPE=Team`.  
Key: `TEAM_CONFIG` JSON, `BOOTPROTO=dhcp`.  
Deps/Role: validates team master recognition.  
Risks/Study: JSON parsing and escaping strictness.

### `ifcfg-test-team-controller-2`
Purpose: Team controller fixture without `DEVICETYPE`.  
Key: still has `TEAM_CONFIG`; type inferred.  
Deps/Role: tests heuristic detection by presence of `TEAM_CONFIG`.  
Risks/Study: inference ambiguity if JSON malformed or missing keys.

### `ifcfg-test-team-controller-invalid`
Purpose: negative Team JSON fixture.  
Key: invalid `TEAM_CONFIG="{ foobar }x"`.  
Deps/Role: parser error path for team master config.  
Risks/Study: malformed JSON must not crash/poison profile.

### `ifcfg-test-team-port-1`
Purpose: Team port with explicit `DEVICETYPE=TeamPort`.  
Key: `TEAM_PORT_CONFIG` JSON, `TEAM_MASTER=team0`.  
Deps/Role: slave recognition and port-config parse.  
Risks/Study: device-role classification correctness.

### `ifcfg-test-team-port-2`
Purpose: Team port without `DEVICETYPE`.  
Key: has `TEAM_MASTER` + `TEAM_PORT_CONFIG`.  
Deps/Role: role inference test for team ports.  
Risks/Study: false positives on non-team profiles with similar keys.

### `ifcfg-test-team-port-empty-config`
Purpose: Team port with no per-port JSON config.  
Key: `TEAM_MASTER`, `DEVICETYPE=TeamPort` only.  
Deps/Role: verifies optionality of `TEAM_PORT_CONFIG`.  
Risks/Study: defaults handling when config absent.

### `ifcfg-test-unrecognized`
Purpose: unsupported connection type fixture.  
Key: `TYPE=PPP-over-InfiniBand`.  
Deps/Role: parser should ignore or mark unsupported.  
Risks/Study: unsupported types must not be misparsed as known ones.

### `ifcfg-test-variables-corner-cases-1`
Purpose: malformed quoting corner-case fixture.  
Key: single-char unterminated `NAME="` and `ZONE='`.  
Deps/Role: lexer robustness test.  
Risks/Study: malformed tokens should be contained, not spill into later vars.

### `ifcfg-test-vlan-flags-1`
Purpose: VLAN flags explicit + individual GVRP/REORDER_HDR values.  
Key: `VLAN_FLAGS="GVRP LOOSE_BINDING"`, plus maps and static IPv4.  
Deps/Role: precedence test between dedicated keys and flags aggregate.  
Risks/Study: conflict resolution between duplicated flag sources.

### `ifcfg-test-vlan-flags-2`
Purpose: VLAN flags-only variant without explicit reorder/gvrp keys.  
Key: `VLAN_FLAGS="GVRP LOOSE_BINDING"`.  
Deps/Role: parser derives booleans from flags.  
Risks/Study: missing defaults for unstated flags like `MVRP`.

### `ifcfg-test-vlan-interface`
Purpose: legacy VLAN interface fixture with comma-separated flags.  
Key: `VLAN_FLAGS=GVRP,LOOSE_BINDING`, priority maps, protocol 802.1ad.  
Deps/Role: parser compatibility for old flag delimiters.  
Risks/Study: delimiter normalization and map parsing order.

### `ifcfg-test-vlan-only-device`
Purpose: VLAN inferred from `DEVICE=eth0.9` with minimal fields.  
Key: no explicit `PHYSDEV`/`VLAN_ID`.  
Deps/Role: tests derivation logic from device naming convention.  
Risks/Study: ambiguous names can produce incorrect inferred VLAN id.

### `ifcfg-test-vlan-only-vlanid`
Purpose: VLAN with explicit physdev/id and minimal rest.  
Key: `PHYSDEV=eth9`, `VLAN_ID=43`.  
Deps/Role: baseline explicit-ID parse path.  
Risks/Study: absence of DEVICE naming may require generated name policy.

### `ifcfg-test-vlan-physdev`
Purpose: VLAN with both `DEVICE` and `PHYSDEV`/`VLAN_ID`.  
Key: `DEVICE=vlan0.3`, `VLAN_ID=3`, `PHYSDEV=eth0`.  
Deps/Role: consistency check among all VLAN identifiers.  
Risks/Study: mismatch handling rules need clarity.

### `ifcfg-test-vlan-reorder-hdr-1`
Purpose: reorder-header disabled via dedicated key.  
Key: `REORDER_HDR=0`.  
Deps/Role: boolean parser path for reorder header.  
Risks/Study: 0/no/false normalization differences.

### `ifcfg-test-vlan-reorder-hdr-2`
Purpose: reorder-header disabled via flags token.  
Key: `VLAN_FLAGS="LOOSE_BINDING,NO_REORDER_HDR"`.  
Deps/Role: alternate representation parse equivalence test.  
Risks/Study: dedicated key vs flags precedence.

### `ifcfg-test-vlan-trailing-spaces`
Purpose: parser tolerance for trailing whitespace and quoted fields.  
Key: many lines with extra spaces.  
Deps/Role: lexer trimming robustness.  
Risks/Study: avoid preserving accidental trailing spaces in normalized output.

### `ifcfg-test-vlan-vlanid-use`
Purpose: VLAN with conflicting ID sources (`DEVICE eth0.9`, `VLAN_ID=10`).  
Key: explicit ID should win in expected output companion.  
Deps/Role: precedence test for VLAN ID derivation.  
Risks/Study: mismatched source values can silently rewire network segment.

### `ifcfg-test-vlan-vlanid-use.cexpected`
Purpose: normalized expected output for above conflict case.  
Key: `PHYSDEV=eth0`, `VLAN_ID=10`, keeps `DEVICE=eth0.9`.  
Deps/Role: documents precedence and normalization contract.  
Risks/Study: “device suffix mismatch allowed” can surprise operators.

### `ifcfg-test-wifi-band-6ghz`
Purpose: Wi-Fi read fixture for 6 GHz band.  
Key: `BAND=6GHz`, managed mode, DHCP.  
Deps/Role: parser support for 6 GHz token.  
Risks/Study: older validation code might reject this band.

### `ifcfg-test-wifi-band-6ghz-channel-mismatch`
Purpose: invalid band/channel combination fixture.  
Key: `BAND=6GHz`, `CHANNEL=14`.  
Deps/Role: validation/error handling test.  
Risks/Study: channel-plan checks must reject impossible combos.

### `ifcfg-test-wifi-band-a`
Purpose: 5 GHz band read fixture.  
Key: `BAND=a`, normal managed profile.  
Deps/Role: baseline band parsing coverage.  
Risks/Study: interaction with channel-specific constraints.

### `ifcfg-test-wifi-band-a-channel-mismatch`
Purpose: invalid channel for 5 GHz band.  
Key: `BAND=a`, `CHANNEL=9`.  
Deps/Role: band/channel validator test.  
Risks/Study: robust rejection vs silent correction behavior.

### `ifcfg-test-wifi-band-bg-channel-mismatch`
Purpose: invalid 2.4GHz bg channel case.  
Key: `BAND=bg`, `CHANNEL=183`.  
Deps/Role: validation test for extreme out-of-range channel.  
Risks/Study: regional channel tables should still bound-check.

### `ifcfg-test-wifi-dynamic-wep-leap`
Purpose: dynamic WEP via 802.1X LEAP fixture.  
Key: `KEY_MGMT=IEEE8021X`, `CIPHER_GROUP="WEP40 WEP104"`, EAP LEAP identity.  
Deps/Role: legacy enterprise Wi-Fi parser path.  
Risks/Study: mixed old security modes; easy regression in key mgmt mapping.

### `ifcfg-test-wifi-hidden`
Purpose: hidden SSID read fixture.  
Key: `SSID_HIDDEN=yes`.  
Deps/Role: import hidden-network flag from ifcfg.  
Risks/Study: active scanning implications not encoded here.

### `ifcfg-test-wifi-leap`
Purpose: LEAP Wi-Fi auth read fixture.  
Key: `SECURITYMODE=LEAP`, `KEY_MGMT=IEEE8021X`, identity.  
Deps/Role: legacy auth mapping coverage.  
Risks/Study: capitalization (`LEAP` vs `leap`) normalization.

### `ifcfg-test-wifi-leap-agent`
Purpose: LEAP with agent-provided secret flags.  
Key: `IEEE_8021X_PASSWORD_FLAGS=user`.  
Deps/Role: secret-agent flag parsing.  
Risks/Study: flag token parsing (`user`, `ask`, combo) must be exact.

### `ifcfg-test-wifi-leap-always-ask`
Purpose: LEAP with always-ask password semantics.  
Key: `IEEE_8021X_PASSWORD_FLAGS="user ask"`.  
Deps/Role: multi-token secret flag handling.  
Risks/Study: spacing/quotes alter parsed flag bitmask.

### `ifcfg-test-wifi-mac-random-always`
Purpose: Wi-Fi MAC randomization “always” input.  
Key: `MAC_ADDRESS_RANDOMIZATION=always`.  
Deps/Role: read-path policy mapping.  
Risks/Study: conflicts with explicit MACADDR elsewhere.

### `ifcfg-test-wifi-mac-random-default`
Purpose: Wi-Fi randomization default input.  
Key: `MAC_ADDRESS_RANDOMIZATION=default`.  
Deps/Role: default policy import.  
Risks/Study: version-dependent defaults.

### `ifcfg-test-wifi-mac-random-missing`
Purpose: Wi-Fi randomization omitted case.  
Key: no randomization key.  
Deps/Role: tests inferred policy defaults.  
Risks/Study: implicit defaults differ by distro policy.

### `ifcfg-test-wifi-mac-random-never`
Purpose: Wi-Fi randomization disabled input.  
Key: `MAC_ADDRESS_RANDOMIZATION=never`.  
Deps/Role: explicit disable policy read path.  
Risks/Study: should align with `MACADDR=permanent` write behavior.

### `ifcfg-test-wifi-open`
Purpose: open Wi-Fi managed profile with route metrics/autoconnect priority.  
Key: `AUTOCONNECT_PRIORITY=-1`, `IPV4_ROUTE_METRIC`, `IPV6_ROUTE_METRIC`.  
Deps/Role: tests metric and priority import on Wi-Fi.  
Risks/Study: metric defaults interplay with defroute behavior.

### `ifcfg-test-wifi-open-auto`
Purpose: open Wi-Fi with `MODE=Auto`.  
Key: `MODE=Auto` atypical vs Managed.  
Deps/Role: mode token parsing compatibility.  
Risks/Study: legacy mode aliases may collapse to Managed.

### `ifcfg-test-wifi-open-ssid-bad-hex`
Purpose: malformed hex-encoded SSID negative case.  
Key: `ESSID=0x626cxx`.  
Deps/Role: SSID parser validation.  
Risks/Study: parser must avoid partial decode corruption.

### `ifcfg-test-wifi-open-ssid-hex`
Purpose: valid hex-encoded SSID input.  
Key: `ESSID=0x626c6168...`.  
Deps/Role: decode/normalize SSID bytes test.  
Risks/Study: non-UTF8 or binary SSID handling nuances.

### `ifcfg-test-wifi-open-ssid-long-hex`
Purpose: overlong hex SSID edge case.  
Key: very long `ESSID=0x...AA`.  
Deps/Role: length enforcement test.  
Risks/Study: 32-byte SSID max must be respected.

### `ifcfg-test-wifi-open-ssid-long-quoted`
Purpose: escaped quoted SSID stress test.  
Key: embedded `\"` and `\\` sequences.  
Deps/Role: string unescape correctness.  
Risks/Study: escaping bugs can alter literal SSID bytes.

### `ifcfg-test-wifi-open-ssid-quoted`
Purpose: shorter quoted/escaped SSID case.  
Key: `ESSID="foo\"bar\\"`.  
Deps/Role: baseline escape parser behavior.  
Risks/Study: trailing backslash handling is fragile.

### `ifcfg-test-wifi-owe`
Purpose: WPA3 OWE key-management fixture.  
Key: `KEY_MGMT=OWE`.  
Deps/Role: modern key-mgmt token support.  
Risks/Study: unsupported supplicant backends should be handled gracefully.

### `ifcfg-test-wifi-sae`
Purpose: WPA3 SAE fixture.  
Key: `KEY_MGMT=SAE`.  
Deps/Role: parser support for SAE networks.  
Risks/Study: passphrase requirements in companion keys file.

### `ifcfg-test-wifi-wep`
Purpose: WEP restricted-mode fixture.  
Key: `SECURITYMODE=restricted`.  
Deps/Role: WEP auth mode mapping.  
Risks/Study: key source external, insecure mode retained for compatibility only.

### `ifcfg-test-wifi-wep-104-ascii`
Purpose: WEP open auth fixture for 104-bit ASCII key path.  
Key: `SECURITYMODE=open`.  
Deps/Role: paired with key file `KEY1=s:...`.  
Risks/Study: ASCII prefix `s:` semantics must be preserved.

### `ifcfg-test-wifi-wep-40-ascii`
Purpose: WEP open auth fixture for 40-bit ASCII key path.  
Key: same core fields, shorter key in companion file.  
Deps/Role: key-length dependent validation coverage.  
Risks/Study: wrong key length handling.

### `ifcfg-test-wifi-wep-adhoc`
Purpose: Ad-Hoc WEP fixture.  
Key: `MODE=Ad-Hoc`, `PEERDNS=no`, explicit DNS.  
Deps/Role: tests ad-hoc mode + WEP compatibility parsing.  
Risks/Study: ad-hoc security constraints differ from infra mode.

### `ifcfg-test-wifi-wep-agent-keys`
Purpose: WEP with agent-managed secrets and default key index.  
Key: `WEP_KEY_FLAGS=user`, `DEFAULTKEY=1` absent here in this variant.  
Deps/Role: secret-flags import path for WEP.  
Risks/Study: missing actual key should require agent interaction.

### `ifcfg-test-wifi-wep-eap-ttls-chap`
Purpose: hybrid Wi-Fi 802.1X TTLS/CHAP fixture.  
Key: `KEY_MGMT=IEEE8021X`, `EAP_METHODS=TTLS`, inner auth `CHAP`.  
Deps/Role: enterprise Wi-Fi parser mapping.  
Risks/Study: cert path fields are filenames, not cert blobs.

### `ifcfg-test-wifi-wep-no-keys`
Purpose: WEP profile with no key material present.  
Key: `DEFAULTKEY=1` but no KEY values.  
Deps/Role: negative/agent prompt behavior.  
Risks/Study: connection should not be treated complete without secret source.

### `ifcfg-test-wifi-wep-passphrase`
Purpose: WEP passphrase-based fixture.  
Key: `SECURITYMODE=open`; key in companion `KEY_PASSPHRASE1`.  
Deps/Role: passphrase-to-key derivation path coverage.  
Risks/Study: key derivation may be backend-specific.

### `ifcfg-test-wifi-wpa-eap-suite-b-192-tls`
Purpose: WPA-EAP Suite-B-192 enterprise fixture.  
Key: `KEY_MGMT=WPA-EAP-SUITE-B-192`, EAP-TLS cert/key paths.  
Deps/Role: high-security auth mode parser support.  
Risks/Study: crypto policy compatibility (Suite-B requirements).

### `ifcfg-test-wifi-wpa-eap-tls`
Purpose: WPA-EAP TLS enterprise baseline.  
Key: cipher lists, `KEY_MGMT=WPA-EAP`, cert/private-key paths.  
Deps/Role: classic EAP-TLS mapping test.  
Risks/Study: duplicate `ONBOOT` line tests last-value handling.

### `ifcfg-test-wifi-wpa-eap-ttls-tls`
Purpose: TTLS outer with EAP-TLS inner fixture.  
Key: outer/inner cert and private key fields.  
Deps/Role: nested 802.1X method mapping validation.  
Risks/Study: inner credential field naming (`INNER_*`) must map correctly.

### `ifcfg-test-wifi-wpa-psk`
Purpose: WPA-PSK Wi-Fi fixture with mixed cipher support.  
Key: `KEY_MGMT=WPA-PSK`, `WPA_ALLOW_WPA/WPA2=yes`, odd `CTCPROT=no-newline`.  
Deps/Role: PSK parser baseline + unknown variable retention behavior.  
Risks/Study: unknown keys should not break parse; secret in keys file.

### `ifcfg-test-wifi-wpa-psk-2`
Purpose: second WPA-PSK sample with different SSID/channel.  
Key: same security fields, different ESSID.  
Deps/Role: paired with special-character PSK in keys file.  
Risks/Study: quote/escape handling in secret file.

### `ifcfg-test-wifi-wpa-psk-adhoc`
Purpose: WPA-PSK in Ad-Hoc mode.  
Key: `MODE=Ad-Hoc`, CCMP-only ciphers.  
Deps/Role: uncommon combination support test.  
Risks/Study: not all stacks support WPA-PSK adhoc equally.

### `ifcfg-test-wifi-wpa-psk-hex`
Purpose: WPA-PSK fixture expecting raw hex key ingestion.  
Key: standard WPA-PSK fields.  
Deps/Role: paired with unquoted 64-hex PSK key file.  
Risks/Study: hex-length validation and quote tolerance.

### `ifcfg-test-wifi-wpa-psk-unquoted`
Purpose: WPA-PSK with short unquoted token in keys file.  
Key: same profile metadata.  
Deps/Role: tests parser interpretation of unquoted non-64 PSK as passphrase.  
Risks/Study: ambiguity between hex and passphrase.

### `ifcfg-test-wifi-wpa-psk-unquoted2`
Purpose: WPA-PSK with quoted 64-hex-like key value.  
Key: same profile metadata.  
Deps/Role: distinguishes quoted-string handling from raw hex mode.  
Risks/Study: quoted 64-hex may need passphrase treatment, not raw key.

### `ifcfg-test-wired-802-1X-subj-matches`
Purpose: wired 802.1X read fixture with cert subject constraints.  
Key: `IEEE_8021X_SUBJECT_MATCH`, phase2 matches, PEAP/GTC.  
Deps/Role: source for corresponding `.cexpected` write test.  
Risks/Study: ordering of subject-match fields should roundtrip deterministically.

### `ifcfg-test-wired-802-1x-password-raw`
Purpose: wired 802.1X TTLS fixture with raw password blob and PIN flags.  
Key: `IEEE_8021X_PASSWORD_RAW`, commented PIN, `PIN_FLAGS=0`.  
Deps/Role: tests raw-secret and PIN precedence semantics.  
Risks/Study: handling raw binary-like secrets must avoid accidental decoding.

### `ifcfg-test-wired-802-1x-ttls-eapgtc`
Purpose: wired TTLS/EAP-GTC with ask-password flags.  
Key: `IEEE_8021X_PASSWORD_FLAGS=ask`.  
Deps/Role: secret-agent flag mapping for wired 802.1X.  
Risks/Study: token alias (`ask` vs `user ask`) differences.

### `ifcfg-test-wired-8021x-peap-mschapv2`
Purpose: wired PEAP/MSCHAPv2 enterprise fixture.  
Key: `PEAP_FORCE_NEW_LABEL=yes`, anon identity, OpenSSL ciphers override.  
Deps/Role: advanced PEAP options parser coverage.  
Risks/Study: security-level override may be deprecated in strict crypto policies.

### `ifcfg-test-wired-8021x-tls-agent`
Purpose: wired EAP-TLS with agent-managed private-key password.  
Key: `PRIVATE_KEY_PASSWORD_FLAGS=user`.  
Deps/Role: secret flag behavior for cert-based wired auth.  
Risks/Study: external secret-agent dependency.

### `ifcfg-test-wired-8021x-tls-always`
Purpose: wired EAP-TLS with always-ask private-key password.  
Key: `PRIVATE_KEY_PASSWORD_FLAGS="user ask"`.  
Deps/Role: multi-flag secret semantics.  
Risks/Study: parse must preserve both user+ask bits.

### `ifcfg-test-wired-8021x-tls-p12-no-client-cert`
Purpose: wired TLS using PKCS#12 private key only (no explicit client cert).  
Key: `PRIVATE_KEY=test_client.p12`, direct password value.  
Deps/Role: parser path where cert and key bundle are combined.  
Risks/Study: PKCS#12 handling differs from PEM split-cert mode.

### `ifcfg-test-wired-auto-negotiate-on`
Purpose: rich ethernet fixture for ethtool parse including WOL and autoneg on.  
Key: `ETHTOOL_OPTS="wol ... autoneg on speed 100"`, dual-stack static-ish fields.  
Deps/Role: read-path ethtool token extraction coverage.  
Risks/Study: mixed options and order sensitivity; unknown tokens elsewhere tested separately.

### `ifcfg-test-wired-autoip`
Purpose: BOOTPROTO autoip fixture.  
Key: `BOOTPROTO=autoip`, `DEVTIMEOUT=2.6`.  
Deps/Role: link-local/zeroconf IPv4 method parsing.  
Risks/Study: fractional timeout parsing and method mapping.

### `ifcfg-test-wired-ctc-static`
Purpose: IBM CTC device static profile.  
Key: `TYPE=CTC`, `SUBCHANNELS`, `NETTYPE=ctc`, `CTCPROT=0`.  
Deps/Role: s390-specific parser coverage.  
Risks/Study: platform-specific fields should not affect generic ethernet logic.

### `ifcfg-test-wired-defroute-no`
Purpose: per-connection never-default route flags.  
Key: `DEFROUTE=no`, `IPV6_DEFROUTE=no`.  
Deps/Role: maps to NM “never-default” for both families.  
Risks/Study: interaction with global `network` file defaults.

### `ifcfg-test-wired-defroute-no-gatewaydev-yes`
Purpose: same as above but with companion global file asserting gatewaydev.  
Key: local `DEFROUTE=no` plus external `network-*` fixture.  
Deps/Role: precedence test local vs global default device.  
Risks/Study: route default should remain disabled for this profile.

### `ifcfg-test-wired-dhcp`
Purpose: DHCP + DHCPv6 option fixture with hostnames/flags and DNS overrides.  
Key: `DHCP_FQDN`, `DHCP_HOSTNAME_FLAGS`, `DHCPV6C=yes`, `DHCPV6_HOSTNAME*`.  
Deps/Role: parser for DHCP option surface area.  
Risks/Study: duplicated `IPV6INIT` lines test overwrite semantics.

### `ifcfg-test-wired-dhcp-plus-ip`
Purpose: DHCP profile with additional static IPv4/IPv6 addresses.  
Key: `BOOTPROTO=dhcp` plus `IPADDR/PREFIX`, `IPADDR1`, gateway, `IPV6ADDR_SECONDARIES`.  
Deps/Role: mixed auto + manual addresses behavior.  
Risks/Study: precedence of DHCP-provided route/DNS vs static extras.

### `ifcfg-test-wired-dhcp-send-hostname`
Purpose: simple DHCP hostname send fixture.  
Key: `DHCP_HOSTNAME="svata-pulec"`.  
Deps/Role: dhcp send-hostname setting import.  
Risks/Study: hostname vs FQDN flags precedence.

### `ifcfg-test-wired-dhcp6-only`
Purpose: IPv6 DHCP-only style profile.  
Key: `DHCPV6C=yes`, `IPV6_AUTOCONF=no`, no IPv4 BOOTPROTO.  
Deps/Role: parse IPv6-only auto config path.  
Risks/Study: absent IPv4 method default should not become DHCP implicitly.

### `ifcfg-test-wired-dhcpv6-hostname-fallback`
Purpose: DHCPv6 hostname fallback behavior fixture.  
Key: `DHCP_HOSTNAME="fully.qualified.domain"` with dual-stack DHCP.  
Deps/Role: tests hostname reuse when v6-specific hostname absent.  
Risks/Study: fallback rules can differ by NM version.

### `ifcfg-test-wired-global-gateway`
Purpose: profile relying on global `network` file gateway.  
Key: static IPv4 without local `GATEWAY`; companion has `GATEWAY=...`.  
Deps/Role: integration with `/etc/sysconfig/network` semantics.  
Risks/Study: global gateway may be ignored in some modes/configurations.

### `ifcfg-test-wired-global-gateway-ignore`
Purpose: DHCP profile where global gateway should be ignored.  
Key: DHCP method local; companion global gateway exists.  
Deps/Role: precedence test for DHCP-managed default route.  
Risks/Study: incorrect merge could force wrong default route.

### `ifcfg-test-wired-ipv4-manual-1`
Purpose: manual IPv4 with indexed addresses starting at 0.  
Key: `IPADDR0..2`, `PREFIX0..2`, gateway, ACD/ARP timings.  
Deps/Role: parser support for index-based multi-address conventions.  
Risks/Study: 0-based vs 1-based index handling differences.

### `ifcfg-test-wired-ipv4-manual-2`
Purpose: manual IPv4 mixed unindexed + indexed addresses.  
Key: `IPADDR`, `IPADDR2`, `IPADDR3`.  
Deps/Role: parser normalization across mixed schemes.  
Risks/Study: missing index `1` gap behavior.

### `ifcfg-test-wired-ipv4-manual-3`
Purpose: manual IPv4 with only higher indexes populated.  
Key: starts at `IPADDR2`.  
Deps/Role: sparse-index parsing test.  
Risks/Study: parser should not drop addresses due to absent base key.

### `ifcfg-test-wired-ipv4-manual-4`
Purpose: manual IPv4 with contiguous unindexed+indexed set.  
Key: `IPADDR`, `IPADDR1`, `IPADDR2`.  
Deps/Role: canonical positive case for multi-address import.  
Risks/Study: consistent ordering when serializing back.

### `ifcfg-test-wired-ipv6-manual`
Purpose: dual-stack profile with manual IPv6 and DNS/domain mix.  
Key: `IPV6_AUTOCONF=no`, primary+secondary IPv6 addresses, `DOMAIN=...`.  
Deps/Role: IPv6 manual address parser plus resolver mapping.  
Risks/Study: domain key sometimes interpreted as IPv4 domain, but used for both.

### `ifcfg-test-wired-ipv6-only`
Purpose: IPv6-only profile with IPv6 DNS/domain keys.  
Key: `DNS1` IPv6, `IPV6_DOMAIN`, no IPv4 IPADDR.  
Deps/Role: tests pure IPv6 connection parsing.  
Risks/Study: BOOTPROTO absence/implicit IPv4 disable handling.

### `ifcfg-test-wired-ipv6-only-1`
Purpose: IPv6-only with explicit empty IPv4 variables.  
Key: `IPADDR=`, `GATEWAY=`, `NETMASK=`, `BOOTPROTO=static`.  
Deps/Role: parser handling of blank IPv4 fields.  
Risks/Study: blank strings should not create invalid IPv4 config entries.

### `ifcfg-test-wired-never-default`
Purpose: fixture to combine with global `network` defaultdev data.  
Key: local DHCP + IPv6 autoconf; companion defines gateway devices.  
Deps/Role: tests global default-device precedence logic.  
Risks/Study: comment notes `IPV6_DEFAULTGW` device wins over `IPV6_DEFAULTDEV`.

### `ifcfg-test-wired-obsolete-gateway-n`
Purpose: backward-compat read of obsolete `GATEWAY<n>`.  
Key: `GATEWAY1` with `IPADDR1/PREFIX1`.  
Deps/Role: legacy parser compatibility path.  
Risks/Study: avoid promoting obsolete keys over modern route files unexpectedly.

### `ifcfg-test-wired-qeth-static`
Purpose: IBM QETH static profile fixture.  
Key: `NETTYPE=qeth`, `SUBCHANNELS`, `PORTNAME`, `OPTIONS='layer2=1...'`.  
Deps/Role: s390 qeth-specific parsing coverage.  
Risks/Study: quoted options parsing and MACADDR vs HWADDR naming.

### `ifcfg-test-wired-shared-plus-ip`
Purpose: IPv4 shared method with extra static addresses.  
Key: `BOOTPROTO=shared`, primary static address + ignored additional IPADDR1/2.  
Deps/Role: tests that shared mode ignores unsupported extra static config.  
Risks/Study: users may expect extras to apply; must be documented.

### `ifcfg-test-wired-static`
Purpose: canonical static wired profile with dual-stack extras.  
Key: static IPv4 with netmask/gateway, manual IPv6, resolver options placeholders.  
Deps/Role: main static parser regression baseline.  
Risks/Study: empty `RES_OPTIONS`/`IPV6_RES_OPTIONS` treatment.

### `ifcfg-test-wired-static-bootproto`
Purpose: static profile using `BOOTPROTO=static` synonym.  
Key: similar to static case with ipv6 disabled.  
Deps/Role: compatibility for `none` vs `static` method tokens.  
Risks/Study: method normalization consistency.

### `ifcfg-test-wired-static-no-prefix-16`
Purpose: static IPv4 without prefix/netmask (Class B-like IP).  
Key: `IPADDR=172.16.3.4` with gateway only.  
Deps/Role: tests inferred prefix behavior.  
Risks/Study: classful inference may be legacy/undesired in modern setups.

### `ifcfg-test-wired-static-no-prefix-24`
Purpose: static IPv4 missing prefix/netmask (Class C-like IP).  
Key: `IPADDR=192.168.1.5`.  
Deps/Role: inference path for /24 default assumption.  
Risks/Study: inference can be wrong on non-classful subnets.

### `ifcfg-test-wired-static-no-prefix-8`
Purpose: static IPv4 missing prefix/netmask (Class A-like IP).  
Key: `IPADDR=10.11.12.13`.  
Deps/Role: classful /8 inference test.  
Risks/Study: same legacy inference caveat.

### `ifcfg-test-wired-static-routes`
Purpose: static profile paired with route file in new format.  
Key: DNS2 contains `#` suffix to test literal parser behavior.  
Deps/Role: base ifcfg for `route-test-wired-static-routes`.  
Risks/Study: `#` may be value or comment depending parser rules.

### `ifcfg-test-wired-static-routes-legacy`
Purpose: static profile paired with legacy route syntax file.  
Key: straightforward static fields.  
Deps/Role: integration with `route-test-wired-static-routes-legacy`.  
Risks/Study: route parser, not this file, carries main complexity.

### `ifcfg-test-wired-unknown-ethtool-opt`
Purpose: ethtool options fixture containing unknown tokens.  
Key: `ETHTOOL_OPTS="unknown1 ... unkwnown2 ..."`.  
Deps/Role: parser should extract known options and preserve/ignore unknowns safely.  
Risks/Study: typo tokens must not break known-option parsing.

### `ifcfg-test-wired-wake-on-lan`
Purpose: WOL + speed/duplex/autoneg off ethtool fixture.  
Key: `ETHTOOL_OPTS="speed 100 duplex full wol apgs ... autoneg off"`.  
Deps/Role: comprehensive WOL parser behavior.  
Risks/Study: option precedence (`autoneg off` with speed/duplex) matters.

### `ifcfg-test-write-unknown-1`
Purpose: malformed multiline/unknown variables fixture.  
Key: broken quotes, invalid lines, nested-like content.  
Deps/Role: tests unknown-line preservation/sanitization writer logic.  
Risks/Study: parser recovery after syntax damage.

### `ifcfg-test-write-unknown-1.expected`
Purpose: expected sanitized rewrite from malformed unknown file #1.  
Key: problematic lines converted to `#NM:` comments; surviving keys normalized.  
Deps/Role: documents writer’s lossy-repair strategy.  
Risks/Study: commenting policy must avoid data loss beyond malformed spans.

### `ifcfg-test-write-unknown-2`
Purpose: simpler malformed multiline unknown fixture.  
Key: unterminated single-quote around `FOO`.  
Deps/Role: tests minimal repair path.  
Risks/Study: multiline lexical spillover containment.

### `ifcfg-test-write-unknown-2.expected`
Purpose: expected repaired output for unknown #2.  
Key: `FOO=` and malformed lines commented with `#NM:`.  
Deps/Role: deterministic recovery contract.  
Risks/Study: ensuring idempotent rewrites after first repair.

### `ifcfg-test-write-unknown-3`
Purpose: malformed quotes mixed single/double edge case.  
Key: `FOO='`, `BAR="` then dangling `'`.  
Deps/Role: lexer recovery stress case.  
Risks/Study: cross-variable contamination risk.

### `ifcfg-test-write-unknown-3.expected`
Purpose: expected sanitized output for malformed unknown #3.  
Key: both vars emptied; bad source lines preserved as `#NM:` comments.  
Deps/Role: confirms resilient rewrite behavior.  
Risks/Study: preserving forensic context vs clean config tradeoff.

### `ifcfg-test-write-unknown-4`
Purpose: complex duplicate-key/malformed-value behavior fixture.  
Key: repeated `IPADDR`, invalid `$'...'` escapes, broken quoted blocks.  
Deps/Role: tests overwrite semantics and invalid literal handling.  
Risks/Study: comments note parser intentionally line-based, not full shell semantics.

### `ifcfg-test-write-unknown-4.expected`
Purpose: expected result after setting replacement in unknown #4.  
Key: earlier `IPADDR` defs removed; `set-by-test*` inserted; invalid metrics commented.  
Deps/Role: documents duplicate-key replacement policy.  
Risks/Study: non-shell parsing accepted by design; may surprise readers.

### `ifcfg-test_roundtrip_ethtool-1.cexpected`
Purpose: roundtrip expected with no ethtool opts retained.  
Key: no `ETHTOOL_OPTS` in output.  
Deps/Role: baseline for ethtool command parsing none/empty case.  
Risks/Study: accidental emission of empty opts string.

### `ifcfg-test_roundtrip_ethtool-2.cexpected`
Purpose: roundtrip expected for pause settings command form.  
Key: `ETHTOOL_OPTS="-A net0"`.  
Deps/Role: validates preservation of compact ethtool command.  
Risks/Study: interface placeholder `net0` normalization assumptions.

### `ifcfg-test_roundtrip_ethtool-3.cexpected`
Purpose: roundtrip expected for simple autoneg command.  
Key: `ETHTOOL_OPTS="autoneg on"`.  
Deps/Role: canonical tokenized representation path.  
Risks/Study: whether command-style vs shorthand forms canonicalize.

### `ifcfg-test_roundtrip_ethtool-4.cexpected`
Purpose: roundtrip expected for offload toggling command.  
Key: `ETHTOOL_OPTS="-K net0 rx on"`.  
Deps/Role: coverage of `-K` command parse/write.  
Risks/Study: option ordering and spacing significance.

### `ifcfg-test_roundtrip_ethtool-5.cexpected`
Purpose: roundtrip expected for multi-command chain.  
Key: `autoneg on ; -K net0 rx on`.  
Deps/Role: command concatenation serialization with separators.  
Risks/Study: semicolon escaping and parser split robustness.

### `ifcfg-test_roundtrip_ethtool-6.cexpected`
Purpose: roundtrip expected for autoneg + pause-autoneg off.  
Key: `autoneg on ; -A net0 pause-autoneg off`.  
Deps/Role: multiple ethtool subcommand support.  
Risks/Study: command subset compatibility with runtime ethtool versions.

### `ifcfg-test_roundtrip_ethtool-7.cexpected`
Purpose: roundtrip expected for ring-buffer tuning command.  
Key: `autoneg on ; -G net0 rx 512`.  
Deps/Role: `-G` parsing/writing coverage.  
Risks/Study: numeric bounds validation not visible here.

### `ifcfg-test_roundtrip_ethtool-8.cexpected`
Purpose: roundtrip expected for autoneg + pause command.  
Key: `autoneg on ; -A net0`.  
Deps/Role: partial command retention behavior.  
Risks/Study: commands missing explicit values may be ambiguous.

### `ifcfg-test_roundtrip_ethtool-9.cexpected`
Purpose: roundtrip expected for three-command chain.  
Key: `autoneg on ; -G ... ; -A ...`.  
Deps/Role: max complexity case for ethtool string serializer.  
Risks/Study: deterministic command order must remain stable for tests.

### `ifcfg-test_write_wired_auto_negotiate_on.cexpected`
Purpose: expected write for autoneg-on with offload toggles.  
Key: `ETHTOOL_OPTS="autoneg on ; -K net0 rxvlan off tx on"`.  
Deps/Role: writer mapping from NM ethtool features to chain string.  
Risks/Study: offload option names are backend/version sensitive.

### `keys-test-wifi-dynamic-wep-leap`
Purpose: secret file for dynamic WEP/LEAP fixture.  
Key: `IEEE_8021X_PASSWORD="foobar baz"`.  
Deps/Role: paired with ifcfg base file in tests.  
Risks/Study: secrets are test plaintext; production handling differs.

### `keys-test-wifi-leap`
Purpose: LEAP password secret file.  
Key: `IEEE_8021X_PASSWORD=...`.  
Deps/Role: complements `ifcfg-test-wifi-leap*`.  
Risks/Study: strict key naming must match parser expectations.

### `keys-test-wifi-sae`
Purpose: SAE passphrase secret file.  
Key: `WPA_PSK="The king is dead."`.  
Deps/Role: paired with `ifcfg-test-wifi-sae`.  
Risks/Study: quoted passphrase with punctuation parsing.

### `keys-test-wifi-wep`
Purpose: WEP hex key secret file.  
Key: `KEY=...` 26-hex.  
Deps/Role: paired with restricted/open WEP profiles.  
Risks/Study: hex length validation.

### `keys-test-wifi-wep-104-ascii`
Purpose: 104-bit ASCII WEP key file.  
Key: `KEY1=s:LoremIpsumSit`.  
Deps/Role: tests ASCII prefix handling.  
Risks/Study: exact `s:` prefix semantics.

### `keys-test-wifi-wep-40-ascii`
Purpose: 40-bit ASCII WEP key file.  
Key: `KEY1=s:Lorem`.  
Deps/Role: short ASCII key-path coverage.  
Risks/Study: key-length boundary checks.

### `keys-test-wifi-wep-adhoc`
Purpose: WEP key for ad-hoc profile.  
Key: `KEY=...` hex.  
Deps/Role: paired with ad-hoc WEP fixture.  
Risks/Study: ad-hoc mode compatibility.

### `keys-test-wifi-wep-eap-ttls-chap`
Purpose: TTLS/CHAP password secret.  
Key: `IEEE_8021X_PASSWORD="foobar baz"`.  
Deps/Role: companion for enterprise WEP/EAP profile.  
Risks/Study: secret-key namespace correctness.

### `keys-test-wifi-wep-passphrase`
Purpose: WEP passphrase input secret file.  
Key: `KEY_PASSPHRASE1="foobar222blahblah"`.  
Deps/Role: passphrase derivation test support.  
Risks/Study: passphrase may derive to varying key indexes if mishandled.

### `keys-test-wifi-wpa-eap-tls`
Purpose: private-key password for WPA-EAP TLS.  
Key: `IEEE_8021X_PRIVATE_KEY_PASSWORD="test1"`.  
Deps/Role: paired with TLS cert/key ifcfg profile.  
Risks/Study: secret flags vs inline secret precedence.

### `keys-test-wifi-wpa-eap-ttls-tls`
Purpose: inner private-key password for TTLS+TLS.  
Key: `IEEE_8021X_INNER_PRIVATE_KEY_PASSWORD="test1"`.  
Deps/Role: nested-secret mapping coverage.  
Risks/Study: outer/inner key separation must be preserved.

### `keys-test-wifi-wpa-psk`
Purpose: WPA-PSK passphrase secret.  
Key: phrase with punctuation/spaces.  
Deps/Role: companion for `ifcfg-test-wifi-wpa-psk`.  
Risks/Study: quoting/escaping in keys parser.

### `keys-test-wifi-wpa-psk-2`
Purpose: WPA-PSK with complex symbols/backticks/quotes.  
Key: heavily escaped string.  
Deps/Role: stress parsing and persistence of special chars.  
Risks/Study: shell-like escaping pitfalls.

### `keys-test-wifi-wpa-psk-adhoc`
Purpose: WPA-PSK secret for adhoc variant.  
Key: same phrase as primary PSK fixture.  
Deps/Role: paired with ad-hoc WPA profile.  
Risks/Study: consistent secret handling across modes.

### `keys-test-wifi-wpa-psk-hex`
Purpose: raw 64-hex WPA key fixture.  
Key: unquoted 64-hex `WPA_PSK=`.  
Deps/Role: distinguishes hex key vs passphrase logic.  
Risks/Study: accidental passphrase interpretation.

### `keys-test-wifi-wpa-psk-unquoted`
Purpose: short unquoted WPA token file.  
Key: `WPA_PSK=5433...` short hex-like value.  
Deps/Role: ambiguity test for token classification.  
Risks/Study: should likely be passphrase, not PMK.

### `keys-test-wifi-wpa-psk-unquoted2`
Purpose: quoted 64-hex-like WPA token file.  
Key: quoted long hex string.  
Deps/Role: tests quoted string handling regardless length.  
Risks/Study: quote presence should affect interpretation.

### `keys-test-wired-802-1x-password-raw`
Purpose: PIN secret companion for wired raw-password fixture.  
Key: `IEEE_8021X_PIN=hallo2`.  
Deps/Role: validates external secret override/supplement behavior.  
Risks/Study: precedence with commented inline pin in ifcfg.

### `keys-test-wired-8021x-peap-mschapv2`
Purpose: PEAP password secret file.  
Key: `IEEE_8021X_PASSWORD="foobar baz"`.  
Deps/Role: paired with wired PEAP profile.  
Risks/Study: secret flags not present; direct secret storage path.

### `network-test-wired-defroute-no-gatewaydev-yes`
Purpose: global network file fixture for default gateway device hints.  
Key: `GATEWAYDEV=eth0`, `IPV6_DEFAULTDEV=eth0`.  
Deps/Role: merged with per-ifcfg defroute tests.  
Risks/Study: global device hints should not override `DEFROUTE=no`.

### `network-test-wired-global-gateway`
Purpose: global gateway fixture.  
Key: `GATEWAY=192.168.1.2`.  
Deps/Role: used when ifcfg omits gateway.  
Risks/Study: global route import policy is context-dependent.

### `network-test-wired-global-gateway-ignore`
Purpose: global gateway fixture for ignore-case test.  
Key: same global `GATEWAY`.  
Deps/Role: paired with DHCP ifcfg where global should be ignored.  
Risks/Study: incorrect merge may create conflicting default routes.

### `network-test-wired-never-default`
Purpose: global defaults fixture for never-default route logic.  
Key: `GATEWAYDEV`, `IPV6_DEFAULTDEV`, `IPV6_DEFAULTGW=...%eth0`.  
Deps/Role: tests precedence between default dev and gw-with-scope interface.  
Risks/Study: comment defines expected precedence; critical for parser behavior.

### `route-test-static-routes-legacy`
Purpose: legacy route file with `ip route add`-style lines.  
Key: CIDR routes, metrics, route without gateway (`8.8.8.8/32 metric 12`).  
Deps/Role: parsed alongside `ifcfg-test-static-routes-legacy`.  
Risks/Study: free-form legacy syntax tolerance and partial route validity.

### `route-test-wired-static-routes`
Purpose: indexed route variable format fixture.  
Key: `ADDRESSn/NETMASKn/GATEWAYn/METRICn/OPTIONSn` and local route option.  
Deps/Role: modern route file parser coverage.  
Risks/Study: complex `OPTIONS` tokenization and per-index consistency.

### `route-test-wired-static-routes-legacy`
Purpose: messy legacy route syntax stress file.  
Key: malformed/indented lines, `(null)` gateway, `local 1.2.3.4`.  
Deps/Role: robustness tests for permissive route parser.  
Risks/Study: invalid lines should be ignored without aborting valid ones.

### `route6-test-wired-ipv6-manual`
Purpose: IPv6 route file fixture.  
Key: explicit route, ignored default route comment case, route without `via`, advanced attrs (`from`, `src`, `mtu`, `cwnd`).  
Deps/Role: IPv6 route parser integration with ipv6-manual profile.  
Risks/Study: default route intentionally ignored by reader per comment.

### `test1_key_and_cert.pem`
Purpose: combined encrypted RSA private key + certificate test artifact.  
Key: PEM private key, embedded cert text dump and cert block.  
Deps/Role: referenced by multiple 802.1X TLS fixtures as client cert/key material.  
Risks/Study: expired/weak crypto (MD5 signature, old dates) acceptable only for test data.

### `test_ca_cert.pem`
Purpose: CA certificate test artifact for TLS validation fields.  
Key: PEM CA cert used in `IEEE_8021X_CA_CERT`.  
Deps/Role: trust-anchor filename in enterprise auth fixtures.  
Risks/Study: old cert/signature algorithms are intentionally non-production.

### `test_client.p12`
Purpose: PKCS#12 client bundle fixture for p12-based auth tests.  
Key: binary PKCS#12 blob.  
Deps/Role: referenced by `ifcfg-test-wired-8021x-tls-p12-no-client-cert`.  
Risks/Study: binary parsing/encoding handling; avoid text assumptions in tooling.

---

Study note across this group: this directory is primarily an ifcfg-rh parser/writer conformance corpus. Most files are either input fixtures (`ifcfg-*`, `route*`, `network*`, `keys-*`) or expected normalized outputs (`*.cexpected`, `*.expected`). Integration risk is dominated by normalization rules (quoting, ordering, defaults, invalid-line recovery) and legacy compatibility behaviors (aliases, obsolete keys, global network file precedence, route syntaxes).

