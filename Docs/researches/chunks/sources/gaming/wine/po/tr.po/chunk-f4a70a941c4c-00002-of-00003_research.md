### `sources/gaming/wine/po/tr.po` (Chunk 2/3) — Research Notes

**Purpose**
- Turkish (`tr`) localization catalog for Wine UI/runtime strings.
- This chunk is heavily focused on shell/UI text, command-line help, diagnostics, and timezone labels across many Wine DLLs/programs.

**Important symbols / configuration patterns**
- Standard gettext fields: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), and `#, fuzzy`.
- Context-sensitive keys are used to disambiguate identical English strings:
  - Units (`msgctxt "unit: pixels"`, `"unit: dots/inch"`, etc.).
  - Length constraints (e.g., `msgctxt "maximum 31 characters"` for timezone names).
- Format tokens must be preserved exactly:
  - printf style (`%s`, `%d`, `%u`)
  - Wine/Windows format style (`%1`, `%1!u!`, `%1!04x!`, etc.)
- UI accelerator syntax appears throughout (`&File`, `\tCtrl+...`), which affects menu hotkeys.
- Multi-line help/error payloads are encoded with `\n` and long wrapped strings.

**Dependencies / linkage**
- Strings reference many source resources: `dlls/*/*.rc`, `*.mc`, and `programs/*/*.rc`.
- Major consumers in this chunk include: `shell32`, `shdoclc`, `urlmon`, `wininet`, `winmm`, `vbscript`, `cmd`, `reg`, `regedit`, `taskmgr`, `notepad`, `oleview`, `progman`, etc.
- This file is downstream of those resource definitions; source changes in `.rc/.mc` drive new/changed translation entries.

**Integration role**
- Central Turkish language surface for Wine desktop UX and CLI parity with Windows-like tools.
- Covers:
  - Core shell dialogs/menus (delete/overwrite/run/browse/control panel).
  - Security/certificate and internet zone messaging.
  - Extensive built-in command help (`cmd`, `reg`, `regedit`, etc.).
  - Task/process management UI text and warnings.
  - Timezone display names/descriptions.

**Observed risks in this chunk**
- Many `fuzzy` entries and some empty `msgstr` indicate incomplete or stale translations.
- Several translations appear semantically wrong or inconsistent (example patterns: mistranslated place names, mixed-language terms, odd terminology drift).
- Some punctuation/format fidelity issues are visible in timezone descriptions (e.g., missing opening parenthesis in some localized strings).
- Placeholder and accelerator correctness is high-risk:
  - Any mismatch in `%...` tokens can break runtime formatting.
  - Poor `&` placement can cause shortcut conflicts or unusable menu mnemonics.
- Quality variability is high because this chunk spans legacy and newly added strings together.

**Study notes**
- Prioritize review of:
  - `#, fuzzy` and blank `msgstr` entries first.
  - All strings with `%` placeholders and escaped sequences.
  - Timezone/location names for geographic correctness and punctuation integrity.
  - Menu accelerator collisions in dense UI sections (`shell32`, `notepad`, `taskmgr`, `regedit`).
- This chunk suggests ongoing upstream string churn; translation maintenance likely needs periodic sync passes rather than one-time cleanup.
