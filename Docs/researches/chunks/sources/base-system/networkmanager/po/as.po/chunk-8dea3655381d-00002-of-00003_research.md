## `sources/base-system/networkmanager/po/as.po` (chunk 2/3)

**Purpose**
- Assamese (`as`) gettext catalog for NetworkManager components.
- Maps English `msgid` strings to Assamese `msgstr` for CLI/TUI output and help.
- This chunk is heavy on:
  - `NMSetting` property descriptions (from `src/libnmc-setting/settings-docs.h.in`).
  - `nmcli`, `nm-online`, and `nmtui` command/help/error/status text.

**Important symbols/configuration surfaced in this chunk**
- Extensive IP/DHCP/DNS configuration semantics embedded in translatable docs:
  - `ipv4/ipv6` methods, `may-fail`, `required-timeout`, `route-metric`, `route-table`, `routing-rules`.
  - DHCP identity knobs: `dhcp-client-id`, `dhcp-iaid`, `dhcp-duid`, hostname/FQDN flags.
  - DNS behavior: `dns-priority`, split DNS/search domains, `ignore-auto-dns`, `ignore-auto-routes`.
- Device/feature families present in doc strings:
  - Tunnels, MACsec, MACVLAN, OVS, PPP/PPPoE, SR-IOV, TC, team/bond/bridge, VLAN, VPN, VRF, VXLAN, WireGuard, Wi-Fi/Wi-Fi security, WPAN.
- Runtime/user-facing command surfaces:
  - `nmcli connection/device/general/radio/networking/agent` usage and error flows.
  - `nmtui` labels/forms/buttons and activation/editing messages.
- Localization state indicators:
  - Many `msgstr ""` (untranslated in this range).
  - Many `#, fuzzy` entries (needs review; may be outdated/inexact).

**Dependencies**
- Gettext/i18n pipeline (`.po` source consumed into compiled catalogs, typically `.mo`).
- String extraction ties directly to referenced C sources (`src/nmcli/*`, `src/nmtui/*`, `src/libnmc-setting/*`, `src/nm-online/*`).
- Behavior descriptions depend on upstream NetworkManager option semantics (the PO file itself does not implement behavior).

**Integration role**
- Drives localized UX for Assamese users across:
  - `nmcli` help text, prompts, warnings/errors.
  - `nmtui` menu/forms/actions.
  - Property descriptions shown via tools that expose `NMSetting` docs.
- Acts as documentation transport layer: technical option meaning is mirrored into localized text.

**Risks**
- `fuzzy` and empty translations can cause mixed-language UX and potential operator confusion.
- High-density technical strings (routing/DHCP/Wi-Fi security) are error-prone to mistranslate, impacting safe configuration.
- CLI help text drift risk: if upstream command syntax changes, stale translations may mislead.
- Minor quality issues visible in source text (e.g., typo-like `exernal-ids` in `msgid`) can propagate to localized output.

**Study notes**
- For verification priority, focus first on:
  - Security-critical strings (WPA/WPA3, PMF/FILS, VPN/WireGuard key handling).
  - Routing/DNS policy text (`dns-priority`, `route-table`, split DNS).
  - Command usage blocks for `nmcli connection` and `nmcli device` (large user-facing surface).
- Track and resolve `fuzzy` entries before pure untranslated ones; fuzzy entries are more likely semantically wrong than plainly missing.
