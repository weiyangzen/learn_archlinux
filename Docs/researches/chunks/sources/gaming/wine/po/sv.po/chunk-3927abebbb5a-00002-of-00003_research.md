## `sources/gaming/wine/po/sv.po` (chunk 2/3: bytes 262144–524288)

**Purpose**
- Swedish gettext catalog for Wine UI/resources, mapping English `msgid` strings to Swedish `msgstr`.
- This chunk is broad, covering many modules (`shell32`, `shdoclc`, `urlmon`, `wininet`, `winmm`, `cmd`, `reg`, `regedit`, `taskmgr`, `winecfg`, etc.), so it is a central localization surface for system dialogs, CLI help, errors, and menus.

**Important symbols/configuration**
- Core PO constructs: `msgid`, `msgstr`, `msgctxt`, `#, fuzzy`, and source refs (`#: dlls/...rc`).
- Context-sensitive keys exist (`msgctxt "recycle bin"`, `"display name"`, `"maximum 31 characters"`), which prevent collisions for identical English strings.
- Many format placeholders must be preserved exactly: `%1`, `%2`, `%s`, `%d`, `%1!u!`, `%1!x!`, `\n`, `\t`.
- UI accelerator markers (`&`) are pervasive and semantically important for menu shortcuts.
- Several entries are still untranslated (`msgstr ""`) or marked `fuzzy`, especially timezone names/descriptions and newer command/help text.

**Dependencies**
- Consumed by Wine’s i18n/resource pipeline for `.rc`/`.mc` sources referenced in comments.
- Runtime dependency on gettext-style lookup behavior and module resource IDs from the cited DLL/program resource files.
- Tied to upstream string evolution in those source resource files; fuzzy markers indicate drift.

**Integration role**
- Provides localized UX consistency across core Wine subsystems: shell/file dialogs, networking/security warnings, multimedia errors, command-line tool help, registry tools, task manager, and configuration UI.
- Acts as a shared translation layer across both GUI and CLI components, not app-specific only.

**Risks**
- `fuzzy` entries may be semantically stale after upstream source changes (notably command options and timezone labels).
- Empty `msgstr` entries likely fall back to English, producing mixed-language UX.
- Placeholder or escape mismatch can break formatting or runtime message rendering.
- Accelerator (`&`) conflicts/duplicates can create unusable or conflicting keyboard shortcuts in translated menus.
- Long technical/help strings are high-risk for truncation or mistranslation of flags/syntax.

**Study notes**
- Prioritize review of:
  1. `#, fuzzy` entries in operational/help text (`cmd`, `start`, `reg`, `task*`) where behavior documentation changed.
  2. Security and certificate dialogs (`urlmon`, `wininet`) for correctness and user safety.
  3. Placeholder-heavy diagnostics (`winmm`, `regedit`, `taskkill`) for strict token integrity.
  4. Timezone block (`tzres`) where many names/descriptions remain fuzzy/untranslated and context-limited (`maximum 31 characters`).
