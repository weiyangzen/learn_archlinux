## `sources/base-system/networkmanager/po/el.po` (chunk `b6e7a089d11c-00002-of-00002`)

**Purpose**
- Greek (`el`) gettext catalog for NetworkManager user-facing text.
- This chunk is mostly `nm-settings` property documentation strings plus `nmcli`/`nmtui` CLI and TUI messages, help text, prompts, and errors.

**Important symbols/configuration**
- `msgid` / `msgstr`: source string vs Greek translation.
- `#, fuzzy`: translation is uncertain/outdated and needs review.
- Many entries have empty `msgstr ""`: untranslated, so runtime will fall back to source language.
- References (`#: src/...`) map each string to source files like `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`.
- Includes plural machinery (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) and contextual strings (`msgctxt`).

**What this chunk reveals about NetworkManager features**
- Very broad setting surface documented via translatable descriptions: DNS priority/split DNS behavior, IPv4/IPv6 methods, policy routing, tunnels, MACsec, MACVLAN, OVS, SR-IOV, TC, team/bond/bridge, VLAN, VPN, WireGuard, Wi-Fi security modes (WEP/WPA/WPA3/OWE/PMF/FILS), WPAN, LLDP, checkpointing.
- Extensive `nmcli` command UX coverage: `connection`, `device`, `general`, `radio`, `agent`, interactive editor commands, and validation/error paths.

**Dependencies**
- Depends on GNU gettext localization pipeline (`.po` -> compiled `.mo`).
- Coupled to upstream source string stability in `nmcli`, `nmtui`, and `libnmc-setting` docs.
- Runtime dependency is locale selection (`LANG/LC_MESSAGES`) and message lookup domain used by NetworkManager binaries.

**Integration role**
- Localization layer only: does not change networking behavior, but strongly affects operator UX, supportability, and comprehension in Greek environments.
- Ships with package to provide localized CLI/TUI/help output and setting descriptions.

**Risks**
- `fuzzy` and empty translations can produce mixed-language output and ambiguous guidance.
- Long, technical docs (DNS routing, policy routing, security modes) are prone to semantic drift when upstream wording changes.
- Help/error wording consistency matters for user troubleshooting; mistranslation can cause wrong operational actions.
- Some command outputs are intended for humans, but scripts that accidentally parse localized output may break.

**Study notes**
- Treat this file as a “feature map” of NetworkManager capabilities visible to users.
- For behavior truth, verify against referenced C sources and man pages; PO text is descriptive, not authoritative logic.
- Prioritize review of `fuzzy`/empty entries for high-impact flows: connection activation, Wi-Fi security, routing/DNS, and failure diagnostics.
