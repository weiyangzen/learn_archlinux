# Research: sources/desktop/gtk/po/sq.po

Source group: `group-010699-f61178d1eba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/po/sq.po`

**Purpose**
- Albanian (`sq`) gettext catalog for GTK/GDK UI strings, errors, CLI help text, widget labels, print dialogs, and platform/backend-specific messages.
- Maps `msgid` (source English) to `msgstr` (Albanian), including plural forms and contextual translations.

**Important symbols / configuration**
- Header metadata indicates legacy snapshot: `Project-Id-Version: gtk+ HEAD`, `POT-Creation-Date: 2010-10-01`.
- Locale behavior is defined by `Language: sq` and `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Uses `msgctxt` for disambiguation (for example keyboard labels, stock labels, print status labels).
- Contains `#, fuzzy` markers and some empty `msgstr ""`, signaling uncertain or missing translations.
- Includes translator QA comments (notably `pofilter` warnings about caps, acronyms, punctuation, placeholders).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `msgmerge`) for compile/validation.
- Upstream GTK/GDK source references (`#: gtk/...`, `gdk/...`, `modules/...`) indicate direct coupling to extracted POT keys.
- Runtime integration depends on locale loading in GTK i18n stack and `.mo` generation.

**Integration role**
- Provides Albanian localization across core GTK UX surfaces: file chooser, printing, color/font selectors, keyboard accelerators, stock actions, and backend auth/status flows.
- Acts as a cross-module language layer touching X11/Win32 paths, CUPS/file/LPR print backends, and input method modules.

**Risks**
- Staleness risk: headers and terminology suggest old GTK era; may diverge from newer upstream strings.
- Fuzzy/untranslated entries can cause English fallback and inconsistent Albanian UX.
- Placeholder/token integrity risk (`%s`, `%d`, markup, accelerator underscores) if not strictly validated.
- Terminology consistency issues likely (for example mixed “file” loanword usage, variant phrasing across modules).

**Study notes**
- Run strict checks: `msgfmt --check --check-format` and targeted review of all `fuzzy`/empty entries.
- Prioritize high-visibility flows (file chooser, print dialogs, auth prompts, error handling).
- Verify accelerator keys and context-specific labels (`msgctxt`) to avoid mnemonic collisions/regressions.
- Compare against newer GTK Albanian catalogs before updating to reduce drift and re-translation churn.

