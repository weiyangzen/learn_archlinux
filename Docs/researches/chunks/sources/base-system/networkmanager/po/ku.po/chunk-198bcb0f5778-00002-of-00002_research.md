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
