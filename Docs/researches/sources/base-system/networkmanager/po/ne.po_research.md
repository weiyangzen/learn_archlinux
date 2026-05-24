# Research: sources/base-system/networkmanager/po/ne.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ne.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ne.po/chunk-337f2f2bb26b-00001-of-00002_research.md` |
| 2 | 262144-395582 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ne.po/chunk-337f2f2bb26b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-337f2f2bb26b-00001-of-00002`

## CHUNK: `sources/base-system/networkmanager/po/ne.po` (bytes 0-262144)

### Purpose
- Nepali (`Language: ne`) gettext catalog for NetworkManager UI/CLI/policy strings.
- Maps English `msgid` strings to Nepali `msgstr` translations used at runtime in nmcli/nmtui/libnm/polkit prompts and error output.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (older than template)
  - `Plural-Forms: nplurals=2; plural=n !=1`
- Translation mechanics visible in this chunk:
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#, c-format` and `%s/%d/%u/...` placeholders require strict format compatibility.
  - `msgctxt` used for context-sensitive strings (e.g., `"connection id fallback"`).
- Content scope in this chunk is broad: policy actions, device/connection type labels, validation/error messages, crypto/VPN parsing errors, and long `settings-docs.h.in` help text.

### Dependencies
- GNU gettext toolchain and locale loading (`.po` -> compiled `.mo` in build/install flow).
- Tight coupling to source strings extracted from many modules (e.g., `src/core/*`, `src/libnm-core-impl/*`, `src/nmcli/*`, `src/nmtui/*`).
- Depends on stable `msgid` text; any upstream wording change invalidates prior translation entries.

### Integration role
- Single localization surface spanning daemon, client libs, nmcli, nmtui, and policy prompts.
- Referenced source comments (`#:` paths) show this file is generated/maintained from xgettext extraction across the whole NetworkManager codebase.
- Acts as user-facing language layer; untranslated entries fall back to English.

### Risks
- High staleness risk: old PO revision date vs newer POT date implies likely untranslated drift.
- Many entries in this chunk are empty `msgstr ""`; Nepali users may get mixed English/Nepali UI.
- Numerous `fuzzy` entries and repeated generic translations (e.g., many connection types mapped to VPN-like text) can cause semantic inaccuracies.
- Formatting risk in translated `c-format` strings (placeholder/order mismatch) could break runtime messages.
- Chunk ends mid-entry (partial file view), so completeness/consistency cannot be confirmed from this segment alone.

### Study notes
- Prioritize auditing:
  1. `fuzzy` + `c-format` entries first.
  2. Core policy/auth/error paths next (polkit, device activation failures, secret prompts).
  3. Long `settings-docs` help blocks for terminology consistency.
- Useful quality checks for full file: `msgfmt --check --check-format` and fuzzy/empty entry statistics.

### Chunk 2: `chunk-337f2f2bb26b-00002-of-00002`

### `sources/base-system/networkmanager/po/ne.po` (chunk `337f2f2bb26b-00002-of-00002`)

**Purpose**
- This chunk is a GNU gettext catalog segment for NetworkManager’s Nepali locale (`ne`), mapping `msgid` UI/help/error text to `msgstr`.
- It primarily covers:
  - Network setting/property documentation text (from `settings-docs.h.in`)
  - `nm-online`, `nmcli`, and `nmtui` CLI/TUI prompts, usage, status, and errors.

**Important symbols/configuration surfaced in this chunk**
- Many NetworkManager property docs and enums are exposed as localizable text, including:
  - Ethernet/Wi‑Fi MAC handling (`cloned-mac-address`, `assigned-mac-address`, random/stable modes, masks)
  - Link negotiation (`speed`, `duplex`, `auto-negotiate`)
  - Wake-on-LAN / Wake-on-WLAN flags (`NM_SETTING_WIRED_WAKE_ON_LAN_*`, `NM_SETTING_WIRELESS_WAKE_ON_WLAN_*`)
  - WireGuard settings (`fwmark`, `ip4-auto-default-route`, `peer-routes`, keys, MTU, listen-port)
  - Wi‑Fi security modes (`wpa-psk`, `sae`, `wpa-eap`, PMF/FILS/WEP/LEAP)
- `nmcli` command grammars are embedded as translatable usage blocks for:
  - `connection`, `device`, `general`, `networking`, `radio`, `agent`, `monitor`
  - Interactive editor commands (`goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`, etc.)

**Dependencies**
- gettext/i18n toolchain (`msgid`/`msgstr`, fuzzy markers, plural forms entries).
- Tight coupling to source strings referenced by comments, e.g.:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nmcli/*.c`, `src/nmtui/*.c`, `src/nm-online/nm-online.c`
- Runtime integration depends on NetworkManager loading compiled locale catalogs (`.mo`) for `ne`.

**Integration role**
- Provides localized UX across CLI (`nmcli`, `nm-online`) and TUI (`nmtui`).
- Also localizes long-form property documentation shown in tools/help flows, so mistranslations can affect user configuration decisions.

**Risks**
- Large number of empty `msgstr ""` entries in this chunk imply fallback to English for many strings (incomplete localization).
- Several `#, fuzzy` entries indicate potentially stale/unchecked translations after source-string changes.
- Some translated strings appear semantically mismatched (example pattern in chunk: unrelated Nepali phrase reused across many VPN/error messages), risking confusing or wrong operator feedback.
- Because many strings are command help/error text, translation drift can break usability for non-English users.

**Study notes**
- For quality review, prioritize:
  1. `#, fuzzy` entries
  2. Repeated generic translations used for distinct errors
  3. Critical operation strings (activation/deactivation errors, argument validation, security prompts)
- Cross-check against `msgid` in referenced C files before editing, because help syntax and scripted outputs may be compatibility-sensitive.
