### File: `sources/base-system/networkmanager/po/eu.po` (chunk `262144-406080`)

**Purpose**
- Basque (`eu`) gettext catalog for NetworkManager user-facing text.
- This chunk is mostly `msgid`/`msgstr` pairs for:
  - Property documentation (`settings-docs.h.in` refs).
  - CLI/TUI help, prompts, statuses, warnings, and errors from `nmcli`, `nm-online`, and `nmtui`.

**Important symbols / configuration surfaced in this chunk**
- High-volume setting docs for advanced networking features:
  - VPN timeout/user handling.
  - VRF routing table.
  - VXLAN knobs (`destination-port`, `id`, `local/remote`, FDB behavior, ARP proxy, TTL/TOS, source-port min/max).
  - Ethernet MAC cloning/randomization semantics (`preserve`, `permanent`, `random`, `stable`, masks).
  - WireGuard behavior (`fwmark`, auto default route logic, peer routes, private key flags, MTU).
  - Wi-Fi and Wi-Fi security settings (band/channel/BSSID, hidden SSID, PMF, FILS, WPA/WEP/LEAP, WPS).
  - WPAN (802.15.4), OVS external IDs, veth peer name.
- CLI command grammars embedded as translatable text:
  - `nmcli connection ...`, `nmcli device ...`, `nmcli general ...`, `nmcli radio ...`, `nmcli networking ...`.
- Contains fuzzy entries (`#, fuzzy`) and obsolete entries (`#~`), indicating partially stale translation state.

**Dependencies**
- Depends on gettext/i18n flow: strings extracted from C sources and templates (`src/nmcli/*.c`, `src/nmtui/*.c`, `settings-docs.h.in`), then compiled via `msgfmt`.
- Runtime consumers: NetworkManager CLI/TUI binaries using locale selection and gettext lookup.

**Integration role**
- This file is the localization layer between core NetworkManager code and Basque-speaking users.
- It directly affects:
  - Help discoverability (command usage text).
  - Operational clarity during failures (activation/import/export errors, argument validation).
  - Security comprehension (WEP insecurity warnings, key handling prompts).

**Risks / quality concerns visible in chunk**
- Many `msgstr ""` entries: untranslated strings likely fall back to English, reducing UX consistency.
- `fuzzy` translations may be semantically outdated after upstream msgid changes.
- Large, technical messages are easy to mistranslate (routing/WireGuard/MAC randomization behavior), risking user misconfiguration.
- Legacy/deprecated topics (WiMAX, old key names) remain present; translators may preserve obsolete wording inconsistently.

**Study notes**
- Prioritize review of security- and routing-critical strings first (WireGuard, MAC randomization, Wi-Fi security).
- Validate fuzzy and empty entries with `msgfmt --check` and translation QA tooling.
- Pay special attention to long procedural help blocks in `nmcli` where argument wording must remain exact for user correctness.

