## `sources/gaming/wine/po/el.po` (chunk 1/2) — Greek localization catalog

### Purpose
- GNU gettext `.po` file providing Greek (`Language: el`) UI/message translations for Wine resources and message catalogs.
- Centralizes translatable strings from many Wine modules (resource scripts `.rc`, message catalogs `.mc`, version metadata).

### Important symbols / configuration
- Header metadata: `Project-Id-Version: Wine`, `Language: el`, UTF-8 text format.
- Core units are `msgid` (source string) and `msgstr` (Greek translation).
- Source mapping comments (`#:`) point to originating files/lines, e.g. `dlls/comdlg32/comdlg32.rc`, `dlls/kernelbase/winerror.mc`.
- Quality markers observed:
  - Many `msgstr ""` entries (untranslated).
  - `#, fuzzy` flags and prior-source hints (`#| msgid ...`) indicating uncertain/stale translations.
  - Contextual disambiguation via `msgctxt` (e.g., `"hotkey"`, `"Saturation"`, `"object state"`), important for avoiding wrong reuse.
- Placeholder syntax appears in several styles: `%s`, `%1`, `%1!u!`, `%1!d!`, etc., which must be preserved exactly in translations.

### Dependencies
- Consumes strings extracted from:
  - UI resources (`*.rc`) across subsystems (shell, dialogs, internet settings, crypto UI, joystick/game controllers, scanners, OLE, etc.).
  - Error catalogs (`kernelbase/winerror.mc`, `mferror.mc`, `msxml.mc`) for runtime/system messages.
- Relies on Wine’s gettext/localization build pipeline to compile this catalog into runtime language assets.

### Integration role
- Acts as the Greek language layer spanning core runtime errors, common dialogs, installer text, browser/shell UI, printing, certificates, timezone labels, and device configuration UIs.
- Because it touches foundational components (`comdlg32`, `shell32`, `kernelbase`), translation quality here directly affects broad UX consistency.

### Risks / issues visible in this chunk
- High untranslated surface area (`msgstr ""`) will cause fallback to English in many paths.
- Numerous fuzzy entries may introduce incorrect wording (semantic drift from source).
- Placeholder-heavy strings risk runtime formatting errors if tokens are changed/omitted in later edits.
- Inconsistent terminology likely (mix of translated and untranslated common UI terms).
- Chunk ends mid-file (`dlls/tzres/tzre...`), so completeness/consistency must be assessed with chunk 2.

### Study notes
- Prioritize review buckets by impact:
  1. Core dialogs/actions (`OK/Cancel/Yes/No`, file dialogs, shell operations).
  2. Error messages (`winerror.mc`, `mferror.mc`) where precision matters.
  3. Security/certificate flows (crypt UI) due to trust-sensitive wording.
- When validating, check:
  - Placeholder integrity (`%`/`!` formats),
  - `msgctxt` correctness,
  - Fuzzy entries conversion to confirmed translations,
  - Terminology consistency for repeated UI primitives.
