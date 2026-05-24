# Research: sources/desktop/kwin/po/ug/kwin.po

Source group: `group-011206-ad6ee01f8cca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/ug/kwin.po`

**Purpose**
- Uyghur (`ug`) localization catalog for KWin UI/CLI/runtime messages, generated from KWin source references (`#: ...`) and consumed by KDE i18n at runtime.

**Important symbols / configuration**
- PO header metadata is significant:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-02-17`
  - `Plural-Forms: nplurals=1; plural=0;` (Uyghur plural handling)
  - `X-Generator: Poedit 3.8`
- Context separation via `msgctxt` is heavily used (e.g., mouse button labels, action buttons, window titles), so same English `msgid` can map differently.
- Format safety markers:
  - `#, kde-format` indicates KDE formatting/placeholder handling (`%1`, `%2`, etc.).
  - UI accelerator markers (`&`) and markup-bearing strings (KUIT/HTML-like `<para>`, `<application>`) must be preserved structurally.
- Translation state markers present:
  - `#, fuzzy` entries indicate uncertain/outdated translations.
  - Some `msgstr ""` empty entries remain untranslated.
  - `#~` obsolete entries retained as history.

**Dependencies**
- Depends on KWin source message extraction (many modules referenced: Wayland/X11 backends, debug console, plugins, rules, user actions, output management).
- Depends on KDE localization pipeline/tooling (`gettext` PO format + KDE i18n conventions).

**Integration role**
- Provides end-user Uyghur text for core compositor behavior, debug tooling, plugin config UIs, window actions, shortcuts, error reporting, and session/workspace messages.
- Acts as the language layer across many KWin subsystems without changing logic.

**Risks**
- `fuzzy`/empty translations can cause English fallback or low-quality UX in critical prompts.
- Placeholder or markup mismatch risk (`%1`, `%2`, XML-like tags, shortcut markers `&`) can break rendering or produce incorrect runtime strings.
- Mixed legacy/obsolete strings (`#~`) can hide drift between current code and maintained translations.

**Study notes**
- For review prioritization, focus first on:
  1. `fuzzy` entries.
  2. Empty `msgstr`.
  3. Safety-critical prompts (termination, permissions, fullscreen/border warnings, output management errors).
  4. Strings with placeholders/KUIT markup/accelerators.
- Date gap (`POT` newer than `PO revision`) suggests likely untranslated deltas from recent KWin changes.

