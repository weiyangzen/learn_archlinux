## `sources/base-system/networkmanager/po/mr.po` (chunk `chunk-0ec3e74fa11f-00002-of-00002`)

**Purpose**
- Marathi (`mr`) gettext catalog for NetworkManager user-facing text.
- This chunk mainly covers:
  - Long property documentation text (from `src/libnmc-setting/settings-docs.h.in`) for IP, DHCP, DNS, tunnels, VPN, Wi-Fi, WireGuard, VLAN, SR-IOV, team/bond/bridge, etc.
  - `nmcli` command usage/help/error strings (`src/nmcli/*.c`).
  - `nmtui` labels, dialogs, and prompts (`src/nmtui/*.c`).

**Important symbols/configuration surfaced in this chunk**
- Many NetworkManager enum/flag names are embedded in docs and must remain exact, e.g.:
  - `NM_TERNARY_*`, `NM_SETTING_IP6_CONFIG_ADDR_GEN_MODE_*`
  - `NM_VLAN_FLAG_*`, `NM_SETTING_WIRED_WAKE_ON_LAN_*`
  - `NM_SETTING_WIRELESS_SECURITY_PMF_*`, `...FILS_*`, `NM_SETTING_MAC_RANDOMIZATION_*`
- CLI grammar and options are documented in translatable help:
  - `nmcli connection|device|general|radio|agent|monitor` subcommands
  - option semantics like `--active`, `--order`, `--rescan`, `--plugin`, `--temporary`.
- D-Bus/plugin identifiers appear in strings and are operationally meaningful (e.g., VPN plugin service names).

**Dependencies**
- Tightly coupled to upstream source references shown in comments (`#: src/...`).
- Runtime dependency on gettext locale loading by NetworkManager tools (`nmcli`, `nmtui`, `nm-online`).
- Depends on stable formatting tokens (`%s`, `%d`, `%u`, `%lld`, `\n`) and plural forms.

**Integration role**
- Acts as the localization layer for CLI/TUI UX and settings documentation text shown to Marathi users.
- Bridges low-level networking configuration concepts to end-user operations (activation, editing, troubleshooting, monitoring).
- Includes both interactive prompts and scripted-output-relevant messages, so wording consistency affects human and automation workflows.

**Risks**
- High number of `msgstr ""` entries implies untranslated strings in this segment.
- Multiple `#, fuzzy` markers indicate uncertain/stale translations likely needing review.
- Format-string integrity risk: mistranslating/removing placeholders can break output or crash message formatting.
- Operational ambiguity risk in translated help/errors for destructive actions (`delete`, `disconnect`, migration/reload), authentication, and security settings.
- Security guidance text (WEP insecurity, PMF/FILS/WPA modes, hidden SSID caveats) must be precise; poor translation can cause unsafe configs.

**Study notes**
- This chunk is the “operator-facing” half of the `.po`: rich docs + command help + runtime errors.
- Prioritize QA on:
  - Placeholder correctness
  - `fuzzy` entries
  - Untranslated critical-path commands (`nmcli connection/device/general`)
  - Security-related Wi-Fi/VPN strings
- Useful way to audit: compare Marathi output for `nmcli --help`, `nmcli connection help`, `nmcli device wifi help`, and `nmtui` screens against English source intent.
