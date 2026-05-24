# Research: sources/gaming/wine/po/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/zh_CN.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/zh_CN.po/chunk-67e95b761505-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/po/zh_CN.po/chunk-67e95b761505-00002-of-00003_research.md` |
| 3 | 524288-537542 | `Docs/researches/chunks/sources/gaming/wine/po/zh_CN.po/chunk-67e95b761505-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-67e95b761505-00001-of-00003`

## `sources/gaming/wine/po/zh_CN.po` (chunk 1/3, bytes 0-262144)

**Purpose**
- Chinese (Simplified, `zh_CN`) localization catalog for Wine UI/resources.
- Maps English source strings (`msgid`) to translated output (`msgstr`) used across many Wine DLL/program resource files.

**Important symbols/configuration**
- PO header metadata is present: `Project-Id-Version: Wine`, `Language: zh_CN`, `PO-Revision-Date: 2025-12-13`, `X-Generator: Poedit 3.8`.
- `Plural-Forms: nplurals=1; plural=0;` indicates Chinese has one plural form.
- Uses standard gettext fields: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), and flags like `#, fuzzy`.
- Many strings include:
  - Win32 format placeholders (`%s`, `%d`, `%1!u!`, `%2!lu!`).
  - UI mnemonic markers (`&` / `(&X)`).
  - Embedded markup (`<a href=...>`), escaped newlines, and context-sensitive labels.

**Dependencies**
- Upstream resource/message sources referenced by path, e.g. `dlls/*/*.rc`, `dlls/kernelbase/winerror.mc`, `programs/*/*.rc`.
- Consumed by Wine’s localization/gettext pipeline at runtime/build time.
- Translation correctness depends on exact placeholder/mnemonic/markup compatibility with originating `.rc`/`.mc` entries.

**Integration role**
- Provides localized text for core surfaces: dialogs, installers (Gecko/Mono/MSI), shell/file dialogs, certificate UI, printing/scanning, joystick/game controller UI, scripting/runtime errors, Win32 error messages.
- Touches both user-facing UI and diagnostic/error channels, so translation quality impacts usability and troubleshooting.

**Risks observed in this chunk**
- Multiple `#, fuzzy` entries suggest stale or approximate translations (high regression risk after upstream msgid changes).
- Several untranslated entries (`msgstr ""`) remain (e.g., some codec and msxml error messages).
- Potential semantic mismatches/typos:
  - `cryptui.rc` “Value” translated as “亮度” (looks incorrect in context).
  - Some updated `winerror.mc` lines still carry old translated meaning via fuzzy fallback.
  - At least one malformed anchor in translation text (Mono note uses broken `<a ...>` syntax).
- Placeholder integrity risk: any `%` token mismatch can crash formatting paths or produce corrupted UI text.
- Mnemonic collisions/inconsistencies (`&` markers) may reduce keyboard accessibility.

**Study notes**
- For next-pass review, prioritize: `fuzzy` entries, empty `msgstr`, and strings with `%...` placeholders.
- Validate markup-bearing translations (`<a href>`, escaped newlines) against source msgid structure.
- Check terminology consistency for security/certificate/install domains across the full file.
- Because this is chunk 1/3 only, conclusions are partial; finalize quality assessment after chunks 2/3 and 3/3.

### Chunk 2: `chunk-67e95b761505-00002-of-00003`

### `sources/gaming/wine/po/zh_CN.po` (chunk 2/3)

**Purpose**
- This chunk is the middle section of Wine’s Simplified Chinese gettext catalog, mapping `msgid` (English source strings) to `msgstr` (zh_CN UI text) for many DLL/program resource files.
- It localizes core shell/UI flows (`shell32`, `user32`, `urlmon`, `wininet`), timezone display names (`tzres`), and many command/help/error texts for built-in tools (`cmd`, `reg`, `regedit`, `taskmgr`, `winecfg`, etc.).

**Important symbols/configuration**
- PO constructs in heavy use: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), and translator state flags like `#, fuzzy`.
- Format/placeholder patterns that must stay exact:
  - printf-style: `%d`, `%s`, `%u`, `%x`
  - Wine format tokens: `%1`, `%1!u!`, `%1!S!`, `%2!04x!`
  - escaped control chars: `\n`, `\t`
- UI accelerator markers are encoded with `&` and must remain unique/usable per menu/dialog.
- Context-specific translations appear via `msgctxt` (e.g., time-unit labels, accelerator labels, “display name”).

**Dependencies**
- Upstream `.rc` / `.mc` resource files referenced in comments (e.g., `dlls/shell32/shell32.rc`, `programs/cmd/cmd.rc`) define the canonical source strings.
- Build/runtime localization depends on gettext PO processing and resource loading in Wine components.

**Integration role**
- Provides the zh_CN language layer across a very broad surface area: file manager/shell dialogs, console tools, registry utilities, network tools, debugger dialogs, and configuration panels.
- This chunk is especially central for command-line help and system-dialog clarity, so translation quality directly affects usability/supportability.

**Risks observed in this chunk**
- Multiple `#, fuzzy` entries suggest potentially stale or semantically mismatched translations.
- Some entries are untranslated (`msgstr ""`) while neighbors are translated, causing mixed-language UI.
- High risk of runtime/UI defects if placeholders or escape sequences drift from `msgid` (ordering/count/type must match).
- Accelerator collisions or awkward key mappings are possible in dense menus.
- Terminology consistency varies (e.g., system/network/registry vocabulary), which can confuse users.
- Chunk boundary truncation is visible at the end (`programs/wmic/wmic.rc` entry cut off), so validation must be done on full file, not this slice alone.

**Study notes**
- Prioritize QA on:
  - `fuzzy` + empty `msgstr` entries,
  - format-string correctness (`msgfmt --check-format` equivalent),
  - accelerator uniqueness in each dialog/menu group.
- Cross-check long help blocks (`cmd`, `reg`, `regedit`, `start`) for placeholder and line-break fidelity.
- For timezone strings (`tzres`), verify transliteration/place-name accuracy and consistency as they are user-visible and numerous.

### Chunk 3: `chunk-67e95b761505-00003-of-00003`

## CHUNK: `sources/gaming/wine/po/zh_CN.po` (bytes `524288-537542`)

### Purpose
This chunk is a Simplified Chinese localization segment for Wine, mapping English `msgid` strings to Chinese `msgstr` for multiple built-in programs (`wmic`, `wordpad`, `write`, `xcopy`). It covers UI menus, dialog labels, status/errors, prompts, and command help text.

### Important symbols and configuration
- `#:` source references point to originating resource files, e.g. `programs/wordpad/wordpad.rc`.
- `msgid`/`msgstr` pairs define source text and translated text.
- `msgctxt` is used to disambiguate identical short tokens (notably accelerator keys like `"L"`, `"E"`, `"R"`).
- Keyboard/UI markers are preserved:
  - `&` for menu mnemonics (`"&New..."`).
  - `\t` for shortcut display (`Ctrl+N`, `Ctrl+Y`).
  - `\n` for line breaks in console/help output.
- Format placeholders must remain compatible:
  - `%s`, `%1`, `%1!d!`, `%2`, `%3!d!`.
- Large multi-line help text exists for `xcopy` usage and option semantics (`/I /S /E /D ...`).

### Dependencies
- Wine i18n/gettext-style PO processing pipeline.
- Upstream `.rc` resource definitions for `wmic`, `wordpad`, `write`, and `xcopy`.
- Runtime consumers:
  - GUI resource loading for WordPad/write.
  - Console output for command tools (`wmic`, `xcopy`).

### Integration role
This chunk is user-facing compatibility polish: it localizes common Windows-like behaviors in Wine tools, including:
- WordPad menus/dialogs (formatting, paragraph/tabs, zoom, file types, save/open errors).
- WMIC error/help guidance.
- XCOPY interactive prompts, copy summaries, and full command help.

### Risks
- Mnemonic collisions in Chinese menus (`&` hotkeys) can reduce keyboard usability.
- Placeholder mismatch or corruption (`%1!d!`, `%s`) can cause runtime formatting errors.
- Context-sensitive keys (`msgctxt`) are easy to break if edited naively.
- Multi-line help text drift from actual implemented flags can mislead users.
- Terminology consistency risk (e.g., “富文本/RTF”, “制表位”, “归档属性”) across files.

### Study notes
- Treat this as a localization data file, not logic; correctness is structural fidelity.
- When reviewing edits, diff for:
  - placeholder parity,
  - preserved escape sequences,
  - unchanged option tokens and command syntax.
- For accelerator entries, validate they still map to intended actions in the originating `.rc` context.
