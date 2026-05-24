# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcmaccess/index.docbook

Source group: `group-012267-1e45ce04778b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcmaccess/index.docbook`

- **Purpose**: Slovenian DocBook documentation page for Plasma’s `kcmaccess` (Accessibility) settings module. It explains user-facing behavior for accessibility features across keyboard, bell, mouse-key navigation, and screen reader setup.
- **Important symbols/configuration**:
  - Document type: KDE DocBook variant (`-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`, `dtd/kdedbx45.dtd`).
  - Language/entity setup: `% Slovenian "INCLUDE"` and `lang="&language;"`.
  - Core IDs used for in-page linking and tab mapping: `kcmaccess`, `access-bell`, `access-modifier-keys`, `access-keyboard-filters`, `access-activation-gestures`, `mouse-navigation`, `access-screenreader`.
  - Metadata: date `08.04.2021`, release `Plasma 5.20`, Slovenian translator credit.
  - UI labels are encoded with `guilabel`, `guibutton`, `keycombo`, `keycap`, etc., matching KDE UI terminology.
- **Dependencies**:
  - KDE DocBook toolchain and shared entities (`&kde;`, `&Shift;`, `&Alt;`, `&Ctrl;`, etc.).
  - External runtime tools referenced in content for accessibility workflow: Orca, `speech-dispatcher`, `spd-say`, `espeak`.
  - External link dependency: Orca Wikipedia URL.
- **Integration role**:
  - Acts as localized help content for the Accessibility KCM in Plasma System Settings.
  - Section IDs and label text are designed to mirror UI tabs/options, so this file supports user guidance and likely cross-links from KDE help systems.
- **Risks / quality concerns**:
  - Mixed-language content remains (at least one English paragraph in intro), reducing localization quality.
  - Multiple commented TODO blocks indicate missing explanations for options (sticky-key toggles, lock-key notifications, bell-on-state-change behavior).
  - Terminology inconsistency/typo risk (`Bralec Ekrana` vs `Bralnik zaslona`; capitalization variance), which can confuse users and translators.
  - Content is tied to Plasma 5.20; option names/behavior may drift in newer Plasma versions.
- **Study notes**:
  - Structure follows tab-by-tab UX documentation; good candidate for diffing against current KCM UI to detect drift.
  - Comments are valuable markers for incomplete docs and should be tracked as documentation debt.
  - Screen-reader section includes actionable verification steps (`spd-say hello`, relogin, menu shortcut test), useful for QA test-case extraction.

