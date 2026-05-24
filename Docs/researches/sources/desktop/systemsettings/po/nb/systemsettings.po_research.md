# Research: sources/desktop/systemsettings/po/nb/systemsettings.po

Source group: `group-017610-cb1872640417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/nb/systemsettings.po`

- **Purpose**: Norwegian Bokmål (`nb`) localization catalog for KDE `systemsettings` / Info Center UI strings. It maps source `msgid` text to translated `msgstr` entries used at runtime.
- **Important symbols/config**:
  - PO header metadata: `Project-Id-Version`, bug URL, `POT-Creation-Date` (`2026-04-25`), `PO-Revision-Date` (`2026-02-24`), translator/team, charset UTF-8.
  - `Plural-Forms: nplurals=2; plural=n != 1;` defines Norwegian Bokmål plural logic.
  - KDE-specific metadata: `X-Environment: kde`, `X-Accelerator-Marker: &`, `X-Text-Markup: kde4`.
  - Translation units use `msgctxt` where needed (e.g., translator fields, UI disambiguation) and source references (e.g., `app/main.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`).
  - Placeholder-bearing entries (`%1`) and multi-line strings must preserve format semantics.
- **Dependencies**:
  - Gettext PO toolchain and KDE i18n extraction/merge flow.
  - Source string stability from C++/QML files referenced in comments.
  - Localization tooling noted as `Lokalize 25.12.2`.
- **Integration role**:
  - Loaded by KDE localization runtime so System Settings, Info Center, and runner/module UI text appears in Bokmål.
  - Covers UI actions, descriptions, dialog prompts, and module search descriptions across app, QML, and runner components.
- **Risks**:
  - Placeholder/markup mismatch risk (`%1`, accelerator markers `&`, line breaks).
  - Context-sensitive strings can regress if `msgctxt` or source wording changes upstream.
  - Terminology consistency risk across “System Settings”, “Info Center”, “module”, and action verbs.
  - Date skew indicates catalog may lag latest POT unless regularly merged.
- **Study notes**:
  - No `fuzzy` markers visible in this excerpt; entries appear finalized.
  - Good coverage of core shell/navigation strings (`Back`, `Show menu`, unsaved-changes prompt, module listing CLI texts).
  - This file is translation data only; behavior/config logic lives in referenced C++/QML sources.

