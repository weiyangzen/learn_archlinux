# Research: sources/base-system/networkmanager/po/eo.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/eo.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/eo.po/chunk-cce69298bd3c-00001-of-00002_research.md` |
| 2 | 262144-408301 | `Docs/researches/chunks/sources/base-system/networkmanager/po/eo.po/chunk-cce69298bd3c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cce69298bd3c-00001-of-00002`

## `sources/base-system/networkmanager/po/eo.po` (chunk `0-262144` of `2`)

### Purpose
Esperanto (`eo`) gettext catalog for NetworkManager.  
This chunk maps English `msgid` strings to Esperanto `msgstr` for daemon logs, nmcli/nmtui UX text, policy prompts, validation errors, and generated settings documentation.

### Important symbols/configuration
- PO header metadata:
  - `Language: eo`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2020-01-12` (older than POT)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translation entry structure:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (for example connection-id fallback)
  - flags like `#, fuzzy` (needs review)
  - many empty `msgstr ""` entries (untranslated in this chunk)
- Source references (`#:`) span many modules:
  - core daemon, device backends, keyfile parser, VPN/crypto, libnm validation, nmcli/nmtui, settings docs.

### Dependencies
- GNU gettext toolchain (`po` -> compiled catalog).
- String extraction from upstream C sources and generated docs (`settings-docs.h.in`).
- Runtime consumers: NetworkManager daemon, libnm, nmcli, nmtui, policykit-facing text.

### Integration role
This file is the Esperanto localization layer for user-visible and admin-visible messages.  
At runtime, untranslated/fuzzy entries generally fall back to English or potentially outdated wording, so this file directly affects CLI/TUI readability and troubleshooting clarity for Esperanto users.

### Risks observed in this chunk
- **Staleness risk**: PO revision predates POT, so newer strings appear untranslated.
- **Quality risk**: numerous `fuzzy` entries and blanks can produce mixed-language UX.
- **Diagnostic clarity risk**: many entries are low-level validation/errors; weak translation quality can hinder support/debugging.
- **Consistency risk**: terminology appears mixed in places across subsystems (VPN/Wi‑Fi/device naming).

### Study notes
- Treat this as a localization-heavy cross-cut slice of NetworkManager behavior: each `msgid` points to a concrete validation or state path in code.
- For follow-up research, prioritize:
  1. `fuzzy` and empty `msgstr` entries.
  2. High-impact operational messages (auth failures, IP config, VPN/plugin load errors).
  3. Generated settings-doc strings, since they shape nmcli help and interactive prompts.

### Chunk 2: `chunk-cce69298bd3c-00002-of-00002`

## CHUNK Notes: `sources/base-system/networkmanager/po/eo.po` (chunk-cce69298bd3c-00002-of-00002)

**Purpose**
- Esperanto gettext catalog entries for NetworkManager user-facing text.
- This chunk is the latter half of the file and covers long-form property documentation plus many `nmcli`/`nmtui` CLI and TUI strings.

**Important symbols/configuration observed**
- Standard PO structure: `#: source-ref`, `msgid`, `msgstr`.
- `#, fuzzy` markers appear frequently, indicating tentative/outdated translations.
- `msgstr ""` appears for many entries, meaning untranslated strings (fallback to source language at runtime).
- Obsolete entries are present with `#~`, showing historical strings retained for translator context.
- Source-reference coverage is broad: `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`.

**Dependencies**
- Depends on GNU gettext PO/MO pipeline and NetworkManager i18n loading.
- Tightly coupled to upstream message IDs from NetworkManager source; any `msgid` change invalidates prior translation match.
- Large blocks come from command help/man-style strings (`nmcli connection/device/general/...`) and settings descriptions.

**Integration role**
- Provides Esperanto localization for:
- Network setting/property docs (VPN, VXLAN, WireGuard, Wi‑Fi security, MAC randomization, routing, hostname policy).
- Interactive `nmcli` editor prompts, errors, warnings, and command usage text.
- `nmtui` labels/buttons/forms (connection edit, Wi‑Fi, bridge/bond/team, IP config, hostname, WireGuard peer UI).

**Risks**
- High untranslated surface in this chunk can yield mixed-language UX.
- `fuzzy` entries can ship stale or semantically wrong text if not reviewed.
- Networking/security terminology is dense; mistranslation can cause misconfiguration (WEP/WPA/PMF/FILS/WireGuard route behavior).
- Consistency risk across interfaces (`nmcli` vs `nmtui`) due to repeated terms with variant translations.

**Study notes**
- Prioritize reviewing untranslated and `fuzzy` entries in high-impact flows: connection activation, Wi‑Fi onboarding, VPN/WireGuard, destructive actions.
- Validate long usage/help blocks carefully; formatting/newlines and placeholders (`%s`, `%d`, plural forms) must remain exact.
- Keep an eye on deprecated text and legacy protocols (WiMAX, WEP, LEAP) to avoid spending effort on low-value strings unless required by scope.
