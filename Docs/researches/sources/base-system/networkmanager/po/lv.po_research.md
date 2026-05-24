# Research: sources/base-system/networkmanager/po/lv.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/lv.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/lv.po/chunk-f16a7dfffe51-00001-of-00002_research.md` |
| 2 | 262144-390497 | `Docs/researches/chunks/sources/base-system/networkmanager/po/lv.po/chunk-f16a7dfffe51-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f16a7dfffe51-00001-of-00002`

## `sources/base-system/networkmanager/po/lv.po` (Chunk 1/2)

- **Purpose**: Latvian (`lv`) gettext catalog for NetworkManager. It localizes CLI/UI/polkit text, validation errors, and settings documentation shown across `nmcli`, `nmtui`, core daemon messages, and plugin-related flows.
- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Language: lv`, `Plural-Forms: nplurals=3; ...`.
  - Translation units use `msgid`/`msgstr`; contextual keys via `msgctxt` (e.g., connection-id fallback); format-sensitive entries marked `c-format`.
  - Many entries are marked `#, fuzzy` or have empty `msgstr`, indicating stale or untranslated strings.
  - Source references (`#:`) map each string to C sources across NetworkManager subsystems (core, libnm, crypto, settings, nmcli/nmtui).
- **Dependencies**: Standard gettext localization pipeline (`.po` -> compiled catalog), and runtime locale loading by NetworkManager components. String correctness depends on upstream source string stability and placeholder consistency (`%s`, `%u`, etc.).
- **Integration role**: Central localization layer for Latvian output of policy prompts, connection/device type labels, network/security validation failures, and extensive user-facing setting docs (including VPN, WireGuard, 802.1x, VLAN/OVS/TC, DHCP/IP config).
- **Risks**:
  - High drift risk: PO revision is much older than POT date, with many fuzzy/empty translations likely causing English fallback or inaccurate Latvian text.
  - Safety/usability risk: mistranslated auth/security/error messages can mislead users during credential, certificate, or policy decisions.
  - Formatting risk: `c-format` entries must preserve placeholders/order; bad translations can trigger runtime formatting issues.
- **Study notes**:
  - This chunk is mostly message inventory and validation/error vocabulary, not behavior logic.
  - Useful focus areas for QA: fuzzy entries, untranslated critical prompts (auth/polkit/security), and all `c-format` lines.
  - Since this is chunk 1/2, completeness/coverage assessment should be finalized after reviewing chunk 2.

### Chunk 2: `chunk-f16a7dfffe51-00002-of-00002`

## CHUNK Notes — `sources/base-system/networkmanager/po/lv.po` (chunk 2/2)

### Purpose
This chunk is a **Latvian gettext catalog segment** for NetworkManager UI/CLI text.  
It localizes:
- `settings-docs.h.in` property descriptions (Ethernet/Wi‑Fi/WireGuard/WPAN/etc.).
- `nm-online`, `nmcli`, and `nmtui` help text, prompts, status strings, and errors.

### Important symbols/configuration surfaced in this chunk
- **Network setting property docs** (as translatable prose): MAC handling (`cloned-mac-address`, `assigned-mac-address` semantics), MTU, WoL flags, Wi‑Fi security modes (`wpa-psk`, `sae`, `owe`, PMF/FILS), WireGuard routing/fwmark behavior, hostname policy priorities, device matching constraints.
- **CLI contract text** for `nmcli` subcommands:
  - `connection` (`show/up/down/add/modify/edit/delete/import/export/migrate/...`)
  - `device` (`status/show/connect/reapply/modify/disconnect/delete/wifi/lldp/checkpoint`)
  - `general/networking/radio/monitor`
- **Interactive editor command vocabulary**: `goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`, `quit`.
- **State/error labels** used in output parsing contexts (`activated`, `deactivated`, `Error: ...`, connectivity states).

### Dependencies
- GNU gettext PO pipeline (`msgid`/`msgstr`, fuzzy markers, plural forms).
- Upstream source string emitters in:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nm-online/*.c`
  - `src/nmcli/*.c`
  - `src/nmtui/*.c`
- Runtime locale selection in NetworkManager tooling.

### Integration role
This file sits at the **presentation boundary**:
- No networking logic is implemented here.
- It directly affects user-facing behavior in Latvian locale for CLI/TUI docs, prompts, diagnostics, and security-setting explanations.
- It supports consistency across `nmcli`, `nmtui`, and docs-derived property descriptions.

### Risks
- Many entries in this chunk are still `msgstr ""` or `#, fuzzy`, implying **incomplete/stale localization**.
- Several older fuzzy translations appear semantically off relative to newer msgids, risking misleading output.
- Translation of CLI text can impact users/scripts relying on localized output; upstream even warns some messages are parse-sensitive.
- Security-sensitive docs (WEP/WPA/PMF/FILS/WireGuard routing) being untranslated can reduce operator comprehension.

### Study notes
- Prioritize reviewing untranslated/fuzzy entries tied to:
  1. Security/authentication,
  2. Route/default-route/WireGuard behavior,
  3. `nmcli` command usage/help blocks.
- Cross-check this PO against current template (`.pot`) to detect msgid drift.
- Validate plural forms and formatting tokens (`%s`, `%d`, positional `%1$s`) to avoid runtime formatting issues.
