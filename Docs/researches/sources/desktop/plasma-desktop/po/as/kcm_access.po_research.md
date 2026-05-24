# Research: sources/desktop/plasma-desktop/po/as/kcm_access.po

Source group: `group-011943-71c18d9e54af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/as/kcm_access.po`

### Purpose
Assamese (`as`) localization catalog for Plasma’s Accessibility KCM (`kcm_access`).  
It provides translated UI strings for accessibility features (keyboard/mouse assistive behaviors, bell options, zoom/magnifier, screen reader, color correction, invert, shake pointer) and related error/status messages.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: kcmaccess`
  - `POT-Creation-Date: 2026-05-01`
  - Very old `PO-Revision-Date: 2009-01-13` suggests stale translation maintenance.
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Source references indicate coverage across:
  - C++ backend: `kcmaccess.cpp` (shortcut actions, Orca/gsettings error messages, KWin integration labels).
  - KConfigXT schemas: `kcmaccessibility*.kcfg` entries for persisted settings labels.
  - QML UI files under `ui/*.qml` for visible UI text and accessibility context labels.
- Localization states visible in file:
  - Many `msgstr ""` untranslated entries.
  - Multiple `#, fuzzy` markers, meaning tentative/possibly outdated translations.
  - Obsolete historical strings retained as `#~` entries from older UI/wording.

### Dependencies and interfaces
- Gettext PO tooling and KDE i18n pipeline (`kde-format`, `msgctxt`, plural handling).
- Tied to Plasma Accessibility module runtime texts in:
  - KWin effects toggles (invert/zoom/shake/color correction labels).
  - Orca screen reader integration messages (`orca --setup`, gsettings failure text).
  - Notification and shortcut configuration UI labels.
- Context-sensitive strings (`msgctxt`) are heavily used; translation quality depends on preserving context distinctions.

### Integration role
- This file is the Assamese language layer for the accessibility settings module.
- It bridges backend/config option names to end-user localized UI in System Settings.
- It impacts both usability and accessibility compliance for Assamese-speaking users, especially in assistive feature discoverability and error comprehension.

### Risks
- High untranslated volume can cause mixed-language UI (English fallback + Assamese), reducing clarity.
- `fuzzy` entries may be semantically inaccurate after UI text evolution.
- Very old revision date vs new POT date implies drift risk: labels for modern Wayland/X11 behavior, zoom modes, and new effects may be untranslated or mismatched.
- Accessibility domain has high UX sensitivity; mistranslated toggles (Enable/Disable, timeout/delay units) can cause misconfiguration.

### Study notes
- Prioritize auditing:
  - Empty `msgstr` entries in active (non-`#~`) messages.
  - All `#, fuzzy` entries for correctness against current source context.
- Validate unit/value suffix strings (`ms`, `min`, `%1`) and plural forms for Assamese grammar.
- Confirm consistency of imperative/action labels (`Enable`, `Configure Shortcuts…`, notifications) across QML sections.
- `#~` obsolete strings are useful for migration history but should not be treated as active coverage.

