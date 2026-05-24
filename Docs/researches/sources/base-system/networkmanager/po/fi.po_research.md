# Research: sources/base-system/networkmanager/po/fi.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/fi.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/fi.po/chunk-164097b580f1-00001-of-00002_research.md` |
| 2 | 262144-406241 | `Docs/researches/chunks/sources/base-system/networkmanager/po/fi.po/chunk-164097b580f1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-164097b580f1-00001-of-00002`

## `sources/base-system/networkmanager/po/fi.po` (chunk 1/2)

**Purpose**
- Finnish (`fi`) gettext catalog for NetworkManager user-facing text: policy prompts, CLI/UI labels, runtime errors, validation failures, and setting documentation.
- Maps English `msgid` strings from many C sources to Finnish `msgstr`.

**Important symbols / configuration**
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Language: fi`, `Plural-Forms: nplurals=2; plural=(n != 1)`.
- Translation structures used heavily: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`.
- Many entries have empty `msgstr` or `fuzzy`, indicating untranslated or low-confidence carry-over.
- Source references (`#:`) show broad coverage: core daemon, nmcli/nmtui, libnm-core validators, VPN/plugin loading, crypto errors, policykit strings, and settings-docs help text.

**Dependencies**
- GNU gettext toolchain and PO/POT update workflow.
- NetworkManager source string extraction from referenced files under `src/` and `data/`.
- Runtime locale selection in libc/gettext determines whether these Finnish strings are used.

**Integration role**
- Central localization layer for Finnish across daemon logs/messages and interactive tools (`nmcli`, `nmtui`).
- Includes high-volume validation and diagnostics text, so translation quality directly affects troubleshooting usability.
- Covers both short status labels and long configuration guidance paragraphs.

**Risks**
- Staleness risk: PO revision date is much older than POT creation date, suggesting untranslated newer features.
- `fuzzy` + empty translations can produce mixed-language UX and ambiguous diagnostics.
- `c-format` strings require exact placeholder compatibility; mistranslation can break formatting or clarity.
- Security/network configuration texts are precise; wording errors can mislead users during auth/cert/VPN setup.

**Study notes**
- This chunk is dominated by:
  - Policy/authorization messages (`org.freedesktop.NetworkManager.policy`).
  - Device/connection-type naming and state reasons.
  - Deep validation errors for IP, Wi-Fi security, WireGuard, OVS, team/bond/VLAN/tunnel settings.
  - Very long `settings-docs.h.in` help texts documenting nm settings semantics.
- For follow-up review, prioritize:
  - `fuzzy` and empty `msgstr`.
  - `c-format` and `msgctxt` entries.
  - Long docs/help blocks where terminology consistency is critical.
- Chunk ends mid-entry (`src/libnmc-...`), so final completeness requires chunk 2.

### Chunk 2: `chunk-164097b580f1-00002-of-00002`

## `sources/base-system/networkmanager/po/fi.po` (chunk `00002-of-00002`)

**Purpose**
- Finnish gettext catalog segment for NetworkManager user-facing text.
- This chunk is dominated by:
  - Property documentation strings from `src/libnmc-setting/settings-docs.h.in` (advanced setting descriptions).
  - CLI/TUI UX text from `nm-online`, `nmcli`, and `nmtui` (usage help, prompts, status/error messages).

**Important symbols / configuration surfaced in this chunk**
- Many NetworkManager setting/property concepts are described verbosely (VLAN, VXLAN, WireGuard, Wi-Fi security, MAC randomization/spoofing, WPS, PMF/FILS, Wake-on-LAN, hostname policy, VRF, veth, etc.).
- Constants and enums appear in help/docs text and must remain semantically accurate in translation, e.g.:
  - `NM_SETTING_WIRED_WAKE_ON_LAN_*`
  - `NM_SETTING_WIRELESS_WAKE_ON_WLAN_*`
  - `NM_SETTING_MAC_RANDOMIZATION_*`
  - `NM_TERNARY_*`
- Command grammar/help blocks for `nmcli connection`, `nmcli device`, `nmcli general`, `nmcli networking`, `nmcli radio`, and interactive editor commands (`goto`, `set`, `remove`, `verify`, `save`, `activate`, etc.).

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, `#, c-format`, plural entries).
- Tight coupling to upstream source strings in `src/libnmc-setting/*`, `src/nmcli/*`, `src/nmtui/*`, `src/nm-online/*`.
- Runtime localization path depends on `libintl`/gettext loading compiled MO files.

**Integration role**
- Provides Finnish localization for both operational commands and critical diagnostics.
- Affects user comprehension for interactive editing, connection activation/deactivation, Wi-Fi onboarding, VPN handling, and troubleshooting output.

**Risks observed**
- Many `msgstr` are empty in this chunk; many others are marked `fuzzy`.
- Some fuzzy translations appear semantically mismatched to current `msgid` (high risk for misleading errors/prompts).
- `c-format` entries require exact placeholder compatibility (`%s`, `%d`, `%u`, `%zd`, positional forms like `%1$s`), otherwise runtime formatting issues.
- Long usage/help blocks are script-adjacent in places; inaccurate translation can harm operator workflows.
- Presence of obsolete `#~` entries indicates drift/history; translators must avoid reviving stale wording unintentionally.

**Study notes**
- Prioritize review of:
  - `#, c-format` and pluralized messages first.
  - Security-sensitive wording (WEP insecurity, hidden SSID caveats, key handling).
  - `nmcli` command usage sections where option semantics must stay exact.
- When updating, verify placeholder parity and run gettext validation (`msgfmt --check*`) before integrating.
