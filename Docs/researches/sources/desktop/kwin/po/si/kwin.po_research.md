# Research: sources/desktop/kwin/po/si/kwin.po

Source group: `group-011151-809edf65a26e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/kwin/po/si/kwin.po

- **Purpose**: Sinhala (`si`) localization catalog for KWin (KDE window manager/compositor). Maps English source strings (`msgid`) to translated output (`msgstr`) used in UI, dialogs, effects, input/debug tooling, and window-management actions.
- **Important symbols/config**:
  - PO header metadata: `Project-Id-Version: kwin`, `Language: si`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Extraction/format hints: frequent `#, kde-format` and `msgctxt` entries indicate context-sensitive KDE i18n resolution.
  - Placeholder-bearing strings (`%1`, etc.) must preserve interpolation semantics.
  - Contains active entries, `fuzzy` markers, and many untranslated `msgstr ""` values.
  - Contains obsolete history blocks (`#~`) that document removed/legacy strings.
- **Dependencies**:
  - GNU gettext PO workflow.
  - KDE localization stack (KI18n/Lokalize conventions, context-aware translation keys).
  - Upstream source extraction from C++, `.ui`, and QML files (references like `debug_console.cpp`, `main_wayland.cpp`, plugin config UIs).
- **Integration role**:
  - Loaded when user locale is Sinhala; provides runtime labels/messages across KWin core, Wayland/X11 backend messaging, debug console, effects/plugin UIs, rule settings, and window actions.
  - Acts as a cross-module language layer; one catalog serves many KWin subsystems.
- **Risks**:
  - **Staleness**: `PO-Revision-Date` is 2009 while `POT-Creation-Date` is 2026-05-22, indicating large untranslated drift.
  - **Quality regression risk**: many `fuzzy` strings and empty translations can cause mixed-language UX and ambiguous prompts.
  - **Functional text risk**: mistranslated or incomplete action labels/warnings (fullscreen, kill dialogs, input capture) may mislead users in high-impact flows.
  - **Placeholder/context risk**: incorrect handling of `%1` or `msgctxt` can break clarity or produce wrong runtime phrasing.
- **Study notes**:
  - Prioritize auditing high-impact domains first: termination dialogs, security/input-capture prompts, output management errors, and window action menu items.
  - Track completion metrics: untranslated count, fuzzy count, and placeholder-validation pass.
  - Verify consistency for recurring terms (`Desktop`, `Window`, `Screen`, `Fullscreen`, `Toggle`) across modules to reduce UX inconsistency.

