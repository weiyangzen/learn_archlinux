### `sources/gaming/wine/po/zh_TW.po` (Chunk `00002/00003`)
**Purpose**
- Traditional Chinese (`zh_TW`) localization catalog for Wine UI/resource strings.
- This chunk heavily covers shell/UI dialogs, CLI help/errors, time zones, and subsystem diagnostics.

**Important symbols/configuration seen**
- PO primitives: `msgid`, `msgstr`, `msgctxt`, source refs (`#: dlls/...`, `programs/...`).
- Translation state markers: multiple `#, fuzzy` entries and some empty `msgstr ""` (untranslated/incomplete).
- Format-sensitive tokens that must be preserved exactly:
  - printf-style/placeholders: `%s`, `%d`, `%1!u!`, `%1!x!`, etc.
  - Escape/layout: `\n`, `\t`, quoted multiline strings.
  - Access-key markers: `&` in menu labels (accelerators).
- Context-dependent duplicates (same English string, different `msgctxt`) are present.

**Dependencies**
- Upstream Wine resource/message files (`*.rc`, `*.mc`) across many modules (`shell32`, `urlmon`, `wininet`, `winmm`, `regedit`, `taskmgr`, `winecfg`, etc.).
- GNU gettext PO workflow and Wine localization build/merge pipeline.
- Runtime consumers: GUI menus/dialogs, command help text, error reporting, and timezone display names.

**Integration role**
- Provides locale text for broad cross-module UX:
  - Desktop/shell actions, file dialogs, recycle/trash prompts.
  - Networking/security warnings, certificate messages.
  - CLI help for `cmd`, `reg`, `start`, `taskkill`, `tasklist`, etc.
  - Config/admin tools (`winecfg`, `regedit`, `taskmgr`, `winedbg`).
  - Timezone labels/descriptions (`tzres`) for system settings and apps.

**Risks / quality concerns in this chunk**
- `fuzzy` and empty translations can surface mixed-language UI or incorrect wording.
- Placeholder/escape corruption risk is high in long technical/help strings.
- Accelerator collisions or misplaced `&` can break keyboard navigation consistency.
- Terminology drift across modules (e.g., “registry/登錄”, “console/主控臺”, “process/處理程序”).
- Chunk boundary truncation is visible (starts/ends mid-entry), so local verification needs full-file pass.

**Study notes**
- Prioritize QA on:
  1. `fuzzy` + empty `msgstr`.
  2. Placeholder parity (`msgid` vs `msgstr`) and newline/tab fidelity.
  3. Accelerator uniqueness per menu/dialog.
  4. High-impact operational text (delete/overwrite/security prompts, command syntax/help).
- For timezone blocks, consistency and current geopolitical naming conventions should be reviewed, but only with full-file context.
