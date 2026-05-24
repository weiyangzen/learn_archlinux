# Research: sources/gaming/wine/po/bg.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/bg.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/bg.po/chunk-7b6a50944a9d-00001-of-00002_research.md` |
| 2 | 262144-464628 | `Docs/researches/chunks/sources/gaming/wine/po/bg.po/chunk-7b6a50944a9d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7b6a50944a9d-00001-of-00002`

## `sources/gaming/wine/po/bg.po` (chunk 1/2)

**Purpose**
- Bulgarian (`bg`) gettext catalog for Wine UI/resources.
- Maps English source strings (`msgid`) from many Wine `.rc`, `.mc`, and related resource files into localized `msgstr`.

**Important symbols/configuration**
- PO header defines language metadata and encoding (`UTF-8`, `8bit`), project (`Wine`), and translation team info.
- Standard PO units: source refs (`#:`), `msgid`, `msgstr`.
- Quality/state markers present:
  - `#, fuzzy` (needs review; potentially outdated/inexact translation).
  - `#| msgid` previous source text hints for changed strings.
  - `msgctxt` for disambiguation (e.g., hotkey/object-state/time-unit contexts).
- Many keyboard accelerators are encoded with `&` and must remain coherent in translation.
- Format placeholders appear in multiple styles and must be preserved exactly:
  - C-style (`%s`, `%d`)
  - Windows format (`%1!s!`, `%2!lu!`)
  - Bracketed MSI tokens (`[1]`, `[Date]`, etc.).
- Multi-line strings include escaped newlines and embedded links/HTML.

**Dependencies and integration role**
- Consumed by Wine localization/i18n pipeline (gettext-like catalog usage for resource strings).
- Integrates with many Wine subsystems shown by references in this chunk: `shell32`, `comdlg32`, `cryptui/crypt32`, `msi`, `kernelbase` error messages, `inetcpl`, `joy.cpl`, `tzres`, etc.
- If `msgstr` is empty or invalid, runtime UI generally falls back to English source text.

**Risks observed in this chunk**
- Large number of untranslated entries (`msgstr ""`) in major UI paths.
- Numerous `fuzzy` entries increase risk of semantic drift.
- High placeholder/accelerator breakage risk if translators alter token structure.
- Context-sensitive terms may be mistranslated without respecting `msgctxt`.
- Some legacy/duplicated or mixed-quality strings suggest potential inconsistency across dialogs.
- Chunk ends mid-file, so completeness/consistency cannot be assessed yet.

**Study notes**
- Prioritize QA on: placeholders, accelerator uniqueness, `fuzzy` cleanup, and security/installer/error-path strings.
- Validate high-impact flows first: shell dialogs, installer (`msi`), certificate UI, and system error text.
- For later pass: run PO lint/check tools (format-specifier and accelerator checks) once full file is available.

### Chunk 2: `chunk-7b6a50944a9d-00002-of-00002`

## CHUNK Notes — `sources/gaming/wine/po/bg.po` (chunk-7b6a50944a9d-00002-of-00002)

**Purpose**
- This chunk is a Bulgarian (`bg`) gettext catalog segment for Wine UI/resources, mapping English `msgid` strings to localized `msgstr` values.
- It covers many subsystems: timezone display names (`dlls/tzres`), security/network dialogs (`urlmon`, `wininet`), scripting/runtime errors (`vbscript`), shell tools (`cmd`, `reg`, `regedit`, `xcopy`, etc.), and GUI apps (Notepad, Task Manager, Winecfg, Winefile, Wordpad, etc.).

**Important symbols/configuration**
- Core PO fields used here: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), and quality marker `#, fuzzy`.
- `msgctxt` is used for disambiguation and constraints, e.g. `"maximum 31 characters"` (timezone labels) and key contexts like `"Yes key"`, `"No key"`, `"All key"`, accelerator contexts.
- Many entries preserve format placeholders (`%1`, `%1!u!`, `%08x`, `%s`, `\n`) that must remain structurally intact in translation.
- A large number of entries in this chunk are untranslated (`msgstr ""`) or still fuzzy, indicating incomplete localization status.

**Dependencies**
- Depends on string extraction from many Wine resource/message files (`*.rc`, `*.mc`) across `dlls/` and `programs/`.
- Depends on runtime/resource loaders honoring context and accelerator mappings; translated text must stay compatible with caller formatting and UI constraints.

**Integration role**
- Serves as a central localization layer for Bulgarian across Wine components, affecting both GUI menus/dialogs and CLI help/error output.
- Timezone naming blocks suggest integration with timezone resource presentation where max-length constraints are critical.

**Risks**
- Untranslated/fuzzy entries can cause mixed-language UX.
- Placeholder/escape corruption risk in long help and error strings (`cmd`, `reg`, `xcopy`, etc.) can break runtime formatting.
- Accelerator/key context mismatches can create shortcut conflicts or wrong prompt keys.
- Length-limited contexts (e.g., timezone names) risk truncation/overflow if translated too literally.

**Study notes**
- Prioritize review of high-impact operational text: security prompts, registry/cmd help/errors, and destructive confirmations.
- Validate all fuzzy entries and empty `msgstr` in this chunk.
- Run localization QA checks for placeholder parity and accelerator uniqueness.
- File under analysis: [bg.po](/home/sansha/Github/learn_archlinux/sources/gaming/wine/po/bg.po).
