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
