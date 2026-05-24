# Research: sources/gaming/wine/po/he.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/he.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/he.po/chunk-1115dd64c1f4-00001-of-00002_research.md` |
| 2 | 262144-516343 | `Docs/researches/chunks/sources/gaming/wine/po/he.po/chunk-1115dd64c1f4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1115dd64c1f4-00001-of-00002`

## `sources/gaming/wine/po/he.po` (Chunk 1 of 2, bytes 0–262144)

**Purpose**
- Hebrew (`Language: he`) gettext catalog for Wine UI/resources.
- Maps English source strings (`msgid`) to Hebrew translations (`msgstr`) used across Wine DLL/program resource dialogs, menus, errors, and wizards.

**Important Symbols / Configuration**
- PO header metadata: project identity, translator/team, encoding (`UTF-8`), generator (`Virtaal`).
- Translation units include:
  - Source references via `#:` to `.rc/.mc` files (e.g., `dlls/...`, `programs/...`).
  - Flags like `#, fuzzy` (needs review).
  - Context keys via `msgctxt` (disambiguates identical English strings by UI context).
- Many format/placeholder patterns must be preserved exactly: `%s`, `%d`, `%1!u!`, `%1!d!`, etc.
- Windows accelerator markers (`&`) appear throughout and are part of keyboard shortcut behavior.

**Dependencies**
- Consumed by Wine localization build/runtime tooling (gettext PO processing).
- Coupled to upstream resource/message sources referenced in comments (`.rc`, `.mc`); msgids must match those sources.
- Depends on Hebrew-capable rendering/input handling in target UI components.

**Integration Role**
- Acts as a cross-module localization layer for many subsystems (shell, comdlg32, cryptui, msi, winerror, etc.).
- Critical for user-facing consistency in dialogs, warnings, installer flows, accessibility labels, and control panel pages.

**Risks / Quality Concerns Seen in This Chunk**
- Numerous untranslated entries (`msgstr ""`) and many `fuzzy` entries indicate incomplete or potentially stale translations.
- High risk of runtime formatting bugs if placeholders/ordering differ from `msgid`.
- Accelerator collisions or broken shortcuts possible if `&` placement conflicts in Hebrew strings.
- Potential terminology inconsistency due to age and mixed completion state.
- This is only chunk 1/2, so completeness/consistency must be validated against chunk 2 before conclusions.

**Study Notes**
- Run `msgfmt --check` (or equivalent) to catch placeholder and syntax issues.
- Track counts of `fuzzy` and empty `msgstr` for completion metrics.
- Prioritize QA on high-impact domains in this chunk: `shell32`, `comdlg32`, `cryptui`, `msi`, and `kernelbase/winerror` strings.
- Verify mnemonic uniqueness and RTL display behavior in key dialogs.

### Chunk 2: `chunk-1115dd64c1f4-00002-of-00002`

## `sources/gaming/wine/po/he.po` (chunk `chunk-1115dd64c1f4-00002-of-00002`)

- **Purpose:** Hebrew (`he`) localization catalog for Wine UI/resources, mapping English `msgid` strings to Hebrew `msgstr` across many DLL/program resource files.
- **What this chunk contains:** Large mid/late catalog segment covering:
  - Shell/UI basics (`user32`, `shell32`, `shlwapi`)
  - Time zone display names/descriptions (`tzres`)
  - Security/network prompts (`urlmon`, `wininet`, `winineterror`)
  - Scripting/runtime errors (`vbscript`)
  - Multimedia/system errors (`winmm`, `wldap32`)
  - CLI tool help/errors (`cmd`, `reg`, `regedit`, `xcopy`, `taskkill`, etc.)
  - App UIs (`notepad`, `wordpad`, `taskmgr`, `winecfg`, `winefile`, `oleview`, etc.)
- **Important symbols/configuration patterns:**
  - `msgid` / `msgstr` pairs (core translation mapping).
  - `#, fuzzy` markers indicate provisional/needs-review translations.
  - `msgctxt` used for disambiguation (e.g., time-unit suffixes, accelerator contexts, max-length hints).
  - Source anchors `#:` point to originating `.rc`/`.mc` resource lines.
  - Format placeholders (`%1`, `%1!u!`, `%08x`, `%s`, `%ld`) and control sequences (`\n`, `\t`) must stay semantically aligned.
- **Dependencies:** Tight coupling to Wine resource/message definitions in referenced files (`dlls/*/*.rc`, `programs/*/*.rc`, `.mc`). Any upstream string or placeholder change requires catalog updates.
- **Integration role:** This file is part of Wine i18n build/runtime lookup; it provides Hebrew UI text for dialogs, menus, errors, and command help. Incomplete entries fall back to English.
- **Risks observed in this chunk:**
  - High volume of `fuzzy` and empty `msgstr` entries, especially in `tzres` and newer command/help text.
  - Placeholder/length risk: some translations still mirror older specifiers (`%ld` vs `%d`) or may exceed UI constraints (notably `"maximum 31 characters"` contexts).
  - Accelerator/key conflicts risk (`&` markers, shortcut letters) in dense menu sets.
  - Terminology inconsistency risk across duplicated domains (registry/task manager/cmd verbs).
- **Study notes / follow-up:**
  - Run validation focusing on placeholder parity and escaped-sequence correctness.
  - Prioritize de-fuzzying high-frequency UI paths (`cmd`, `reg*`, `taskmgr`, `notepad`, `winecfg`).
  - Check bidi/RTL rendering and mnemonic behavior for Hebrew strings in dialogs/menus.
  - Cross-check time zone entries for truncation under 31-char constraints and consistency between Standard/Daylight naming.
