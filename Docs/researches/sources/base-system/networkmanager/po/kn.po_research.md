# Research: sources/base-system/networkmanager/po/kn.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/kn.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/kn.po/chunk-2fa34d108972-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/kn.po/chunk-2fa34d108972-00002-of-00003_research.md` |
| 3 | 524288-554201 | `Docs/researches/chunks/sources/base-system/networkmanager/po/kn.po/chunk-2fa34d108972-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2fa34d108972-00001-of-00003`

## `sources/base-system/networkmanager/po/kn.po` (chunk `00001/00003`) — Research Notes

### Purpose
Kannada (`kn`) gettext catalog for NetworkManager.  
It localizes user-facing strings across daemon logs/errors, `nmcli`/`nmtui` UX, policykit prompts, VPN/crypto validation messages, and generated settings docs text.

### Important symbols / configuration
- PO header:
  - `Language: kn`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (stale vs POT date)
- Uses standard gettext markers:
  - `#: ...` source references
  - `#, c-format` format-checked strings
  - `#, fuzzy` outdated/unverified translations
  - `msgctxt` for context-specific collisions
- Covers many domains: polkit actions, connection/device types, parser/validator errors, crypto failures, VPN plugin loading, nmcli setting prompts.

### Dependencies
- GNU gettext toolchain (`msgmerge`, `msgfmt`) for merge/build validation.
- NetworkManager source/POT generation pipeline (strings referenced from `src/core`, `libnm-*`, `nmcli`, `nmtui`, generated docs headers).
- Runtime consumers: daemon output, CLI/TUI, polkit dialogs.

### Integration role
This file is part of the i18n pipeline: PO -> compiled MO -> loaded at runtime based on locale (`kn`).  
Incorrect entries directly affect operator-visible diagnostics and authentication/security prompts.

### Risks observed in this chunk
- High staleness risk: old `PO-Revision-Date` with many newer strings.
- Many `fuzzy` and empty `msgstr ""` entries, especially around newer features (WireGuard, OVS, MACsec, advanced IP/route rules).
- Format-string correctness risk in translated `c-format` entries (example pattern drift like `%u` vs `%d` should be checked strictly).
- Terminology inconsistency risk across connection types and error categories, which can reduce troubleshooting clarity.

### Study notes
- Prioritize review of:
  - `#, c-format` + `#, fuzzy` entries
  - security/auth/crypto/polkit strings
  - newly added networking features (WireGuard/OVS/MACsec/SR-IOV/MPTCP)
- Run strict checks after edits: `msgfmt -c --check-format`.
- Use `msgmerge` against current POT to reduce obsolete/fuzzy drift.
- Keep placeholders/order, context (`msgctxt`), and newline structure exact while updating translation quality.

### Chunk 2: `chunk-2fa34d108972-00002-of-00003`

### `sources/base-system/networkmanager/po/kn.po` (CHUNK `2fa34d108972-00002-of-00003`)

**Purpose**
- Kannada (`kn`) gettext catalog for NetworkManager.
- This chunk localizes:
  - Property documentation text from `src/libnmc-setting/settings-docs.h.in` (bridge/VLAN/DCB/IP/DHCP/tunnel/VPN/Wi-Fi/WireGuard/etc.).
  - Runtime/UI/help/error strings from `nm-online`, `nmcli`, and `nmtui`.

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr`: source string and Kannada translation.
- Source references (`#:`) map each entry to C source/header locations.
- Flags:
  - `#, fuzzy`: translation may be outdated or low-confidence.
  - `#, c-format`: must preserve printf placeholders (`%s`, `%d`, `%u`, `%lld`, etc.).
- Plurals present (`msgid_plural`, `msgstr[0]`, `msgstr[1]`).
- Some entries are untranslated (`msgstr ""`), implying fallback behavior.
- Contains command usage blocks for `nmcli` subcommands (`connection`, `device`, `general`, `radio`, etc.).

**Dependencies and integration role**
- Consumed by gettext/libintl in NetworkManager CLI/TUI binaries.
- Built/validated through PO tooling (e.g., `msgfmt`) and loaded at runtime per locale.
- Directly affects usability of localized help, prompts, warnings, and setting descriptions for Kannada users.

**Risks**
- `fuzzy` entries around operational/error text can mislead users in critical networking actions.
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting issues.
- Empty `msgstr` reduces localization coverage and creates mixed-language UX.
- Long technical strings (DHCP, routing, security, WireGuard, policy routing) are easy to mistranslate semantically.

**Study notes**
- This chunk is heavily skewed toward:
  - Advanced settings documentation (`libnmc-setting` docs strings).
  - `nmcli` interactive/editor and command help text.
- Good audit targets:
  - All `#, fuzzy` entries.
  - All `#, c-format` entries for placeholder parity/order.
  - Security-sensitive wording (WEP insecurity, PMF/FILS, MAC randomization, WireGuard routing behavior).

### Chunk 3: `chunk-2fa34d108972-00003-of-00003`

## Chunk: `sources/base-system/networkmanager/po/kn.po` (bytes 524288–554201)

**Purpose**
- This chunk is a Kannada (`kn`) gettext catalog segment for NetworkManager, mainly `nmtui` UI strings and legacy/obsolete CLI messages.
- It maps English `msgid` strings to Kannada `msgstr` translations used at runtime.

**Important symbols/configuration**
- `msgid` / `msgstr`: source and translated text pairs.
- `msgctxt`: disambiguation context (for example `"Wi-Fi"`, `"Wi-Fi security"`, `"WEP key index"`, `"seconds"`).
- `#, fuzzy`: translation flagged as approximate/outdated; needs review before trusted.
- Empty `msgstr ""`: untranslated entries (seen for some newer items like WireGuard/Openconnect-related strings).
- `#~`: obsolete/deprecated messages retained from older source extraction.
- `#: src/...`: source references indicating which C file/line emits each string.

**Dependencies**
- GNU gettext workflow (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Upstream `nmtui` source modules referenced here, including:
  - `nmt-page-wifi.c`
  - `nmt-page-wireguard.c`
  - `nmt-wireguard-peer-editor.c`
  - `nmtui-connect.c`, `nmtui-edit.c`, `nmtui-hostname.c`, `nmtui.c`
- NetworkManager build/install locale packaging for `kn` catalogs.

**Integration role**
- Provides localized terminal UI text for connection creation/activation, Wi-Fi security options, WireGuard fields, routing table labels, and connection state/error dialogs.
- Includes both active strings and historical removed strings, so only non-`#~` entries affect current UI.

**Risks**
- Security/feature drift: fuzzy or missing translations on newer concepts (`WPA3 Personal`, `Enhanced Open (OWE)`, WireGuard/Openconnect fields) can mislead users.
- Reused incorrect fuzzy translations (example pattern: unrelated old translation copied into new key) may degrade clarity.
- Obsolete `#~` density suggests catalog churn; without cleanup/review, translator maintenance cost and confusion increase.
- Inconsistent terminology across networking/security terms can hurt operator comprehension in TUI workflows.

**Study notes**
- Prioritize review of all `#, fuzzy` and empty `msgstr` entries in this region.
- Validate high-impact strings first: auth/security modes, key fields, activation/deactivation/openconnect error paths.
- Run `msgfmt --check` and translation QA passes after updates.
- Compare with neighboring locale files (same source refs) to align terminology for modern features (WPA3, OWE, WireGuard).
