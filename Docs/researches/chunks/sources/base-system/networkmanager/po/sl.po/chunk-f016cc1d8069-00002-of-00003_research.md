## `sources/base-system/networkmanager/po/sl.po` (chunk `f016cc1d8069-00002-of-00003`)

### Purpose
This chunk is a Slovenian (`sl`) gettext catalog segment for NetworkManager, translating:
- `libnmc-setting` property documentation strings (large block of connection/profile setting help text).
- User-facing CLI/TUI/runtime messages from `nmtui`, `nm-online`, and `nmcli` (usage, status, errors).

### Important symbols and configuration content
- Core PO structure: `msgid` (source English) and `msgstr` (Slovenian translation), with source refs like `src/libnmc-setting/settings-docs.h.in:<line>`.
- High-density configuration vocabulary for NetworkManager settings, including:
- 802.1X/EAP, TLS, PEAP/TTLS phase1/phase2 auth fields and secret flags.
- IPv4/IPv6 DHCP, DNS, routing, policy routing, CLAT/464XLAT, SLAAC/privacy, route metrics/tables.
- Tunnel and virtual link types: GRE/IPIP/VXLAN/GENEVE/WireGuard/VLAN/MACsec/IPVLAN/macvlan/OVS/SR-IOV/team/bond/bridge.
- Wi-Fi security/mode settings (WPA/WPA3/PMF/FILS/WEP/WPS, band/channel/AP isolation, MAC randomization).
- PPP/PPPoE/WWAN modem settings and VPN plugin parameters.
- Format-sensitive items preserved in text: enum values (`"default" (-1)`), flags (`0x...`), property keys (`ipv4.dns-options`), paths, and placeholders (`%s`).

### Dependencies
- Depends on gettext/i18n loading of `po/sl.po` at runtime/build install.
- Semantically coupled to upstream source strings in:
- `src/libnmc-setting/settings-docs.h.in`
- `src/nmcli/*`
- `src/nm-online/*`
- `src/libnmt-newt/*`
- Functional meaning also depends on external tools/docs referenced in strings (for example `wpa_supplicant`, `teamd`, `Open vSwitch`, DHCP plugins, kernel sysctl behavior).

### Integration role
- Provides localized help/error text across multiple NetworkManager frontends.
- Acts as the Slovenian presentation layer for complex networking semantics; does not change behavior, but strongly influences operator understanding and correct configuration.

### Risks
- High semantic risk: mistranslating security/networking terms can cause unsafe configs (for example certificate validation, DHCP/DNS routing behavior, WireGuard default-route automation).
- Token integrity risk: property names, enum literals, hex flags, and printf placeholders must remain exact.
- Drift risk: strings include version-specific behavior (“since 1.24/1.34/1.52”, deprecations, future default changes); outdated translations can mislead users.
- Consistency/quality risk: this chunk shows some likely wording/typo inconsistencies, so glossary/style normalization may be needed.

### Study notes
- Treat this file as a localization map for NetworkManager’s settings model; group review by subsystem (802.1X, IP config, DHCP/DNS, tunnels, Wi-Fi, VPN, OVS/SR-IOV).
- For audit work, prioritize:
- Placeholder/token correctness (`%s`, quoted keys, numeric constants).
- Security-sensitive wording (certificate checks, auth flags, PMF/FILS, MAC randomization, DHCP client identifiers).
- Deprecated/default semantics and version-conditioned text.
