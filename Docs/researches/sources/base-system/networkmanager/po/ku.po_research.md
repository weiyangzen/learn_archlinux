# Research: sources/base-system/networkmanager/po/ku.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/ku.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ku.po/chunk-198bcb0f5778-00001-of-00002_research.md` |
| 2 | 262144-390113 | `Docs/researches/chunks/sources/base-system/networkmanager/po/ku.po/chunk-198bcb0f5778-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-198bcb0f5778-00001-of-00002`

## `sources/base-system/networkmanager/po/ku.po` (chunk 1/2)

### Purpose
Kurdish (`ku`) gettext catalog for NetworkManager UI/CLI/policy strings.  
This file maps English `msgid` strings to Kurdish `msgstr` translations used across daemon messages, `nmcli`, `nmtui`, libnm validation errors, and PolicyKit action prompts.

### Important symbols/config
- PO header metadata:
  - `Language: ku`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2007-01-02` (very old)
  - global `#, fuzzy` marker appears early.
- gettext control markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - `#, c-format` and `%s/%d/%u` placeholders require format-safe translations.
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`) disambiguates same `msgid` in different contexts.
- Source references (`#:`) point to many modules (`src/core/*`, `libnm-*`, `nmcli`, `nmtui`, policy files), showing broad string coverage.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and PO loading at runtime.
- NetworkManager components that emit these strings (core daemon, client libs, CLI/TUI, VPN helpers, crypto, settings validators).
- PolicyKit policy XML templates for authorization prompt text.

### Integration role
- Runtime localization layer for user-facing diagnostics and prompts.
- Centralizes translation for:
  - connection/device type names,
  - validation/parse errors,
  - auth/secret prompts,
  - policy permission descriptions,
  - network state/reason messages.

### Risks observed in this chunk
- High staleness risk: 2007 revision date versus 2022 POT base.
- Many empty `msgstr ""` entries -> likely fallback to English.
- Many `fuzzy` entries -> potentially incorrect semantics.
- Format-string risk in translated `c-format` entries (placeholder mismatch can break output or cause runtime warnings).
- Critical operational/security prompts (policy/auth/errors) may be untranslated or ambiguous for Kurdish users.

### Study notes
- Treat this as a **partially maintained locale** pending full refresh.
- Priority QA targets:
  - all `c-format` + `msgctxt` entries,
  - policy/action messages,
  - authentication and secret prompts.
- Useful checks (next step):
  - `msgfmt --check --statistics po/ku.po`
  - `msgattrib --only-fuzzy po/ku.po`
  - `msgmerge` against current POT to reduce stale/fuzzy drift.

### Chunk 2: `chunk-198bcb0f5778-00002-of-00002`

## `sources/base-system/networkmanager/po/ku.po` (chunk `198bcb0f5778-00002-of-00002`)

### Purpose
Kurdish (`ku`) gettext catalog for NetworkManager. This chunk is mostly translation units for:
- Setting/property documentation text (from `settings-docs.h.in`)
- `nm-online`, `nmcli`, and `nmtui` CLI/TUI prompts, help, errors, and status strings

### Important symbols/configuration
- Standard PO fields: `msgid`, `msgstr`, source refs (`#:`), flags like `#, fuzzy`
- Many `msgstr` entries are empty, meaning untranslated in this locale chunk
- Pluralized entries exist (`msgid_plural` with `msgstr[0]`, `msgstr[1]`)
- Obsolete historical entries are present at end (`#~ ...`)
- Source-reference density is high for:
  - `src/libnmc-setting/settings-docs.h.in` (network setting semantics: MAC handling, WireGuard routing/fwmark, Wi-Fi security, WEP/WPA/PMF/FILS, WPAN, hostname priority)
  - `src/nmcli/*.c` (command grammar, usage text, runtime errors)
  - `src/nmtui/*.c` (interactive labels/actions)

### Dependencies
- Depends on gettext/i18n pipeline and extracted strings from C sources
- Runtime consumers are NetworkManager frontends (`nmcli`, `nmtui`, `nm-online`) and libnmc setting docs
- Semantic correctness depends on upstream msgids staying in sync with source behavior

### Integration role
This file localizes user-facing operational text across:
- Command discovery (`Usage: ...`)
- Error handling and diagnostics
- Connection/device editing workflows
- Advanced network feature descriptions surfaced in tools/docs

It is effectively the Kurdish UX layer for core NetworkManager tooling.

### Risks
- Large untranslated surface (`msgstr ""`) causes mixed-language UX (fallback to English)
- `fuzzy` entries may be stale or semantically drifted
- Security-sensitive/help-critical strings (Wi-Fi auth, key formats, routing behavior) can confuse users if untranslated or outdated
- Empty plural forms may degrade grammatical output where pluralization is required

### Study notes
- Treat this as localization data, not logic; behavior lives in referenced C files
- Prioritize translation of high-impact clusters first: activation errors, `nmcli connection/device` usage, Wi-Fi credential prompts
- Review fuzzy + obsolete blocks to separate active debt from historical noise
- If auditing quality, cross-check this locale against current POT for coverage and stale msgids
