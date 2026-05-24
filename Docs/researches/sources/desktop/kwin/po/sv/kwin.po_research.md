# Research: sources/desktop/kwin/po/sv/kwin.po

Source group: `group-011177-29a5743d7ad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/sv/kwin.po`

### Purpose
Swedish localization catalog for KWin (KDE window manager/compositor).  
It maps English source strings (`msgid`) from many KWin modules (Wayland/X11 backends, debug console, effects, rules UI, helpers, etc.) to Swedish (`msgstr`) for runtime UI, notifications, dialogs, and action names.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-01-23`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 25.12.1`
- Context and formatting controls:
  - `msgctxt` disambiguates identical English strings in different UI contexts.
  - `#, kde-format` indicates KDE/Qt i18n formatting rules (placeholders like `%1`).
  - `msgid_plural`/`msgstr[0..]` handle plural grammar.
- Maintenance state markers:
  - `#, fuzzy` entries indicate uncertain/outdated translations needing review.
  - Empty `msgstr ""` entries indicate untranslated strings.
  - `#~` obsolete entries preserve removed historical translations.

### Dependencies
- Depends on KDE i18n toolchain and gettext PO semantics.
- String references (`file.cpp:line`) tie entries to KWin source modules; updates are driven by template (`.pot`) extraction from code/QML/UI files.
- Runtime substitution depends on placeholder correctness (`%1`, `%2`), markup correctness (KUIT/XML tags), and accelerator markers (`&`).

### Integration role
- User-facing language layer across core compositor behaviors:
  - input/pointer capture prompts,
  - debug console labels,
  - crash/reset and color profile errors,
  - effects/plugin config UIs,
  - window management actions/shortcuts,
  - Wayland output management validation errors.
- Also covers operational helpers (`killer`, `dialoghelper`) where translation clarity directly affects destructive user decisions (terminate app, undo fullscreen, etc.).

### Risks
- **Translation drift**: `POT` is newer than `PO` revision; newly introduced strings may be untranslated or fuzzy.
- **Safety/UX risk**: mistranslating critical actions (`Terminate`, `Deny/Allow`, fullscreen/border warnings) can cause user mistakes.
- **Formatting risk**: broken placeholders, accelerators, or KUIT tags can cause malformed UI or runtime formatting errors.
- **Terminology consistency risk**: mixed wording (e.g., compositor/window-manager terms) can reduce usability in advanced/debug settings.

### Study notes
- Prioritize review of `fuzzy` and empty `msgstr` entries first.
- Verify invariants per entry:
  - placeholder count/order matches source,
  - XML/KUIT tags preserved,
  - shortcut markers (`&`) remain valid and non-conflicting.
- For large catalogs like this, split QA by subsystem (debug console, output management, rules, effects) to keep terminology consistent.

