# Research: sources/base-system/networkmanager/po/cs.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/cs.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/cs.po/chunk-d180525cfc0b-00001-of-00002_research.md` |
| 2 | 262144-431827 | `Docs/researches/chunks/sources/base-system/networkmanager/po/cs.po/chunk-d180525cfc0b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d180525cfc0b-00001-of-00002`

## Chunk Notes: `sources/base-system/networkmanager/po/cs.po` (partial, bytes `0-262144`)

### Purpose
- Czech gettext catalog for NetworkManager.
- Localizes user-facing text across daemon logs, CLI (`nmcli`), TUI (`nmtui`), policy prompts, validation errors, and crypto/auth flows.

### Important Symbols / Configuration
- PO header metadata is present and current to 2023 (`POT-Creation-Date: 2023-04-06`, `PO-Revision-Date: 2023-04-07`).
- Plural rule is explicitly defined for Czech: `nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`.
- Uses standard gettext markers:
  - `msgid` / `msgstr`
  - `msgctxt` (contextual disambiguation, e.g., connection fallback IDs, long device names)
  - `#, c-format` (format-string safety requirement)
  - `#, fuzzy` (translation uncertain/outdated)
- Source references (`#:`) map strings to many modules (`src/core`, `libnm-core`, `libnmc-*`, `nmcli`, `nmtui`, crypto backends).

### Dependencies
- Depends on GNU gettext tooling and runtime locale loading.
- Indirectly depends on all modules emitting translatable strings (`_()`, `N_()`, plural/context variants) in NetworkManager.
- Format-sensitive entries depend on argument parity with C format specifiers.

### Integration Role
- Central Czech localization layer for:
  - PolicyKit action prompts.
  - Connection/device type names.
  - Validation and parser errors (IP, VLAN, WireGuard, OVS, VPN, certs, etc.).
  - Secret prompts/authentication dialogs.
- Impacts user comprehension and operator troubleshooting in localized environments.

### Risks Observed in This Chunk
- Many `fuzzy` entries indicate potentially stale/incorrect wording.
- Multiple untranslated entries (`msgstr ""`) remain, especially newer/technical messages.
- Some translations appear semantically mismatched (likely legacy copy/paste drift), which can mislead debugging.
- High volume of `c-format` strings raises risk of placeholder/order mistakes during translation updates.

### Study Notes
- This is chunk `1/2`; file is incomplete in this view.
- Prioritize review of:
  - `fuzzy` + empty `msgstr` entries.
  - Security/authentication and policy messages first (highest UX/operational impact).
  - `c-format` entries for placeholder correctness.
- Run gettext QA checks (`msgfmt --check`) and targeted runtime spot checks in `nmcli`/`nmtui` for high-risk strings.

### Chunk 2: `chunk-d180525cfc0b-00002-of-00002`

## `sources/base-system/networkmanager/po/cs.po` (chunk `00002-of-00002`)

### Purpose
This chunk is a Czech gettext catalog segment for NetworkManager, covering:
- setting/property documentation text (mostly from `settings-docs.h.in`),
- CLI/TUI runtime strings (`nmcli`, `nmtui`, `nm-online`),
- errors, usage/help text, prompts, and status labels.

### Important symbols/configuration surfaced in strings
- Network setting constants and enums are heavily documented in translatable text, including:
  - `NM_TERNARY_*`, `NM_VLAN_FLAG_*`, `NM_SETTING_PROXY_METHOD_*`,
  - wireless/security flags (`PMF`, `FILS`, WPS, MAC randomization),
  - VPN/WireGuard fields (peer routes, `fwmark`, private key flags),
  - device/virtual interface settings (SR-IOV VF descriptors, TC qdiscs/filters, VXLAN, VLAN, TUN/TAP, OVS, team/bond/bridge).
- CLI contract-like help text exists for many commands:
  - `nmcli connection ...`, `nmcli device ...`, `nmcli general/networking/radio/...`.
- A notable translator comment warns that one success message is script-parsed and should not change casually.

### Dependencies
- Depends on GNU gettext PO workflow (`msgid`/`msgstr`, `#, fuzzy`, plural entries).
- Tied to many upstream source modules via `#:` references:
  - `src/libnmc-setting/...`, `src/nmcli/...`, `src/nmtui/...`, `src/nm-online/...`.

### Integration role
- Acts as the localization layer for user-facing text across NetworkManager CLI/TUI and setting docs.
- If a string is untranslated or fuzzy, runtime likely falls back to English, affecting Czech UX consistency.
- Because strings mirror command syntax/help, this file also indirectly affects operator guidance and automation readability.

### Risks observed in this chunk
- Many `msgstr ""` (untranslated) and many `#, fuzzy` entries suggest incomplete or stale localization.
- High churn risk: settings docs include many protocol-specific details and defaults; upstream changes can quickly desync translations.
- Long, complex security/networking descriptions increase mistranslation risk (especially default semantics and conditional behavior).
- Mixed obsolete (`#~`) entries indicate catalog drift and maintenance burden.

### Study notes
- This half appears to be the “dense technical” end of the catalog: advanced settings docs + full nmcli/nmtui command help.
- Prioritize review of:
  1. `fuzzy` entries for actionable error/help output,
  2. security-related strings (WEP/WPA/WPA3, PMF/FILS, WireGuard routing behavior),
  3. script-sensitive success/error messages used by tooling.
