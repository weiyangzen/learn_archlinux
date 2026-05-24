### CHUNK: `sources/base-system/networkmanager/po/sk.po` (`chunk-f8dab0b35470-00002-of-00002`)

**Purpose**
- Slovak gettext catalog for NetworkManager user-facing text.
- This chunk is a late-file slice containing:
  - Property documentation strings from `src/libnmc-setting/settings-docs.h.in` (VPN, VXLAN, WireGuard, Wi-Fi, Ethernet, WPAN, hostname behavior, OVS, veth).
  - CLI/TUI/runtime strings for `nm-online`, `nmcli`, and `nmtui` (usage help, prompts, status, errors, warnings).

**Important Symbols / Configuration Surface**
- High-volume setting/property vocabulary in msgids: `cloned-mac-address`, `assigned-mac-address`, `wireguard.*`, `ipv4.*`, `ipv6.*`, `vpn.timeout`, `NM_TERNARY_*`, `NM_SETTING_*` constants.
- Command grammar/help text for:
  - `nmcli connection ...`
  - `nmcli device ...`
  - `nmcli general/networking/radio/monitor ...`
- Translation-state markers:
  - Many `msgstr ""` entries (untranslated).
  - Multiple `#, fuzzy` entries (needs review/confirmation).
  - Obsoleted strings at end (`#~ ...`).

**Dependencies**
- Gettext PO workflow (`msgid`/`msgstr`, fuzzy/obsolete semantics).
- NetworkManager source extraction references (`#:` lines) across modules:
  - `libnmc-setting`, `nm-online`, `nmcli/*`, `nmtui/*`.
- Runtime consumers: terminal output, help text rendering, editor prompts.

**Integration Role**
- Provides Slovak localization coverage across:
  - Low-level setting descriptions shown in docs/introspection contexts.
  - Operational UX for CLI/TUI flows (connect, edit, delete, monitor, errors).
- Acts as the language layer between upstream source strings and Slovak end users; missing entries fall back to English.

**Risks**
- Untranslated/fuzzy entries can produce mixed-language UX and inconsistent guidance.
- Large, option-dense usage strings are high risk for drift when source command syntax changes.
- Security/networking terminology (WPA/WEP/PMF/FILS/WireGuard/routing policy) is semantically sensitive; mistranslation can mislead configuration.
- This chunk starts mid-entry (`"rty."`), so local context for the first shown string is incomplete.

**Study Notes**
- Prioritize verification of long `nmcli` usage blocks and setting descriptions (highest impact for operator correctness).
- Audit fuzzy entries first, then fill empty `msgstr`.
- Keep exact tokens/keywords/flags untranslated where command syntax requires literal matching.
- Cross-check terminology consistency for connection states, activation errors, and security modes across `nmcli` and `nmtui`.
