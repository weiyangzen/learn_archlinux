### `sources/base-system/networkmanager/po/ne.po` (chunk `337f2f2bb26b-00002-of-00002`)

**Purpose**
- This chunk is a GNU gettext catalog segment for NetworkManager’s Nepali locale (`ne`), mapping `msgid` UI/help/error text to `msgstr`.
- It primarily covers:
  - Network setting/property documentation text (from `settings-docs.h.in`)
  - `nm-online`, `nmcli`, and `nmtui` CLI/TUI prompts, usage, status, and errors.

**Important symbols/configuration surfaced in this chunk**
- Many NetworkManager property docs and enums are exposed as localizable text, including:
  - Ethernet/Wi‑Fi MAC handling (`cloned-mac-address`, `assigned-mac-address`, random/stable modes, masks)
  - Link negotiation (`speed`, `duplex`, `auto-negotiate`)
  - Wake-on-LAN / Wake-on-WLAN flags (`NM_SETTING_WIRED_WAKE_ON_LAN_*`, `NM_SETTING_WIRELESS_WAKE_ON_WLAN_*`)
  - WireGuard settings (`fwmark`, `ip4-auto-default-route`, `peer-routes`, keys, MTU, listen-port)
  - Wi‑Fi security modes (`wpa-psk`, `sae`, `wpa-eap`, PMF/FILS/WEP/LEAP)
- `nmcli` command grammars are embedded as translatable usage blocks for:
  - `connection`, `device`, `general`, `networking`, `radio`, `agent`, `monitor`
  - Interactive editor commands (`goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`, etc.)

**Dependencies**
- gettext/i18n toolchain (`msgid`/`msgstr`, fuzzy markers, plural forms entries).
- Tight coupling to source strings referenced by comments, e.g.:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nmcli/*.c`, `src/nmtui/*.c`, `src/nm-online/nm-online.c`
- Runtime integration depends on NetworkManager loading compiled locale catalogs (`.mo`) for `ne`.

**Integration role**
- Provides localized UX across CLI (`nmcli`, `nm-online`) and TUI (`nmtui`).
- Also localizes long-form property documentation shown in tools/help flows, so mistranslations can affect user configuration decisions.

**Risks**
- Large number of empty `msgstr ""` entries in this chunk imply fallback to English for many strings (incomplete localization).
- Several `#, fuzzy` entries indicate potentially stale/unchecked translations after source-string changes.
- Some translated strings appear semantically mismatched (example pattern in chunk: unrelated Nepali phrase reused across many VPN/error messages), risking confusing or wrong operator feedback.
- Because many strings are command help/error text, translation drift can break usability for non-English users.

**Study notes**
- For quality review, prioritize:
  1. `#, fuzzy` entries
  2. Repeated generic translations used for distinct errors
  3. Critical operation strings (activation/deactivation errors, argument validation, security prompts)
- Cross-check against `msgid` in referenced C files before editing, because help syntax and scripted outputs may be compatibility-sensitive.
