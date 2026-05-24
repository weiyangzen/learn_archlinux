# Research: sources/base-system/networkmanager/po/mr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/mr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/mr.po/chunk-0ec3e74fa11f-00001-of-00002_research.md` |
| 2 | 262144-522952 | `Docs/researches/chunks/sources/base-system/networkmanager/po/mr.po/chunk-0ec3e74fa11f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0ec3e74fa11f-00001-of-00002`

## `sources/base-system/networkmanager/po/mr.po` (chunk 1/2)

### Purpose
Marathi (`mr`) localization catalog for NetworkManager, using GNU gettext `.po` format.  
It translates user-facing strings across daemon, core libs, `nmcli`, `nmtui`, policy prompts, crypto errors, and setting-validation messages.

### Important symbols and configuration
- PO metadata header:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (notably older than POT date)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Language: mr`
- Core gettext fields used heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (context-specific translations, e.g. connection-id fallback)
  - Flags like `#, fuzzy` and `#, c-format`
- Source references (`#:`) map each string to exact NetworkManager modules (policy, device types, VPN, WireGuard, OVS, IP config, crypto, etc.), making this file a broad index of user-visible error/validation surfaces.

### Dependencies
- Gettext toolchain/runtime (`libintl`) for message lookup.
- NetworkManager build/i18n pipeline that extracts strings into POT and merges into this PO.
- Runtime components consuming these strings:
  - core daemon and settings validators
  - `libnm*` libraries
  - `nmcli` / `nmtui`
  - policy/auth dialogs

### Integration role
This file provides Marathi text for almost every layer of NetworkManager UX:
- authorization/polkit actions
- connection/device type labels
- low-level validation and parse errors
- interactive prompts and help text
- crypto/certificate/password failure diagnostics

If translations are missing, fuzzy, or stale, users fall back to English or get degraded clarity in troubleshooting flows.

### Risks observed in this chunk
- **Staleness risk:** revision date (2017) vs POT date (2022) suggests drift from current source strings.
- **Coverage gaps:** many `msgstr ""` entries and many `fuzzy` flags imply incomplete/low-confidence translations.
- **Format-string risk:** some translated `c-format` entries differ in specifier shape (`%d` vs `%u`, etc.); these require strict placeholder parity checks.
- **Consistency risk:** technical terms (e.g., VPN/WireGuard/OVS/security modes) are mixed between transliteration and English; could reduce usability.
- **Chunk boundary risk:** this chunk ends mid-string in generated settings docs, so full-context review requires chunk 2.

### Study notes
- Prioritize QA on:
  - `#, c-format` entries
  - `fuzzy` entries
  - empty `msgstr` for security/network-failure paths
- Useful follow-up checks for full file:
  - placeholder consistency (`msgfmt --check-format`)
  - untranslated/fuzzy inventory
  - terminology normalization for recurring networking/security terms.

### Chunk 2: `chunk-0ec3e74fa11f-00002-of-00002`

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
