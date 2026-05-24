# Research: sources/base-system/networkmanager/src/core/settings/plugins/keyfile/tests/keyfiles/Test_Wired_Connection_MAC_Case

Source group: `group-003989-a44e69e9c165`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `ATT_Data_Connect_BT`
- **Purpose/role:** Read-fixture for a GSM-over-Bluetooth DUN profile (`type=bluetooth`) in keyfile parser tests.
- **Key config:** `[gsm]` APN/credentials + dial number, `[bluetooth] bdaddr/type=dun`, `[serial] baud/parity=o`, IPv4 auto.
- **Dependencies/risks/study notes:** Exercises cross-setting composition (`connection` + `gsm` + `bluetooth` + `serial`); credential-in-file handling and serial parity token interpretation are key checks.

## FILE: `ATT_Data_Connect_Plain`
- **Purpose/role:** Read-fixture for direct GSM modem profile (`type=gsm`) with rich SIM/device metadata.
- **Key config:** `[gsm]` includes `network-id`, `pin`, `device-id`, `sim-id`, `sim-operator-id`; serial `parity=111`.
- **Dependencies/risks/study notes:** Validates GSM setting deserialization and legacy/edge numeric serial parity handling; sensitive fields (`pin`, password) should remain test-only.

## FILE: `Test_Bridge_Component`
- **Purpose/role:** Fixture for a bridge slave/port connection attached to controller `br0`.
- **Key config:** `controller=br0`, `port-type=bridge`, `[bridge-port] priority/hairpin-mode/path-cost`, ethernet MAC.
- **Dependencies/risks/study notes:** Depends on bridge master profile existence; tests port-setting mapping to `NMSettingBridgePort` and controller linkage semantics.

## FILE: `Test_Bridge_Main`
- **Purpose/role:** Fixture for bridge master profile.
- **Key config:** `type=bridge`, `[bridge] interface-name=br0` plus STP timers/priority/multicast-snooping.
- **Dependencies/risks/study notes:** Integrates with bridge component fixtures; timing fields are good parser range/units study points.

## FILE: `Test_Duplicate_Gateways`
- **Purpose/role:** Negative/edge fixture for duplicate/default-gateway sources.
- **Key config:** IPv4 gateway embedded in `address1` and also `gateway=...`; IPv6 has gateway plus per-address gateway token.
- **Dependencies/risks/study notes:** Tests conflict resolution/precedence in keyfile reader; risk is silent override ambiguity.

## FILE: `Test_Enum_Property`
- **Purpose/role:** Enum deserialization fixture.
- **Key config:** `[ipv6] ip6-privacy=2` with `method=auto`.
- **Dependencies/risks/study notes:** Validates integer-to-enum mapping for IPv6 privacy setting; study alongside writer fixtures to confirm canonical output.

## FILE: `Test_Flags_Property`
- **Purpose/role:** Bitflags property parsing fixture on GSM secrets.
- **Key config:** `[gsm] password-flags=5` with APN/user.
- **Dependencies/risks/study notes:** Exercises `NMSettingSecretFlags` parsing; key risk is bitmask misinterpretation across old/new defaults.

## FILE: `Test_GSM_Connection`
- **Purpose/role:** Full GSM + PPP + serial read fixture.
- **Key config:** Extensive `[ppp]` booleans/numerics, serial params (`parity=110`), GSM network-type/band.
- **Dependencies/risks/study notes:** Covers many default/zero-value boundaries and PPP option mapping; good regression anchor for modem stack settings.

## FILE: `Test_InfiniBand_Connection`
- **Purpose/role:** InfiniBand profile read fixture.
- **Key config:** 20-byte InfiniBand MAC, `transport-mode=datagram`, `mtu=1400`.
- **Dependencies/risks/study notes:** Validates `NMSettingInfiniband` field widths and transport enum parsing; strict MAC-length handling is critical.

## FILE: `Test_Intlike_SSID`
- **Purpose/role:** SSID parsing ambiguity fixture (string looks numeric).
- **Key config:** `[802-11-wireless] ssid=101`.
- **Dependencies/risks/study notes:** Ensures parser treats scalar SSID correctly (not accidental intlist coercion).

## FILE: `Test_Intlike_SSID_2`
- **Purpose/role:** SSID escaping fixture for semicolon-delimited parser.
- **Key config:** `ssid=11\\;12\\;13\\;`.
- **Dependencies/risks/study notes:** Validates escaping rules in keyfile tokenizer; delimiter handling bugs can corrupt SSID bytes.

## FILE: `Test_Intlist_SSID`
- **Purpose/role:** Explicit SSID byte-array fixture.
- **Key config:** `ssid=98;108;97;104;49;50;51;52;` (byte list form).
- **Dependencies/risks/study notes:** Tests legacy/intlist decoding path and conversion to byte SSID.

## FILE: `Test_MAC_IB_Old_Format`
- **Purpose/role:** Legacy InfiniBand MAC format compatibility fixture.
- **Key config:** `mac-address` as semicolon-separated decimal octets.
- **Dependencies/risks/study notes:** Checks backward-compatible parser for old serialized MAC format.

## FILE: `Test_MAC_Old_Format`
- **Purpose/role:** Ethernet MAC normalization/legacy-format fixture.
- **Key config:** Mixed-case colon MAC + `cloned-mac-address` as decimal list.
- **Dependencies/risks/study notes:** Exercises canonicalization and old-list parsing; case normalization should be stable.

## FILE: `Test_Missing_ID_UUID`
- **Purpose/role:** Minimal profile lacking `id`/`uuid` to test auto-generation.
- **Key config:** Only `connection.type=ethernet` and MAC.
- **Dependencies/risks/study notes:** Depends on NetworkManager auto-fill behavior; study deterministic UUID/id generation in tests.

## FILE: `Test_Missing_Vlan_Flags`
- **Purpose/role:** VLAN fixture with omitted `flags`.
- **Key config:** `[vlan] id=444 parent=em1`, no flags key.
- **Dependencies/risks/study notes:** Explicitly checks parser sets flags to `0` when key absent (not property default); compatibility-sensitive behavior.

## FILE: `Test_Missing_Vlan_Setting`
- **Purpose/role:** Fixture for omitted VLAN section when all values are defaults.
- **Key config:** `type=vlan` but no `[vlan]` group present.
- **Dependencies/risks/study notes:** Tests implicit-default materialization vs missing setting handling.

## FILE: `Test_New_Wired_Group_Name`
- **Purpose/role:** Compatibility fixture for newer group/type aliases.
- **Key config:** `type=ethernet` with `[ethernet]` group (instead of `802-3-ethernet`).
- **Dependencies/risks/study notes:** Ensures alias mapping works during parse; useful for migration coverage.

## FILE: `Test_New_Wireless_Group_Names`
- **Purpose/role:** Compatibility fixture for modern Wi-Fi group names.
- **Key config:** `type=wifi`, `[wifi]`, `[wifi-security]` with WPA-PSK.
- **Dependencies/risks/study notes:** Tests alias mapping (`wifi` vs `802-11-wireless`) and security subgroup parsing.

## FILE: `Test_String_SSID`
- **Purpose/role:** Plain textual SSID fixture.
- **Key config:** `ssid=blah blah ssid 1234`.
- **Dependencies/risks/study notes:** Baseline for string-path SSID parsing; compare with intlist/intlike fixtures for branch coverage.

## FILE: `Test_TC_Config`
- **Purpose/role:** Traffic-control (`tc`) parsing fixture.
- **Key config:** `qdisc.*` and `tfilter.*` keyed entries with handles (`1234`, `ffff`).
- **Dependencies/risks/study notes:** Depends on tc-setting serialization grammar; key names include delimiters (`:`/`=`) that stress parser tokenization.

## FILE: `Test_Wired_Connection`
- **Purpose/role:** Comprehensive wired read fixture with many valid/invalid route/address variants.
- **Key config:** Large IPv4/IPv6 blocks: mixed legacy/new address keys, malformed tokens, duplicate indices, route options.
- **Dependencies/risks/study notes:** Core robustness corpus for keyfile reader error tolerance and precedence/override behavior; high regression value.

## FILE: `Test_Wired_Connection_IP6`
- **Purpose/role:** IPv6-focused wired profile with IPv4 disabled.
- **Key config:** `[ipv4] method=disabled`; IPv6 manual address includes gateway in same entry.
- **Dependencies/risks/study notes:** Tests dual-stack disabling semantics and IPv6 address+gateway parsing path.

## FILE: `Test_Wired_Connection_MAC_Case`
- **Purpose/role:** MAC case-normalization fixture with otherwise standard wired config.
- **Key config:** Mixed-case MAC plus typical IPv4/IPv6 DNS/address/routes.
- **Dependencies/risks/study notes:** Ensures canonical MAC representation independent of case; compare outputs against normalized expected form.

## FILE: `Test_Wired_TLS_Blob`
- **Purpose/role:** 802.1X TLS fixture using blob-encoded certificate/key path data.
- **Key config:** Huge decimal byte arrays in `ca-cert`, `client-cert`, `private-key`; password provided.
- **Dependencies/risks/study notes:** Stresses binary/blob decoding and secret handling; interoperability with old storage format is critical.

## FILE: `Test_Wired_TLS_New`
- **Purpose/role:** 802.1X TLS fixture in newer path-based representation.
- **Key config:** `ca-cert=test-ca-cert.pem`, `client-cert/private-key=test-key-and-cert.pem`.
- **Dependencies/risks/study notes:** Depends on fixture files resolution; baseline for modern cert-path serialization.

## FILE: `Test_Wired_TLS_Old`
- **Purpose/role:** 802.1X TLS fixture using old file-URI-as-byte-array encoding.
- **Key config:** `ca-cert/client-cert/private-key` are decimal arrays encoding `file:///...` URIs.
- **Dependencies/risks/study notes:** Validates backward compatibility from legacy URI blobs to runtime cert references.

## FILE: `Test_Wired_TLS_Path_Missing`
- **Purpose/role:** TLS fixture with potentially unresolved absolute CA path.
- **Key config:** `ca-cert=/some/random/cert/path.pem` while client/private key use local fixture file.
- **Dependencies/risks/study notes:** Tests path validation/error reporting behavior when cert references are missing.

## FILE: `Test_Wireless_Connection`
- **Purpose/role:** Standard wireless read fixture.
- **Key config:** SSID byte list, infrastructure mode, BSSID lock, autoconnect false.
- **Dependencies/risks/study notes:** Exercises Wi-Fi setting parse with legacy SSID encoding and common defaults.

## FILE: `Test_Write_Bluetooth_DUN`
- **Purpose/role:** Expected writer output for Bluetooth DUN + GSM profile.
- **Key config:** `type=bluetooth`, `[bluetooth] type=dun`, GSM APN credentials, IPv4/IPv6 auto, empty `[proxy]`.
- **Dependencies/risks/study notes:** Integration checkpoint for canonical write format and section ordering.

## FILE: `Test_Write_Bridge_Component`
- **Purpose/role:** Expected writer output for bridge slave using new ethernet aliases.
- **Key config:** `type=ethernet`, `controller=br0`, `port-type=bridge`, `[bridge-port]` cost/priority.
- **Dependencies/risks/study notes:** Tests writer’s alias preference and bridge-port serialization.

## FILE: `Test_Write_Bridge_Main`
- **Purpose/role:** Expected writer output for bridge master profile.
- **Key config:** `type=bridge`, `interface-name=br0`, empty `[bridge]`/`[ethernet]` groups, manual IPv4.
- **Dependencies/risks/study notes:** Confirms writer keeps canonical empty groups and emits core IP settings.

## FILE: `Test_Write_Enum`
- **Purpose/role:** Writer fixture for enum property persistence.
- **Key config:** IPv6 `ip6-privacy=2`, `addr-gen-mode=default`.
- **Dependencies/risks/study notes:** Validates enum writeback stability and modern group/type naming.

## FILE: `Test_Write_Flags`
- **Purpose/role:** Writer fixture for secret flag bitmask.
- **Key config:** GSM `password-flags=6`, APN/user, auto IP methods.
- **Dependencies/risks/study notes:** Checks round-trip fidelity of flag bits through write path.

## FILE: `Test_Write_GSM`
- **Purpose/role:** Rich GSM writer fixture.
- **Key config:** Device/SIM identifiers, `device-uid`, `home-only`, network-id, credentials.
- **Dependencies/risks/study notes:** Integration surface for modem metadata serialization and naming conventions.

## FILE: `Test_Write_Infiniband`
- **Purpose/role:** Writer fixture for InfiniBand profile.
- **Key config:** Uppercase-hex 20-byte MAC, `mtu=900`, `transport-mode=datagram`.
- **Dependencies/risks/study notes:** Ensures canonical MAC formatting and InfiniBand group emission.

## FILE: `Test_Write_TC`
- **Purpose/role:** Writer fixture for traffic-control rules.
- **Key config:** `[tc]` with root fq_codel, ingress qdisc, matchall filters.
- **Dependencies/risks/study notes:** Confirms stable key naming for tc objects and string payload preservation.

## FILE: `Test_Write_Wired`
- **Purpose/role:** Comprehensive wired writer fixture (manual IPv4/IPv6 with routes/options).
- **Key config:** Multiple addresses/routes, IPv4 `route4_options` (`cwnd`, `mtu`, `src`, `weight`), IPv6 DNS/search.
- **Dependencies/risks/study notes:** High-value round-trip target for route grammar and option serialization consistency.

## FILE: `Test_Write_Wired_IP6`
- **Purpose/role:** Writer fixture for IPv6-only manual configuration.
- **Key config:** IPv4 disabled; IPv6 address/dns/search/gateway set.
- **Dependencies/risks/study notes:** Verifies proper suppression of IPv4 data and canonical IPv6-only output.

## FILE: `Test_Write_Wireless`
- **Purpose/role:** Wireless writer fixture using modern Wi-Fi aliases.
- **Key config:** `type=wifi`, BSSID lock, `ssid=1337`, mtu set, auto IP.
- **Dependencies/risks/study notes:** Useful to compare SSID numeric-string behavior in write path vs read fixtures.

## FILE: `Test_dcb_connection`
- **Purpose/role:** DCB (Data Center Bridging) feature fixture for Ethernet.
- **Key config:** `[dcb]` app flags and 8-element traffic/priority arrays; empty permissions/blacklist/search keys.
- **Dependencies/risks/study notes:** Depends on DCB-capable setting schema; array length/order integrity is key risk.

## FILE: `Test_minimal_1`
- **Purpose/role:** Minimal valid-ish connection fixture.
- **Key config:** Only `[connection] type=802-3-ethernet`.
- **Dependencies/risks/study notes:** Tests minimum required fields and auto-generation of missing metadata.

## FILE: `Test_minimal_2`
- **Purpose/role:** Bare section-presence edge case.
- **Key config:** Only `[802-3-ethernet]` group, no `[connection]`.
- **Dependencies/risks/study notes:** Negative-path parser behavior (missing mandatory connection setting).

## FILE: `Test_minimal_port_1`
- **Purpose/role:** Minimal bridge-port linkage with declared type.
- **Key config:** `type=802-3-ethernet`, `controller=br0`, `port-type=bridge`.
- **Dependencies/risks/study notes:** Tests minimum keys needed to infer/construct a port connection.

## FILE: `Test_minimal_port_2`
- **Purpose/role:** Port-edge fixture missing explicit `type` and `port-type`.
- **Key config:** `controller=br0`, empty `[802-3-ethernet]` and `[bridge-port]`.
- **Dependencies/risks/study notes:** Probes parser inference/fallback when topology hints are incomplete.

## FILE: `Test_minimal_port_3`
- **Purpose/role:** Port fixture with controller + port-type but no connection type.
- **Key config:** `controller=br0`, `port-type=bridge`, empty ethernet group.
- **Dependencies/risks/study notes:** Tests whether port-type is sufficient to recover intended profile class.

## FILE: `Test_minimal_port_4`
- **Purpose/role:** Port fixture with type + controller but no `port-type`.
- **Key config:** `type=802-3-ethernet`, `controller=br0`, empty `[bridge-port]`.
- **Dependencies/risks/study notes:** Checks bridge-port setting detection when key group exists but selector key is absent.

## FILE: `test-ca-cert.pem`
- **Purpose/role:** PEM CA certificate fixture used by TLS keyfile tests.
- **Key config:** Self-contained X.509 cert block with historical validity window.
- **Dependencies/risks/study notes:** Used by path-based 802.1X fixtures; cryptographic strength/expiry are irrelevant for parser tests but unsuitable for real deployment.

## FILE: `test-key-and-cert.pem`
- **Purpose/role:** Combined encrypted RSA private key + certificate fixture for TLS tests.
- **Key config:** `BEGIN RSA PRIVATE KEY` (encrypted) followed by certificate text and PEM cert block.
- **Dependencies/risks/study notes:** Supports 802.1X client cert/key path fixtures; contains obsolete algorithms/expired cert metadata by design for test parsing, not security validation.

