# Research: sources/base-system/networkmanager/po/be@latin.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/be@latin.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/be@latin.po/chunk-e8597a8a02af-00001-of-00002_research.md` |
| 2 | 262144-379118 | `Docs/researches/chunks/sources/base-system/networkmanager/po/be@latin.po/chunk-e8597a8a02af-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e8597a8a02af-00001-of-00002`

## CHUNK Research Notes — `sources/base-system/networkmanager/po/be@latin.po` (bytes 0–262144)

### Purpose
- Belarusian (Latin script, `be@latin`) gettext catalog for NetworkManager.
- Maps English `msgid` strings from many NetworkManager components to localized `msgstr`.
- In this chunk, most entries are untranslated (`msgstr ""`), so it mostly reflects source strings and feature surface.

### Important symbols / configuration
- PO header fields define localization behavior:
  - `Language: be@latin`
  - `Plural-Forms: nplurals=3; ...` (critical for plural selection logic)
  - metadata (`Project-Id-Version`, `POT-Creation-Date`, translator/team info).
- Gettext mechanics present:
  - `msgid` / `msgstr`
  - `msgctxt` (contextual disambiguation, e.g., connection-id fallback)
  - flags like `c-format` (format placeholders must remain valid), `fuzzy` (possibly outdated translation).
- Source references (`#:`) point to many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/nmcli/*`, `src/nmtui/*`, policy files), giving a broad index of where strings originate.
- Large embedded documentation strings from `settings-docs.h.in` expose supported connection properties and semantics.

### Dependencies
- GNU gettext toolchain and PO compilation (likely to MO at build/install time).
- NetworkManager runtime i18n hooks in daemon, `nmcli`, `nmtui`, client libs, and polkit policy descriptions.
- Tight coupling to source string stability: changed `msgid` invalidates previous translations.

### Integration role
- User-facing text layer for:
  - Polkit authorization prompts.
  - Device/connection type names.
  - Validation and error messages across settings parsing/verification.
  - CLI/TUI prompts and help text.
  - Long-form property documentation surfaced by tooling.
- Also useful as a cross-module inventory of features (WireGuard, OVS, SR-IOV, MACsec, routing rules, etc.).

### Risks
- High untranslated volume in this chunk means fallback to English likely.
- `fuzzy` entries risk stale or incorrect meanings.
- `c-format` strings are sensitive: placeholder mismatch can break output or crash formatting paths.
- Security/ops implications: mistranslated auth/policy/error messages can mislead users during sensitive actions.

### Study notes
- Treat this file as both localization artifact and feature map.
- For behavior analysis, follow `#:` references back to C sources where validation rules/messages originate.
- Pay extra attention to:
  - Plural handling correctness.
  - Format-string integrity.
  - Policy and auth-related message quality.
- This is a partial chunk; continuation likely includes remaining settings-docs strings and additional entries.

### Chunk 2: `chunk-e8597a8a02af-00002-of-00002`

## `sources/base-system/networkmanager/po/be@latin.po` (CHUNK `262144-379118`, partial tail)

**Purpose**
- Belarusian (Latin script) gettext catalog content for NetworkManager user-facing text.
- This chunk is mostly extracted `msgid` entries from `nmcli`, `nmtui`, `nm-online`, and settings documentation strings, with `msgstr` largely empty in this slice.

**Important symbols / configuration visible in this chunk**
- Wi-Fi/security/property docs reference many NM enums and settings names in translatable help text, e.g. `NM_TERNARY_*`, `NM_SETTING_WIRELESS_*`, `NM_SETTING_MAC_RANDOMIZATION_*`, `wep-key-type`, `wpa-psk`, `sae`, `pmf`, `fils`.
- CLI contract text for `nmcli` subcommands is present in detail (`connection`, `device`, `general`, `networking`, `radio`, `agent`) including usage grammar and option semantics.
- Gettext features visible: `msgctxt`, plural forms (`msgid_plural` + `msgstr[n]`), `#, fuzzy` markers, and obsolete entries (`#~`).

**Dependencies**
- String sources are linked via `#:` references to C and header templates such as `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`.
- Depends on gettext/msgfmt pipeline and locale loading at runtime for `be@latin`.

**Integration role**
- Provides localization layer for NetworkManager CLI/TUI and settings descriptions.
- Directly affects operator UX: command discoverability, error interpretation, and security/network setting comprehension.

**Risks**
- Many untranslated `msgstr ""` entries in this chunk imply fallback to English, reducing locale completeness.
- `fuzzy` entries can ship stale/incorrect translations if not reviewed.
- Long formatted strings with `%s`, `%d`, `\n`, quoted tokens, and command syntax are high-risk for placeholder/order breakage.
- Obsolete (`#~`) messages can confuse maintenance if not periodically cleaned.
- Source typos (for example “writting”) may be intentionally preserved for msgid stability and should not be “fixed” in translation blindly.

**Study notes**
- Treat this as a partial view: starts mid-string and lacks file header/plural-rule context in this chunk.
- Prioritize review of high-impact strings first: activation failures, argument validation errors, and security/auth prompts.
- Validate placeholder fidelity and command-token exactness (`--flags`, `<ID>`, `nmcli` verbs) before linguistic polishing.
