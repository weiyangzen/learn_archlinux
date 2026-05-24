# Research: sources/base-system/networkmanager/po/es.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/es.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/es.po/chunk-ae8274fd935d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/es.po/chunk-ae8274fd935d-00002-of-00003_research.md` |
| 3 | 524288-606289 | `Docs/researches/chunks/sources/base-system/networkmanager/po/es.po/chunk-ae8274fd935d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ae8274fd935d-00001-of-00003`

### `sources/base-system/networkmanager/po/es.po` (Chunk 1/3)

**Purpose**
- Spanish gettext catalog for NetworkManager user-facing text: polkit actions, daemon logs, validation errors, `nmcli`/`nmtui` prompts, device/connection type labels, and settings documentation strings.
- This chunk covers a very broad slice of runtime and CLI diagnostics, including newer domains like WireGuard, VRF, Wi‑Fi P2P, OVS, MPTCP-related messages.

**Important symbols / configuration**
- Standard PO header fields are present (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `Plural-Forms`).
- Uses gettext constructs: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, and many `#, fuzzy` markers.
- Source references (`#:`) map each string to concrete C sources and `.policy` files, making this file a cross-module localization index.
- Contains mixed translation provenance comments (manual + TM/auto-merged entries), indicating uneven quality/history.

**Dependencies**
- Depends on gettext toolchain semantics (format placeholders, plural rules, fuzzy handling).
- Depends on upstream string extraction from many NetworkManager components (`src/core`, `libnm-*`, `nmcli`, `nmtui`, policy XML templates).
- Runtime consumers include daemon logs, CLI output, interactive auth prompts, and policy authorization UI text.

**Integration role**
- Central i18n layer for Spanish across NetworkManager stack.
- A single translation file influences behavior visibility for admins/users in debugging, policy prompts, security/auth workflows, and connection setup UX.
- The chunk shows heavy coupling to validation logic: many errors from keyfile parsing, IP rules/routes, crypto/cert handling, VPN/plugin loading, interface naming, and link-layer settings.

**Risks observed in this chunk**
- Many `fuzzy` entries and several untranslated `msgstr ""` entries indicate drift vs current POT.
- Metadata mismatch suggests staleness: `POT-Creation-Date` is newer than `PO-Revision-Date`.
- Potentially risky localization defects in security/network contexts:
  - Terminology drift (e.g., PAN/NAP, newer WireGuard/OVS/MPTCP wording).
  - Placeholder-sensitive strings (`%s`, `%u`, `%d`) must stay format-safe.
  - Some strings appear mistranslated or semantically outdated, which can mislead troubleshooting.
- Chunk ends mid-entry (truncated), so full consistency cannot be assessed from this part alone.

**Study notes / next-pass focus**
- Prioritize auditing all `#, fuzzy` and empty `msgstr` entries in this chunk.
- Validate `c-format` placeholder parity (`msgid` vs `msgstr`) before `msgfmt --check`.
- Focus first on high-impact domains: auth/certs, VPN/WireGuard, IP rule parsing, policy/permission prompts.
- In chunk 2/3 and 3/3, confirm whether header/version staleness and fuzzy density continue, then estimate translation debt.

### Chunk 2: `chunk-ae8274fd935d-00002-of-00003`

## `sources/base-system/networkmanager/po/es.po` (chunk `00002/00003`)

- **Purpose**
  - Spanish (`es`) gettext catalog for NetworkManager user-facing text.
  - This chunk is dominated by translations of `settings-docs.h.in` property descriptions plus CLI/help/runtime strings from `nm-online`, `nmcli`, `nmtui`, and `libnmt-newt`.

- **Important symbols/configuration surfaced in this chunk**
  - Large coverage of NetworkManager setting keys and enums in docs text: bridge/STP/VLAN, DHCP (`dhcp-*`, IAID/DUID), IPv4/IPv6 (`method`, `route-table`, `addr-gen-mode`, privacy), tunnel/MACsec/SR-IOV/TC/WireGuard, Wi-Fi/WPA/WPS/PMF/FILS, VPN, OVS, team/bond/bridge behaviors.
  - Many constant names and flags appear verbatim in descriptions (for example `NM_SETTING_*`, `NM_IP_TUNNEL_FLAG_*`, `NM_TERNARY_*`), which are API-facing identifiers and should remain exact.
  - CLI command UX strings are present for `nmcli connection ...` and `nmcli device ...` usage/help, including interactive editor verbs (`goto`, `set`, `remove`, `verify`, `save`, `activate`).

- **Dependencies and integration role**
  - Depends on GNU gettext PO workflow (`msgid`/`msgstr`, `#, fuzzy`, empty `msgstr`).
  - References show integration with:
    - `src/libnmc-setting/settings-docs.h.in` (property docs exposed by tools/UI),
    - `src/nmcli/*.c` (CLI output/help/errors),
    - `src/nm-online/nm-online.c`,
    - `src/libnmt-newt/*` and `src/nmtui/*` (TUI dialogs).
  - Acts as a localization layer only; behavior is implemented in referenced C sources.

- **Risks observed in this chunk**
  - Multiple untranslated entries (`msgstr ""`) for newer properties/features, causing fallback to English in Spanish locale.
  - Numerous `#, fuzzy` entries: likely stale/out-of-sync translations after upstream `msgid` changes (risk of semantic drift).
  - At least one translation typo in source text appears (`"writting"` in an error string), which may propagate user-facing quality issues.
  - Some long security/networking semantics (routing, DNS priority/split DNS, WireGuard auto-route logic) are complex; partial or outdated translation can mislead operators.
  - CLI text is localized; users/scripts parsing non-`C` locale output may break if they assume English tokens.

- **Study notes**
  - Prioritize review of fuzzy/empty strings for high-impact areas: DHCP identity fields, DNS priority/search behavior, IPv6 addr-gen/privacy, WireGuard auto-default-route, Wi-Fi security modes.
  - Cross-check translated descriptions against current `msgid` for versioned behavior notes (`Since ...`, `Deprecated: 1`, defaults/fallback chains).
  - Keep enum/flag/token literals untouched while improving explanatory prose accuracy.

### Chunk 3: `chunk-ae8274fd935d-00003-of-00003`

## CHUNK Notes: `sources/base-system/networkmanager/po/es.po` (chunk `ae8274fd935d-00003-of-00003`)

### Purpose
This chunk is the tail portion of the Spanish (`es`) gettext catalog for NetworkManager, covering many `nmcli` and `nmtui` user-facing strings: command usage/help text, runtime status/error messages, prompts, and UI labels.

### Important Symbols / Configuration
- `msgid` / `msgstr`: canonical English source text and Spanish translation.
- Source anchors like `#: src/nmcli/devices.c:...` and `src/nmtui/...`: map each string to specific code paths.
- Flags/comments:
  - `#, fuzzy`: translation is approximate/review-needed.
  - `#~ msgid`: obsolete/removed strings kept as historical entries.
  - `msgstr ""` on active entries: untranslated strings still present.
- Includes operationally sensitive UX text:
  - `nmcli device checkpoint ...` help and checkpoint confirmation strings (`Yes`/`No`).
  - Wi‑Fi/security prompts (SSID/BSSID, password validation, hotspot password output).
  - `nmcli general reload` flags (`conf`, `dns-rc`, `dns-full`) and behavior text.

### Dependencies
- GNU gettext pipeline (`xgettext`/`msgmerge`/`msgfmt`) for extraction/merge/compile.
- Runtime locale resolution in NetworkManager CLI/TUI (`nmcli`, `nmtui`).
- Upstream C sources under `src/nmcli/*` and `src/nmtui/*` define the `msgid` contract.

### Integration Role
This file is the localization bridge between core NetworkManager logic and Spanish-speaking operators. It directly affects:
- CLI discoverability (help/usage fidelity),
- operational safety (error/warning precision),
- TUI usability across connection types (Ethernet, Wi‑Fi, VPN, VLAN, WireGuard, etc.).

### Risks
- `fuzzy` and empty `msgstr` entries can cause mixed-language UX or ambiguous instructions.
- Large help blocks (e.g., `general reload`) are prone to drift from source behavior after upstream changes.
- Terminology inconsistency (`Wi-Fi`, `WiFi`, capitalization, “Networkmanager” vs “NetworkManager”) may confuse users.
- Security-adjacent wording quality matters (password prompts, validation failures, checkpoint rollback confirmation).

### Study Notes
- Prioritize review of:
  - `fuzzy` entries,
  - untranslated active strings,
  - long procedural help texts and flag descriptions.
- Verify pluralization/context entries (`msgctxt`, `msgid_plural`) for correctness in Spanish UI flow.
- Treat this as a translation-quality and operational-clarity surface, not just linguistic polish.
