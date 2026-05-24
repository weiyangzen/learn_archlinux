### CHUNK: `sources/base-system/networkmanager/po/en_CA.po` (partial, bytes 262144–410398)

**Purpose**
- This chunk is a GNU gettext PO catalog segment for `en_CA`, carrying user-facing strings for NetworkManager components.
- It includes long property-description text (from `settings-docs.h.in`) plus CLI/TUI/runtime messages for `nm-online`, `nmcli`, and `nmtui`.

**Important symbols/configuration surfaced here**
- Network setting keys and semantics: `cloned-mac-address` / `assigned-mac-address`, `duplex`, `speed`, `mtu`, `wake-on-lan`, WireGuard fields (`fwmark`, `ip4-auto-default-route`, `peer-routes`, `private-key`), Wi-Fi security knobs (`key-mgmt`, `pmf`, `fils`, WEP/WPA/SAE/OWE).
- Enum/flag constants exposed in docs text: `NM_SETTING_*`, `NM_TERNARY_*`, WOL/WLAN bitmasks, randomization modes, and protocol/mode values.
- Command UX/help contracts for `nmcli` objects and subcommands (`connection`, `device`, `general`, `radio`, `networking`, `agent`) including argument grammar and many error paths.
- Interactive editor command vocabulary (`goto`, `set`, `add`, `remove`, `describe`, `verify`, `save`, `activate`).

**Dependencies and touchpoints**
- Bound to source modules via PO references: `src/libnmc-setting/*`, `src/nm-online/*`, `src/nmcli/*`, `src/nmtui/*`.
- Runtime dependencies implied by strings: D-Bus/NMClient, PolicyKit agent flow, VPN plugins, `openconnect`, Wi-Fi stack capabilities, WireGuard support.
- Translation pipeline dependency: gettext tooling and msgid stability.

**Integration role**
- Provides localized (or fallback-English) text used in CLI output, interactive prompts, errors, and setting documentation.
- Acts as the user-visible surface of many internal NM APIs/settings; documentation strings here help map CLI properties to backend behavior.
- Contains script-sensitive output text; one in-source comment explicitly warns about changing a success message because scripts parse it.

**Risks observed in this chunk**
- Many `msgstr ""` entries and `#, fuzzy` markers indicate incomplete/uncertain localization quality for `en_CA`.
- Wording drift risk: if msgids change upstream, automation/scripts or support docs relying on exact text can break.
- Security/operability guidance is embedded in prose (WEP insecurity, hidden SSID caveats, routing automations); stale translation can mislead users.
- Obsolete `#~` entries are present, signaling historical churn and potential maintenance debt.

**Study notes**
- Treat this file as interface text and behavior documentation, not executable logic.
- For behavior tracing, follow PO references back to cited C files and `settings-docs.h.in`.
- Prioritize reviewing strings tied to:
  1. machine-parsed output,
  2. authentication/security prompts,
  3. command usage grammar and validation errors.
