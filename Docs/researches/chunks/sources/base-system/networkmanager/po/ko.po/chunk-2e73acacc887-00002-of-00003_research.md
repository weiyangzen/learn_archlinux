## `sources/base-system/networkmanager/po/ko.po` (chunk `2e73acacc887-00002-of-00003`)

**Purpose**
- Korean (`ko`) gettext catalog for NetworkManager user-facing text.
- This chunk is mostly long-form property documentation strings (from `settings-docs.h.in`) plus CLI/TUI/runtime messages (from `nmcli`, `nm-online`, `nmtui`).

**Important symbols/configuration surfaced in this chunk**
- Standard gettext entries: `msgid` (source English), `msgstr` (Korean translation), source refs like `#: src/libnmc-setting/settings-docs.h.in:...`.
- Numerous `NMSetting*` properties and enums are documented in localized form, including:
- IP/DHCP/DNS (`ipv4.*`, `ipv6.*`, IAID/DUID, `dns-priority`, `ignore-auto-dns`, route-table/policy routing).
- L2/L3 device settings (bridge/STP/VLAN, bonding/team, SR-IOV, TC, tunnels, VXLAN, VRF, MACsec, WireGuard).
- Wi-Fi and Wi-Fi security (BSSID lock, hidden SSID, PMF/FILS, key-mgmt modes, WEP/WPA/SAE/OWE).
- Secret-bearing fields and secret flags (`*-password`, `*-key`, `Flags indicating how to handle ...`).
- Markers indicating translation quality/state: several `#, fuzzy` entries and multiple empty `msgstr ""` (untranslated).

**Dependencies**
- Gettext localization pipeline (`po` catalog consumption at build/runtime).
- Source string providers across modules:
- `src/libnmc-setting/settings-docs.h.in` for property descriptions.
- `src/nmcli/*.c`, `src/nm-online/*.c`, `src/libnmt-newt/*.c`, `src/nmtui/*.c` for command help, prompts, and errors.
- Indirectly tied to external stack terminology (kernel networking, `wpa_supplicant`, `dhclient`, WireGuard, OVS/teamd).

**Integration role**
- Drives localized UX for:
- `nmcli` interactive/editor/help output and error text.
- `nm-online` status/errors.
- Setting/property descriptions shown to users/admins configuring connections.
- Acts as a contract layer between evolving code semantics and end-user comprehension in Korean.

**Risks**
- `fuzzy` and empty translations indicate potential drift from current upstream semantics (especially around newer options/defaults).
- Security/behavior-sensitive strings (DHCP IDs, DNS priority/split DNS, MAC randomization, WireGuard routing automation) can mislead if translation lags subtle logic changes.
- Very long technical strings increase risk of truncation, grammar ambiguity, or mistranslation of defaults/deprecation notes.
- Mixed-era content (deprecated fields alongside new fields) can confuse operators if not kept synchronized.

**Study notes**
- This chunk transitions from setting-doc descriptions to operational CLI/TUI strings; both should be reviewed separately for QA.
- Prioritize audit of `fuzzy` and blank `msgstr` entries first; they are highest signal for correctness gaps.
- For full-file assessment, cross-check chunk 1/3 and 3/3 for PO header metadata (`Plural-Forms`, translator comments, project/version context) and consistency of terminology across all networking domains.
