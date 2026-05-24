# Research: sources/desktop/kwin/po/hi/kwin.po

Source group: `group-011027-6043220dfa75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/hi/kwin.po`

### Purpose
Hindi (`Language: hi`) localization catalog for KWin and related KWin helpers/plugins.  
It maps upstream English UI/runtime strings (`msgid`) to Hindi (`msgstr`) for compositor UI, debug tools, window actions, effects, Wayland/X11 startup options, and error paths.

### Important symbols and configuration
- **PO header fields**:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2024-12-15`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `X-Generator: Lokalize 24.08.2`
- **Context and format controls**:
  - `msgctxt` used heavily to disambiguate identical words (e.g., mouse button labels vs generic words).
  - `#, kde-format` and `#, kde-kuit-format` indicate KDE i18n formatting rules.
  - Positional placeholders like `%1` must be preserved exactly.
- **UI extraction markers**:
  - `.ui` entries with `i18n: ectx` show strings coming from Qt Designer forms.
- **Translator state markers**:
  - many `msgstr ""` (untranslated),
  - many `#, fuzzy` (likely outdated/uncertain matches).

### Dependencies
- GNU gettext PO toolchain and KDE localization pipeline.
- KWin runtime i18n loaders and KDE frameworks (`kde-format`, KUIT markup).
- Source references span many modules (`debug_console.cpp`, `main_wayland.cpp`, `useractions.cpp`, plugin configs/QML), showing broad coupling to KWin UI/event systems.

### Integration role
This file is the Hindi language surface for:
- Core window manager actions/menus.
- Safety/termination dialogs (`killdialog`, fullscreen/border warnings).
- Input/event debugging surfaces.
- Wayland/X11/session startup/diagnostic messaging.
- Effect/plugin configuration UIs and shortcut/action names.

### Risks
- **Coverage risk**: large untranslated surface (`msgstr ""`) means mixed Hindi/English UI.
- **Quality risk from fuzzy entries**: some mapped strings appear semantically wrong (e.g., directional/button terms translated from unrelated legacy strings).
- **Placeholder/markup risk**: `%1`, KUIT tags, and accelerator markers (`&`) must remain correct; translator error can break rendering or shortcuts.
- **Terminology consistency risk**: same concepts appear in many contexts (desktop/screen/window actions); inconsistent terms can confuse users.
- **Metadata hygiene issue**: `Language-Team: Sanskrit` conflicts with `Language: hi`, suggesting process/ownership inconsistency.

### Study notes
- Prioritize review of:
  1. Empty `msgstr` entries in safety/error dialogs and control prompts.
  2. All `fuzzy` entries affecting actions, directions, and device labels.
  3. Strings with `%1`, plural forms, and KUIT markup.
  4. Shortcut/menu strings with `&` to avoid accelerator collisions.
- Given `POT` is newer than `PO` revision, expect drift from upstream and likely untranslated new strings.

