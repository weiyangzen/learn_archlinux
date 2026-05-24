## CHUNK Notes — `sources/base-system/networkmanager/po/or.po` (chunk-125bf3d889b9-00002-of-00002)

### Purpose
This chunk is part of the **Odia (`or`) gettext catalog** for NetworkManager. It maps English `msgid` strings to Odia `msgstr` for CLI/TUI output and help text.

### Important symbols and configuration surfaced in this chunk
- **NetworkManager IP setting docs** embedded as translatable text (from `src/libnmc-setting/settings-docs.h.in`), including:
  - DHCP identity/hostname fields, IAID/DUID behavior, DNS priority/search semantics.
  - IPv4/IPv6 route/table/policy options, privacy modes, MTU/timeouts.
  - Tunnel, VLAN, VPN, WireGuard, Wi-Fi security, SR-IOV, OVS, team/bond/bridge properties.
- **CLI command grammars** for `nmcli`:
  - `nmcli connection ...`, `device ...`, `general ...`, `radio ...`, `agent ...`.
  - Argument forms, usage blocks, and error/help diagnostics.
- **TUI labels/messages** for `nmtui` pages and widgets:
  - Connection editor labels, button text, mode/security names, status prompts.
- **Format-sensitive tokens** present in strings:
  - Placeholders like `%s`, `%d`, `%u`, `%lld`.
  - Command literals and options (`--help`, `--order`, `ifname`, `bssid`, etc.).
- Many entries are still **untranslated (`msgstr ""`)** or marked **`#, fuzzy`**.

### Dependencies
- Gettext/i18n toolchain (`.po` -> compiled locale catalogs).
- Upstream source references in comments (`#: src/...`) tie each string to `nmcli`, `nm-online`, `nmtui`, and `libnmc-setting` components.

### Integration role
- Provides localized runtime text for NetworkManager command-line and text UI in Odia locales.
- Serves as the localization layer only; no executable logic is implemented here.

### Risks
- `fuzzy` entries and empty `msgstr` can cause mixed-language UX or outdated translation behavior.
- Placeholder mismatches (`%s/%d`) would be high-risk at runtime (format errors or broken output).
- Long technical setting descriptions are easy to mistranslate, which can mislead users on network/security configuration.
- Command/help text drift from upstream can cause inaccurate operational guidance.

### Study notes
- Treat this as a **documentation/UI-surface map** of NetworkManager features.
- Prioritize review of:
  - `settings-docs.h.in`-derived property descriptions (high semantic density).
  - `nmcli` usage and error strings (operator-facing correctness).
  - `fuzzy` and empty translations for completion and consistency.
