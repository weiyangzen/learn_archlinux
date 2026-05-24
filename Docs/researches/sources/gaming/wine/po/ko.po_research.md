# Research: sources/gaming/wine/po/ko.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/ko.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/ko.po/chunk-fa446d688bf5-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/po/ko.po/chunk-fa446d688bf5-00002-of-00003_research.md` |
| 3 | 524288-582655 | `Docs/researches/chunks/sources/gaming/wine/po/ko.po/chunk-fa446d688bf5-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fa446d688bf5-00001-of-00003`

## `sources/gaming/wine/po/ko.po` (Chunk `00001/00003`)

### Purpose
Korean localization catalog for Wine UI/resources, mapping English `msgid` strings to Korean `msgstr` across many DLL/program resource files (`*.rc`, `*.mc`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: Wine`
  - `PO-Revision-Date: 2025-12-14 22:56+0900`
  - `Language: ko`, `charset=UTF-8`
- Standard PO constructs:
  - `#: ...` source references to originating resource/message files
  - `msgctxt` for disambiguation (e.g., `"hotkey"`, `"Saturation"`, `"Certificate Authority"`)
  - `#, fuzzy` marks uncertain/outdated translations
- Format-sensitive tokens that must be preserved exactly:
  - C-style and Wine-style placeholders: `%s`, `%1`, `%1!d!`, `%2!lu!`
  - Escapes/newlines and markup: `\n`, `<a href="...">...`
  - Accelerator markers: `&`, escaped `&&`

### Dependencies
- Depends on GNU gettext PO conventions/tooling.
- Coupled to Wine resource/message sources referenced in comments (`dlls/*/*.rc`, `dlls/*/*.mc`, `programs/*/*.rc`).
- Runtime/UI correctness depends on placeholder compatibility with originating message definitions.

### Integration role
Acts as a cross-component language layer for Wine’s Korean UX: control panels, dialogs, installer flows, cryptography/certificate UI, networking/auth prompts, multimedia strings, and low-level error messages (`kernelbase/winerror.mc`, `mferror.mc`, etc.).

### Risks
- **Placeholder integrity risk:** any mismatch in `%`/`!` specifiers can break formatting at runtime.
- **Translation quality drift:** multiple `#, fuzzy` entries and some empty `msgstr` (e.g., `iyuv_32` codec strings) indicate incomplete/uncertain localization.
- **Shortcut collisions/usability:** extensive `&` mnemonic usage may conflict within dialogs.
- **Consistency risk:** repeated security/crypto/install terminology across modules may vary.
- **Chunk-boundary uncertainty:** this chunk ends mid-entry (`"Off"` line appears truncated), so final-file state cannot be concluded from this part alone.

### Study notes
- Prioritize review of fuzzy/untranslated entries in this chunk (notably newer `winerror` and `msxml` messages).
- Validate formatting tokens and HTML-containing strings first; these are highest breakage risk.
- When continuing with chunks `00002/00003` and `00003/00003`, check for:
  - completion of truncated tail content,
  - duplicate/conflicting translations,
  - unresolved fuzzy markers before release.

### Chunk 2: `chunk-fa446d688bf5-00002-of-00003`

## `sources/gaming/wine/po/ko.po` (CHUNK `fa446d688bf5-00002-of-00003`)

### Purpose
This chunk is part of Wine’s Korean gettext catalog, mapping English UI/error strings (`msgid`) to Korean (`msgstr`) for many DLL/program resources. It localizes dialogs, menus, help text, and runtime errors across shell, networking, scripting, registry, console, and system tools.

### Important symbols/configuration seen
- `msgid` / `msgstr`: core translation pairs.
- `msgctxt`: disambiguation and constraints, e.g.:
  - unit contexts (`"unit: pixels"`, `"unit: dots/inch"`),
  - width constraints (`"maximum 31 characters"` for timezone names),
  - semantic contexts (`"recycle bin"`, `"window"`).
- `#, fuzzy`: marks uncertain/outdated translations; multiple appear in `vbscript.rc` and `wscript.rc`.
- Resource-origin comments (`#: dlls/...rc:line`, `programs/...rc:line`) tie strings to exact modules.
- Windows format placeholders and special tokens:
  - `%1`, `%2`, `%d`, `%s`, `%1!u!`, `%1!04x!`, `%t`
  - escaped newlines (`\n`), tabs (`\t`)
  - menu accelerators (`&File`, `(&X)` patterns in Korean strings).

### Dependencies
- Depends on Wine resource/message definitions (`*.rc`, `*.mc`) as source keys.
- Uses gettext PO tooling conventions; correctness depends on format-spec compatibility between `msgid` and `msgstr`.
- Runtime/UI layers consuming these strings include many modules in this chunk: `shell32`, `shdoclc`, `user32`, `urlmon`, `wininet`, `winmm`, `wldap32`, `cmd`, `reg`, `regedit`, `notepad`, `taskmgr`, etc.

### Integration role
- Acts as a cross-cutting localization layer: one PO file supplies Korean text for numerous independent components.
- Helps preserve Windows-like UX in Wine by localizing standard dialogs (file ops, security prompts, registry tools, CLI help, task manager labels, timezone names).

### Risks observed in this chunk
- `fuzzy` entries indicate potential mistranslation/staleness.
- High placeholder density (`%1!u!`-style) creates format-mismatch risk if tokens are altered.
- Context-sensitive duplicates (`msgid` reused in many modules) can be wrong without `msgctxt`.
- UI constraints (notably timezone `"maximum 31 characters"`) risk truncation/overflow in Korean.
- Chunk boundary artifacts are visible (garbled start, truncated end `&Imag`), so validation requires full-file view.

### Study notes
- Prioritize QA on:
  - all `#, fuzzy` entries,
  - placeholder parity (`msgfmt --check-format`-style validation),
  - constrained-length timezone labels,
  - accelerator key collisions in menus.
- This chunk strongly suggests broad legacy coverage; consistency checks across `cmd/reg/regedit/taskmgr/notepad` terminology will likely yield quality gains.

### Chunk 3: `chunk-fa446d688bf5-00003-of-00003`

## Chunk Notes: `sources/gaming/wine/po/ko.po` (chunk `00003/00003`, bytes `524288-582655`)

- **Purpose**
  - Korean localization catalog (`.po`) for Wine program/resource strings.
  - This chunk covers UI/help/error text for multiple Wine components, especially `taskmgr`, `winecfg`, `winefile`, `winedbg`, `wordpad`, `xcopy`, `timeout`, `uninstaller`, `winhlp32`, `wmic`, `winemine`, etc.

- **Important symbols / configuration**
  - Standard gettext pairs: `msgid` (source) / `msgstr` (Korean translation).
  - `#:` source references map entries to `.rc` resource lines (traceability to dialogs/menus).
  - `msgctxt` is used for disambiguation (for example accelerator keys / drive-letter context).
  - Format placeholders are present and must stay exact: `%d`, `%s`, `%1!u!`, `%3!d!`, escaped newlines.
  - Access-key markers (`&`) and shortcut hints (`\tCtrl+...`) are heavily used.
  - One explicit `#, fuzzy` entry appears (`"7.1 Surround"` currently mapped to old `"5.1"` Korean text), indicating incomplete/needs review.
  - Translator comment indicates LGPL license paragraph intentionally left untranslated.

- **Dependencies**
  - Consumed by gettext localization flow and Wine resource loading.
  - Semantically coupled to upstream `.rc` strings in `programs/*/*.rc`; msgid changes invalidate matches.
  - Runtime correctness depends on preserved placeholders, newlines, and accelerator semantics.

- **Integration role**
  - Provides Korean UX consistency across Wine’s built-in Windows-like tools and dialogs.
  - Centralizes cross-program terminology (process/task/drive/audio/theme/debug/reporting flows).

- **Risks**
  - Placeholder/order corruption can break formatting at runtime.
  - Accelerator collisions or misplaced `&` can reduce keyboard accessibility.
  - Fuzzy/stale entries can ship incorrect UI text (notably surround mode).
  - Minor wording/typo quality issues in translated diagnostic/reporting strings may hurt supportability.

- **Study notes**
  - Prioritize QA on `fuzzy` entries and high-impact warning/error dialogs.
  - Validate with gettext format checks and accelerator conflict review.
  - Spot-check terminology consistency across Task Manager / WineCfg / Wordpad / debugger flows.
