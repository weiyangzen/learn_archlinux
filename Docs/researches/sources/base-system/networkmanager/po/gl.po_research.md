# Research: sources/base-system/networkmanager/po/gl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/gl.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/gl.po/chunk-b1ea3681e391-00001-of-00002_research.md` |
| 2 | 262144-425900 | `Docs/researches/chunks/sources/base-system/networkmanager/po/gl.po/chunk-b1ea3681e391-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b1ea3681e391-00001-of-00002`

## CHUNK Research Notes: `sources/base-system/networkmanager/po/gl.po` (chunk `...00001-of-00002`)

### Purpose
- This is a GNU gettext PO catalog for **Galician (`gl`)** translations of NetworkManager user-facing strings.
- It localizes messages from many subsystems: daemon/core, `nmcli`, `nmtui`, libnm validation errors, policykit actions, VPN helpers, crypto error paths, and setting documentation text.

### Important symbols/configuration
- PO header metadata is present and operationally important:
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15...`
  - `PO-Revision-Date: 2017-04-21...` (notably old)
- Translation units use:
  - `msgid` / `msgstr`
  - `msgctxt` for context-sensitive keys (e.g., `"connection id fallback"`, `"long device name"`)
  - flags like `#, c-format` (format-placeholder-sensitive) and `#, fuzzy` (needs review)
- Source references (`#:`) map each string to exact C sources and templates, aiding traceability.

### Dependencies
- Depends on gettext toolchain and runtime locale loading (`.po` compiled to `.mo`).
- Depends on stability of upstream `msgid` strings from NetworkManager source; changed msgids invalidate prior translations.
- Format correctness depends on matching C `printf` placeholders in translated `msgstr`.

### Integration role
- Provides localized UX across:
  - system policy prompts/actions (`org.freedesktop.NetworkManager.policy`)
  - CLI/TUI states and errors (`nmcli`, `nmtui`)
  - connection/setting validation diagnostics (libnm-core/libnmc)
  - crypto/cert/key parsing failures.
- If untranslated or fuzzy, NetworkManager generally falls back to English for those strings.

### Risks
- High staleness signal: PO revision is much older than POT date; many entries are `fuzzy` or empty `msgstr`.
- Potential runtime quality regressions:
  - untranslated new features (WireGuard, OVS, SR-IOV, MACsec, MPTCP, etc.) showing English in Galician locale
  - misleading fuzzy carry-overs (wrong semantic mapping)
  - `c-format` mismatch risk can break message formatting or trigger warnings.
- This file is data-only (no executable logic), but translation errors directly affect diagnostics and operator comprehension.

### Study notes
- Prioritize QA for:
  - `#, fuzzy` entries and blank `msgstr`
  - all `c-format` strings and `%s/%d/%u` placeholder parity
  - security/auth/policy prompts where mistranslation is high impact.
- Because this is chunk 1/2, final coverage of unresolved strings requires checking chunk 2 before concluding completeness metrics.

### Chunk 2: `chunk-b1ea3681e391-00002-of-00002`

## `sources/base-system/networkmanager/po/gl.po` (chunk `00002-of-00002`)

### Purpose
Galician (`gl`) gettext catalog for NetworkManager user-facing text. This chunk is mostly:
- Long property documentation strings from `src/libnmc-setting/settings-docs.h.in` (SR-IOV, TC, team, tun/tap, VLAN, VPN, VXLAN, WireGuard, Wi-Fi, 802.15.4, hostname policy, OVS/veth).
- CLI/TUI strings for `nm-online`, `nmcli` (`connection`, `device`, `general`, `radio`, etc.), and `nmtui` dialogs, prompts, errors, and help text.

### Important Symbols / Configuration
- Gettext entry structure: `msgid` (source English), `msgstr` (Galician translation).
- Source mapping comments: `#:` point to exact C/header locations.
- Quality/state markers: `#, fuzzy` indicates uncertain/outdated translations.
- Obsolete historical entries: `#~ msgid` / `#~ msgstr`.
- Plural handling appears (`msgid_plural` + indexed `msgstr[...]`) for count-sensitive messages.

### Dependencies
- GNU gettext/libintl pipeline (`.po` -> compiled `.mo` at build/install time).
- NetworkManager components emitting these strings (`nmcli`, `nmtui`, `nm-online`, libnmc setting docs).
- Runtime locale selection (`LANG`, `LC_MESSAGES`) for activation.

### Integration Role
This file is the localization layer between NetworkManager core code and Galician-speaking users:
- Command help and interactive editor guidance.
- Operational errors/warnings/status transitions.
- Property descriptions shown in CLI editors/docs, including advanced networking features.

### Risks
- Many entries in this chunk are untranslated (`msgstr ""`) for new/complex help text, causing mixed-language UX.
- Multiple `fuzzy` entries can be semantically wrong or stale after source string changes.
- Large technical paragraphs (routing/WireGuard/Wi-Fi security) are high-impact; inaccurate translation can mislead configuration decisions.
- Some inconsistencies/typos in translated output indicate potential QA gaps.

### Study Notes
- This chunk is a good map of NetworkManager feature surface area from a user-text perspective.
- The `settings-docs.h.in` block effectively enumerates supported connection properties and defaults.
- `nmcli` usage/help blocks here can be used to trace command grammar and expected argument validation paths in source code.
