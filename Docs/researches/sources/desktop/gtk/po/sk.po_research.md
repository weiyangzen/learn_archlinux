# Research: sources/desktop/gtk/po/sk.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/sk.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/sk.po/chunk-874cffc41f0e-00001-of-00002_research.md` |
| 2 | 262144-272429 | `Docs/researches/chunks/sources/desktop/gtk/po/sk.po/chunk-874cffc41f0e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-874cffc41f0e-00001-of-00002`

## `sources/desktop/gtk/po/sk.po` (chunk 1/2, partial)

**Purpose**
- Slovak gettext catalog for GTK/GDK/GSK + bundled GTK tools.
- Maps English source strings (`msgid`) to Slovak (`msgstr`) for runtime UI, errors, accessibility text, printing dialogs, inspector, and CLI tool output.

**Important symbols/configuration**
- PO header defines locale behavior:
  - `Language: sk`
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 1 : (n>=2 && n<=4) ? 2 : 0;`
  - `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata.
- Uses key gettext constructs:
  - `msgctxt` (disambiguation, e.g., keyboard/accessibility/print contexts)
  - `msgid_plural` + `msgstr[0..2]`
  - `#, c-format` (printf-style placeholders must match)
  - `#, fuzzy` (needs review)
  - `#~` obsolete entries kept for history.
- Source refs `#: path:line` link each string to exact GTK source location.

**Dependencies**
- Gettext toolchain (`xgettext/msgfmt/msgmerge`) and GTK i18n loading at runtime.
- Formatting correctness depends on C format placeholders and accelerator markers (`_` mnemonics).
- Editing history indicates Poedit usage (`X-Generator: Poedit 3.6`).

**Integration role**
- This file is the Slovak localization boundary for user-facing text across:
  - graphics backends (X11/Wayland/Win32/macOS/Android),
  - file chooser, dialogs, printing stack, accessibility roles/actions,
  - GTK Inspector and command-line tools.

**Risks spotted in this chunk**
- Placeholder/semantic drift risk in `c-format` strings (must preserve `%s/%d/%u/%p/%lx`, ordering like `%2$d`).
- A few likely translation quality issues visible in-chunk (examples):
  - `gtk/print/paper_names_offsets.c:63` has `msgid "C8"` but `msgstr "C6"`.
  - Some Win32 error translations appear to swap function names/messages (`GlobalReAlloc` vs `GlobalLock` lines).
  - One `#, fuzzy` entry (`System Contrast`) still unresolved.
- Mnemonic collisions/underscore placement may cause UI shortcut conflicts.
- Terminology consistency varies (e.g., “displej/okno/povrch”, tool wording).

**Study notes (for next pass)**
- Run strict validation with `msgfmt --check --check-format`.
- Audit all `c-format`, plural, and accelerator-bearing strings first (highest regression risk).
- Resolve `fuzzy` entries and review suspicious mismatches from source references.
- Since this is chunk 1/2 only, defer completeness conclusions until chunk 2 is reviewed.

### Chunk 2: `chunk-874cffc41f0e-00002-of-00002`

## `sources/desktop/gtk/po/sk.po` (chunk `874cffc41f0e-00002-of-00002`)

- **Purpose**: Slovak (`sk`) gettext catalog content for GTK desktop UI strings. This chunk is mostly **obsolete translations** (`#~`) plus translator notes, indicating historical strings retained for reference.
- **Important symbols/configuration**:
  - `msgid` / `msgstr` pairs map source English UI text to Slovak.
  - `msgctxt` disambiguates identical source text by context (for example `Stock label`, `paper size`, `input method menu`).
  - `#, fuzzy` marks uncertain/outdated translation quality.
  - `#~` marks removed/obsolete entries.
  - Format placeholders appear frequently (`%s`, `%d`, `%d %%`, date/time formats), and must stay structurally compatible.
  - UI mnemonic markers (`_` in labels like `_Cancel`) and Unicode punctuation (`…`, Slovak diacritics) are significant.
- **Dependencies**:
  - GNU gettext toolchain semantics (`msgfmt`, PO parsing rules).
  - GTK UI/text domains consuming these localized strings at runtime/build-time.
- **Integration role**:
  - Supplies Slovak localization for dialogs, inspector UI, file chooser, workspace/window actions, paper sizes, and error messages.
  - Obsolete entries likely do not ship as active runtime messages but serve as translation memory during maintenance.
- **Risks**:
  - Placeholder or format drift (`%` tokens, date specifiers) can cause runtime formatting errors.
  - Mnemonic collisions/invalid `_` placement can break keyboard shortcuts.
  - Large obsolete block can hide active regressions and raise maintenance noise.
  - Chunk starts mid-entry, so one active string boundary is incomplete in this view.
- **Study notes**:
  - Strong evidence of GTK version evolution (many legacy GTK+/inspector/file chooser texts now obsolete).
  - Translator comments (`PK`, `PM`) capture unresolved wording/style decisions worth checking if these strings are ever reactivated.
