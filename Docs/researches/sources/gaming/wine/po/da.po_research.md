# Research: sources/gaming/wine/po/da.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/da.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/da.po/chunk-7797d3e1b46a-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/po/da.po/chunk-7797d3e1b46a-00002-of-00003_research.md` |
| 3 | 524288-558362 | `Docs/researches/chunks/sources/gaming/wine/po/da.po/chunk-7797d3e1b46a-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7797d3e1b46a-00001-of-00003`

## CHUNK Notes: `sources/gaming/wine/po/da.po` (bytes 0–262144)

### Purpose
This chunk is the Danish (`da`) gettext catalog for Wine UI/resources. It maps English `msgid` strings to Danish `msgstr` used across many Wine DLL/program dialogs, wizards, errors, and control panels.

### Important Symbols / Configuration
- **PO header metadata**: language, encoding (`UTF-8`), revision date, translator/team fields.
- **Core PO constructs**:
  - `msgid` / `msgstr`
  - `#, fuzzy` markers (translation needs review)
  - `msgctxt` for context-disambiguated strings
  - source refs (`#: dlls/...rc`, `programs/...rc`, `.mc`, `.ver`)
- **Format-sensitive placeholders** heavily used:
  - C-style: `%s`, `%d`
  - Message-format style: `%1!u!`, `%2!d!`, etc.
- **UI accelerator markers** (`&`) appear throughout and must remain valid per locale.
- **Multiline strings** and escaped newlines are common in wizard/help/error text.

### Dependencies
- Depends on Wine’s localization/i18n pipeline (gettext PO handling).
- Coupled to resource/message sources across modules (`.rc`, `.mc`) such as:
  - `appwiz.cpl`, `comdlg32`, `cryptui`, `inetcpl`, `kernelbase/winerror.mc`, `msi`, `ole*`, etc.
- Runtime dependency: correct format substitution by calling code for all placeholders.

### Integration Role
- Provides Danish localization for broad Wine surface area:
  - common dialogs (`Open`, `Save As`, `Print`, `Find/Replace`)
  - installers (Gecko/Mono/MSI)
  - certificates/crypto flows
  - networking/auth prompts
  - extensive system error messages (`winerror.mc`)
  - controller/input, media, OLE/COM, printing/paper sizes, etc.
- If entries are missing/invalid, UI typically falls back to English or shows degraded strings.

### Risks / Quality Concerns
- **Fuzzy/untranslated entries** present (including some empty `msgstr`), causing mixed-language UX.
- **Placeholder integrity risk**: mistranslating `%...` tokens can break runtime formatting.
- **Accelerator conflicts** (`&`) may create duplicate hotkeys in dialogs.
- **Terminology consistency** varies (some awkward/legacy Danish phrasing).
- **Chunk is partial** and ends mid-entry (`dlls/oledlg/oledlg.rc:42`), so completeness cannot be judged from this slice alone.

### Study Notes
- Prioritize review of:
  - `#, fuzzy` entries
  - empty `msgstr`
  - strings with `%1!…!`/`%s` placeholders
  - high-visibility dialogs (`comdlg32`, `msi`, `cryptui`, `inetcpl`).
- Verify context-specific duplicates (`msgctxt`) and accelerator uniqueness after edits.
- Treat this as a localization data file, not executable logic; correctness is semantic/format-level, not algorithmic.

### Chunk 2: `chunk-7797d3e1b46a-00002-of-00003`

## `sources/gaming/wine/po/da.po` (chunk `chunk-7797d3e1b46a-00002-of-00003`)

- **Purpose**: Danish localization catalog for Wine UI/resources. This chunk covers translations for many modules (`shell32`, `cmd`, `regedit`, `taskmgr`, `urlmon`, `wininet`, `winmm`, `notepad`, etc.), mostly UI labels, dialog text, help/usage text, and error messages.
- **Important symbols/config**:
  - PO structures: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), flags (`#, fuzzy`).
  - Format tokens and placeholders must stay exact: `%s`, `%d`, `%1`, `%1!u!`, `%1!04x!`, `\n`, `\t`.
  - UI accelerator markers are embedded in strings (`&File`, `\tCtrl+...`) and must remain unique/valid per menu/dialog.
  - Some entries are untranslated (`msgstr ""`) or marked `fuzzy`, indicating incomplete/needs-review state.
- **Dependencies**:
  - Upstream Wine resource files (`*.rc`, `*.mc`) referenced in comments.
  - Gettext/PO toolchain behavior (merge/update/compile checks).
  - Runtime locale selection and Wine resource loading determine whether these strings appear in Danish or fallback language.
- **Integration role**:
  - Cross-cutting localization layer used by many binaries and DLL UIs.
  - Includes critical interaction text (delete confirmations, security prompts, registry tools, command help), so translation quality directly affects usability and safety.
- **Risks**:
  - `fuzzy` entries may be outdated vs current source semantics.
  - Placeholder or escape mismatches can cause runtime formatting errors or broken text.
  - Accelerator collisions (`&`) can degrade keyboard navigation.
  - Security/confirmation dialogs with weak or inaccurate wording can increase user-error risk.
  - This chunk begins/ends mid-stream (partial file view), so entry continuity and global metadata cannot be validated here.
- **Study notes**:
  - Prioritize review of `fuzzy` + empty `msgstr` lines first.
  - Run format validation checks for `%`/`!` specifiers and escapes.
  - Compare long command-help blocks (`cmd`, `reg`, `regedit`, `start`) against source for drift.
  - Verify consistency of key terms (e.g., registry, process/task, file/folder) across modules in the full file.

### Chunk 3: `chunk-7797d3e1b46a-00003-of-00003`

### `sources/gaming/wine/po/da.po` (chunk `00003/00003`)

- **Purpose**
  - Danish localization entries for multiple Wine program resource files (`winecfg`, `winedbg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, `xcopy`, etc.).
  - This chunk is the tail section of the PO file and focuses on UI/menu text, error messages, and long help text.

- **Important symbols/configuration**
  - PO primitives: `msgid` (source), `msgstr` (Danish translation), source refs via `#:` to `programs/*/*.rc`.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - `msgctxt` disambiguates context-sensitive strings (for example accelerator keys, drive letter labels).
  - Formatting tokens appear and must be preserved exactly: `%s`, `%1!d!`, escape sequences (`\n`, `\t`), markup (`<a href=...>`), mnemonic markers (`&`).

- **Dependencies**
  - Depends on gettext-style tooling and Wine’s resource/localization pipeline.
  - Coupled to exact upstream resource strings in `.rc` files; string changes upstream can invalidate translations or mark them fuzzy.
  - Runtime behavior depends on locale selection (`da`) and message catalog loading.

- **Integration role**
  - Provides end-user Danish text for many built-in Wine utilities; directly affects UX quality and clarity in config dialogs, file manager menus, debugger crash UI, and command-line tool help.
  - Acts as a cross-component localization layer; one PO file contributes to many executables.

- **Risks observed in this chunk**
  - Several **untranslated** entries (`msgstr ""`) and many **fuzzy** entries indicate incomplete/stale localization.
  - Some fuzzy mappings are clearly wrong semantically (example pattern: unrelated prior translation reused).
  - Potential drift in long option/help text: `XCOPY` source adds `/K` semantics while translation block appears older and may omit new option details.
  - Mnemonic collisions or broken shortcuts possible due to `&` placement changes.
  - Placeholder/escape mismatch risk in edited strings (especially multi-line prompts and `%...` tokens).

- **Study notes**
  - Prioritize resolving fuzzy/empty entries in high-visibility flows (`winecfg`, `winedbg`, `wordpad`, `xcopy` help).
  - Validate with strict checks (`msgfmt --check` and placeholder consistency review).
  - Perform UI/CLI smoke pass in Danish locale to verify accelerators, line breaks, and long-help readability.
