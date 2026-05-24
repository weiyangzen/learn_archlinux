## `sources/base-system/networkmanager/po/sr.po` (CHUNK `f601a707d64d-00003-of-00004`)

### Purpose
This chunk is Serbian (`sr`) localization data for NetworkManager, mainly:
- Property documentation text sourced from `src/libnmc-setting/settings-docs.h.in` (network profile schema/help).
- CLI/TUI runtime strings from `nm-online`, `nmcli`, and `nmtui` modules (usage, prompts, errors, status messages).

### Important symbols / configuration surfaced in this chunk
- **Network setting properties**: VLAN, VPN, VXLAN, WireGuard, Wi-Fi/Wi-Fi security, Ethernet, s390, GENEVE, WPAN/802.15.4, OVS, hostname policy, offload/tx queue tunables.
- **Behavioral defaults and enums** embedded in docstrings:
  - MAC policy values: `preserve`, `permanent`, `random`, `stable`, `stable-ssid`.
  - WireGuard route automation flags (`ip4-auto-default-route`, `ip6-auto-default-route`, `peer-routes`, `fwmark` behavior).
  - Wi-Fi security modes (`wpa-psk`, `sae`, `wpa-eap`, `pmf`, `fils`, WEP/LEAP details).
  - VLAN flags and backward-compatibility note around D-Bus default values.
- **D-Bus/property naming compatibility notes** (e.g., `assigned-mac-address` vs deprecated `cloned-mac-address`).
- **Command UX surface**:
  - `nmcli connection ...`, `nmcli device ...`, `nmcli general ...`, `nmcli radio ...`, interactive editor commands (`goto`, `set`, `describe`, `save`, etc.).
  - `nm-online` operational/error messages.

### Dependencies
- GNU gettext PO workflow (`msgid`/`msgstr`, plural forms, format placeholders).
- Direct coupling to source strings in:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nmcli/*.c`
  - `src/nm-online/*.c`
  - `src/nmtui/*.c`
- Runtime depends on locale selection and exact msgid matching.

### Integration role
This file is the Serbian language layer for both:
- **Operator-facing docs/help** (property descriptions, command help).
- **Operational feedback** (errors, warnings, activation/deactivation states).
It is critical for localized usability of NetworkManager CLI/TUI flows and settings interpretation.

### Risks
- **Placeholder integrity risk**: `%s`, `%d`, `%u`, `%lld`, escaped quotes, and newline structure must remain exact.
- **Semantic drift risk**: very technical strings (routing, crypto, tunnel flags, D-Bus compatibility notes) are easy to mistranslate.
- **Command-syntax risk**: translator notes explicitly say not to translate command keywords in some blocks; violations can break user guidance.
- **Consistency risk**: long usage blocks across `nmcli` subcommands can diverge or become partially outdated vs upstream source.

### Study notes
- This chunk heavily covers **advanced networking semantics** (WireGuard/VXLAN/GENEVE/Wi-Fi security), not just UI labels.
- For QA, prioritize:
  1. format-specifier checks,
  2. command/help block fidelity,
  3. high-impact security/routing descriptions,
  4. plural-form correctness in Serbian.
