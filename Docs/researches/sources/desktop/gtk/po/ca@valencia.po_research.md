# Research: sources/desktop/gtk/po/ca@valencia.po

Source group: `group-010639-6d7081619bf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ca@valencia.po`

**Purpose**
- Valencian Catalan (`ca-valencia`) gettext catalog for GTK/GDK runtime UI, accessibility text, CLI help/errors, file chooser, print dialogs/backends, inspector, and input-method labels.
- Maps upstream `msgid` strings to `msgstr` translations, including contextual variants (`msgctxt`) and plural forms.

**Important symbols/configuration**
- Header metadata defines locale behavior and provenance:
  - `Language: ca-valencia`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2017-10-02`, `PO-Revision-Date: 2017-09-01`
  - `X-Generator: Poedit 1.8.11`
- Heavy use of:
  - `#, c-format` placeholders (`%s`, `%d`, positional `%1$s`)
  - `msgctxt` domains (`keyboard label`, `Stock label`, `input method menu`, `printer option`, etc.)
  - Translator control strings that must stay exact (`calendar:MY`, `calendar:week_start:1`, `default:mm`, `default:LTR`).
- Contains obsolete inactive entries prefixed by `#~` (historical translations kept for reference).

**Dependencies**
- Gettext toolchain (`.po` -> compiled `.mo`) and GTK i18n loading.
- Tight coupling to source references (`#:`) across GTK/GDK/modules; msgids and contexts must match upstream exactly.
- Locale/OS formatting dependencies (date/time, `%p`, bidi markers, accelerator conventions).

**Integration role**
- Central localization layer for GTK user-visible text in this locale: widgets, menus, keyboard labels, printing flows (CUPS/cloud/lpr/file), inspector tooling, and backend/runtime diagnostics.
- Helps preserve accelerator keys (`_`) and platform-specific wording (X11/Wayland/Win32/Quartz/Mac menus).

**Risks / quality concerns**
- Placeholder or accelerator drift can break runtime formatting/usability if msgstr diverges from msgid structure.
- Context-sensitive mistranslations can silently degrade UX:
  - `AudioLowerVolume`/`AudioRaiseVolume` appear semantically swapped.
  - Some strings look context-misaligned or typo-prone (example: “Girs força clar”).
- Control tokens (`default:mm`, calendar directives) are fragile; any non-allowed value breaks behavior.
- Old `#~` entries may mislead maintainers if mistaken as active strings.

**Study notes**
- For auditing: prioritize `c-format`, plural entries, and `msgctxt`-scoped duplicates first.
- Run automated checks (`msgfmt --check`) plus targeted functional QA in file chooser, print dialogs, keyboard shortcut labels, and inspector.
- Review long-lived translations against current GTK UI semantics, especially deprecated/legacy stock-label surfaces.

