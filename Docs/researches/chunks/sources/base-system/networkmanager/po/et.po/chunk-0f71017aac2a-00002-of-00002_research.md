## `sources/base-system/networkmanager/po/et.po` (chunk `0f71017aac2a-00002-of-00002`)

**Purpose**
- Estonian (`et`) gettext catalog entries for NetworkManager CLI/TUI and settings documentation text.
- This chunk is mostly long-form property descriptions from `settings-docs.h.in` plus user-facing runtime/help/error strings from `nm-online`, `nmcli`, and `nmtui`.

**Important symbols/configuration surfaced in this chunk**
- PO mechanics: `msgid` (source English), `msgstr` (Estonian translation), `#, fuzzy` flags, and obsolete entries (`#~`).
- Referenced settings domains in docs text:
  - Wired: speed/duplex, Wake-on-LAN flags/password, s390 device options.
  - WireGuard: `fwmark`, `ip4-auto-default-route`, `ip6-auto-default-route`, peer routes, private key handling.
  - Wi-Fi/Wi-Fi security: band/channel/BSSID/hidden SSID, MAC randomization/cloning, PMF/FILS, WEP/WPA/SAE/OWE, WPS.
  - WPAN/802.15.4, bond queue-id, hostname priority/selection behavior, OVS `external-ids`, veth peer.
- Extensive command help text for:
  - `nmcli connection ...`
  - `nmcli device ...` (wifi/lldp/checkpoint/etc.)
  - `nmcli general/networking/radio/monitor`
  - nmtui labels and dialogs.

**Dependencies**
- GNU gettext toolchain and PO parsing rules.
- Upstream string producers in NetworkManager source (`src/nmcli/*.c`, `src/nmtui/*.c`, `src/libnmc-setting/settings-docs.h.in`, etc.).
- Runtime locale selection in NM/nmcli/nmtui for loading this catalog.

**Integration role**
- Provides localized UX for command usage, prompts, errors, and setting descriptions.
- Critical for interactive flows (`nmcli connection edit`, `nmtui` dialogs) where clarity of translated prompts affects operability.

**Risks observed**
- Many entries in this chunk have empty `msgstr ""` (untranslated), causing fallback to English.
- Multiple `fuzzy` entries indicate potentially stale/inexact translations after source string changes.
- Very long technical strings increase drift risk (option names, enums, default semantics) if not synchronized with upstream.
- Obsolete `#~` strings remain in file; harmless at runtime but can add maintenance noise.

**Study notes**
- Prioritize translating high-impact operator text first: error messages, destructive confirmations, interactive prompts.
- Revalidate all `fuzzy` entries against current `msgid` semantics, especially networking/security options.
- Keep command keywords/options untranslated where required by translator comments (important for copy-paste usability).
- For QA, run locale-specific smoke tests on:
  - `nmcli connection/device/general --help`
  - `nmcli connection edit` interactive menus
  - `nmtui` connection create/edit/activate paths.
