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
