# Research: sources/base-system/networkmanager/po/ka.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ka.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ka.po/chunk-f165f5c55134-00001-of-00002_research.md` |
| 2 | 262144-517460 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ka.po/chunk-f165f5c55134-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f165f5c55134-00001-of-00002`

## File: `sources/base-system/networkmanager/po/ka.po` (Chunk `00001/00002`)

- **Purpose**
  - Georgian (`ka`) gettext catalog for NetworkManager UI/CLI/policy/error text.
  - Localizes strings from core daemon, `libnm*`, `nmcli`, `nmtui`, VPN helpers, crypto, and policykit actions.
  - This chunk is a **partial view** (ends mid-entry), so coverage/completeness cannot be finalized yet.

- **Important symbols/configuration**
  - PO header metadata is present and current:
    - `POT-Creation-Date: 2025-02-18`
    - `PO-Revision-Date: 2025-02-18`
    - `Language: ka`
    - `Plural-Forms: nplurals=1; plural=0;`
    - `X-Generator: Poedit 3.5`
  - Uses standard gettext fields: `msgid`, `msgstr`, occasional `msgctxt`, `#, c-format`, and source refs (`#:`).
  - Many strings include format placeholders (`%s`, `%u`, `%d`, `%lld`) that must stay structurally identical in translation.

- **Dependencies**
  - Gettext toolchain (`msgfmt`, `xgettext`, PO merge/update process).
  - NetworkManager source extraction points across many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/libnmc-setting/*`, etc.).
  - Build/release localization pipeline that compiles PO into runtime translation artifacts.

- **Integration role**
  - Governs Georgian user-facing text for:
    - Privilege/policy prompts (`org.freedesktop.NetworkManager.policy`).
    - Device/connection type labels (Ethernet/Wi‑Fi/VPN/WireGuard/VLAN/etc.).
    - Validation and parser errors (IP, routes, keys, certs, JSON, WireGuard peers, OVS, bonding, etc.).
    - Interactive prompts in `nmcli`/`nmtui` (username/password/secret requests).
  - Directly impacts operational clarity during network troubleshooting and configuration.

- **Risks observed in this chunk**
  - **Untranslated entries exist** (`msgstr ""`) for multiple validation/error strings; Georgian users may see fallback English in key failure paths.
  - **Terminology consistency risk** across very broad domains (Wi‑Fi auth modes, PKCS, OVS, SR-IOV, MPTCP, DHCP rules).
  - **Placeholder integrity risk** in `c-format` messages; any mismatch can break runtime formatting or degrade diagnostics.
  - **Quality drift risk**: mixed translation style and occasional typo-like outputs suggest uneven review density.
  - Chunk ends mid-docstring (`settings-docs.h.in`), so long descriptive property texts are not fully assessable yet.

- **Study notes**
  - Prioritize QA on high-impact paths: authentication failures, IP/routing validation, VPN/WireGuard errors, and policykit prompts.
  - Run strict format checks (`msgfmt --check-format`) and untranslated/fuzzy audits before release.
  - In chunk 2, confirm completion/consistency of long `settings-docs.h.in` explanatory strings and any remaining empty `msgstr` entries.

### Chunk 2: `chunk-f165f5c55134-00002-of-00002`

## File: `sources/base-system/networkmanager/po/ka.po` (chunk `f165f5c55134-00002-of-00002`)

### Purpose
This chunk is the latter half of the Georgian (`ka`) gettext catalog for NetworkManager. It localizes:
- `libnmc-setting` property documentation (large block from `settings-docs.h.in` entries).
- User-facing CLI/TUI strings for `nm-online`, `nmcli`, and `nmtui` (usage text, errors, prompts, status labels).

### Important symbols / configuration
- Core PO primitives: `msgid`, `msgstr`, `#: source refs`, `#, c-format`, and one plural block (`msgid_plural` with `msgstr[0]`).
- Many `msgstr ""` entries remain untranslated in this chunk, especially long help/usage blocks and settings docs.
- Format-sensitive strings are common (`%s`, `%d`, `%u`, `%lld`, `%zd`), requiring exact placeholder fidelity.
- Some entries are marked with translator history/fuzzy context (`#| msgid ...`), indicating prior source-string evolution.

### Dependencies
- GNU gettext tooling and PO/MO compilation pipeline.
- Upstream source string producers in:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nm-online/*`
  - `src/nmcli/*`
  - `src/nmtui/*`
- Runtime consumers: NetworkManager CLI (`nmcli`), TUI (`nmtui`), and related helper binaries.

### Integration role
This file is the localization boundary between NetworkManager internals and Georgian-speaking users. It affects:
- Discoverability and correctness of command usage.
- Clarity of networking/security settings (e.g., DHCP, DNS, WireGuard, MACsec, Wi-Fi auth modes).
- Reliability of interactive flows (editor prompts, validation errors, activation/deactivation states).

### Risks
- **Coverage risk:** many untranslated `msgstr` cause mixed-language UX.
- **Semantic risk:** incorrect translation of network/security terms can mislead configuration choices.
- **Runtime risk:** placeholder mismatch in `c-format` strings can break output or trigger formatting errors.
- **Pluralization risk:** incomplete plural forms (or wrong indices) can produce grammatically/technically wrong messages.
- **Drift risk:** long settings docs reference versioned behavior (e.g., deprecations/defaults); translations may lag source updates.

### Study notes
- Prioritize review of `c-format` and plural entries first (highest breakage risk).
- Next, translate high-frequency operator paths: `nmcli connection/device/general` usage/errors.
- Then address long `settings-docs` descriptions, especially security/authentication and routing semantics.
- Validate with `msgfmt --check-format` and a runtime smoke test (`LANG=ka_GE.UTF-8 nmcli ...`) for critical commands.
