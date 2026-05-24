# Research: sources/gaming/wine/po/el.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/el.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/el.po/chunk-5b2c72a1c642-00001-of-00002_research.md` |
| 2 | 262144-436362 | `Docs/researches/chunks/sources/gaming/wine/po/el.po/chunk-5b2c72a1c642-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5b2c72a1c642-00001-of-00002`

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

### Chunk 2: `chunk-5b2c72a1c642-00002-of-00002`

### File: `sources/gaming/wine/po/el.po` (chunk `00002-of-00002`)

**Purpose**
- Greek (`el`) gettext catalog entries mapping English `msgid` strings to `msgstr` for Wine UI/resources.
- This chunk covers wide surface area: timezone labels (`tzres`), security/network dialogs, VBScript/runtime errors, console/CMD help text, registry tools, Task Manager, Winecfg, Winefile, Wordpad, and many system utilities.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string vs translation; many `msgstr` are empty in this chunk.
- `msgctxt` used for disambiguation and constraints (notably `maximum 31 characters`, accelerator contexts, Yes/No keys).
- `#, fuzzy` flags indicate uncertain/stale translations needing review.
- `#| msgid` shows previous source text for fuzzy-merge history.
- Source references `#:` point to originating `.rc`/`.mc` files and lines.
- Many format/escape tokens must be preserved exactly: `%s`, `%d`, `%08x`, `%1!u!`, `\n`, `\t`, quoted strings.

**Dependencies**
- Depends on Wine resource/message sources under `dlls/*/*.rc`, `dlls/*/*.mc`, `programs/*/*.rc`.
- Depends on gettext PO tooling semantics (fuzzy handling, placeholder safety, context separation).

**Integration role**
- Localization layer for both GUI and CLI outputs across core Wine components.
- Timezone and region names affect control panel/config UI presentation.
- Security and certificate prompts (`urlmon`, `wininet`) affect trust-critical user messaging.
- Command help blocks (`cmd`, `reg`, `xcopy`, etc.) affect shell usability and script debugging.

**Risks observed in this chunk**
- Large untranslated surface (`msgstr ""`) likely causes English fallback and mixed-language UX.
- Fuzzy entries include apparently incorrect carryover translations (example pattern: unrelated Greek text attached to system terms), risking semantic errors.
- Placeholder corruption risk is high due to dense `%...` formatting in CLI/help/error strings.
- Short-context strings (single-key prompts like `Y/N/A`, accelerator letters) can break interaction if mistranslated or duplicated.
- Length-constrained timezone entries (`maximum 31 characters`) risk truncation if translated verbosely.

**Study notes**
- Prioritize review order: security dialogs and destructive confirmations, then CLI error/help strings, then general menu labels.
- For each fuzzy/translated entry, validate placeholder parity and escape parity against `msgid`.
- Treat context-bound short strings (`Yes key`, accelerators, 31-char timezone names) as special QA cases.
- Use strict catalog checks (`msgfmt --check` style validation) before runtime testing in Wine UI/CLI paths.
