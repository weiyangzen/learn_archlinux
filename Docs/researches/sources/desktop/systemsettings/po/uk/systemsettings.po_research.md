# Research: sources/desktop/systemsettings/po/uk/systemsettings.po

Source group: `group-017647-1dfcd245f1c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/uk/systemsettings.po`

**Purpose**
- Ukrainian (`uk`) gettext catalog for KDE `systemsettings`/`Info Center` UI strings.
- Maps source `msgid` strings from C++/QML/UI files to localized `msgstr` values used at runtime.

**Important symbols/configuration**
- Header metadata defines catalog identity and tooling:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: uk`
  - `X-Generator: Lokalize 23.04.3`
- Plural logic is explicitly configured via `Plural-Forms` with `nplurals=4` (critical for Ukrainian grammatical forms).
- Context-aware keys appear via `msgctxt` (e.g., translator metadata, UI disambiguation like `@action:button go back`).
- Obsolete history is preserved with `#~` entries, useful for translation memory and migration tracking.

**Dependencies**
- GNU gettext PO pipeline and KDE i18n extraction/merge workflow (`msgid` references point to `app/*.cpp`, `app/qml/*.qml`, `runner/*.cpp`, `.ui`).
- Runtime consumers are KDE System Settings and Info Center frontends that request localized strings by `msgid`/context.

**Integration role**
- Provides end-user localization for major interaction points:
  - App identity/help text (`System Settings`, `Info Center`, author/maintainer labels).
  - Navigation/actions (`Back`, `Show menu`, `Apply Settings`, unsaved-changes dialog).
  - Search/runner surface (`Finds system settings modules...`, no-results text).
- Bridges both classic QWidget/UI and QML-based surfaces in one locale file.

**Risks**
- `PO-Revision-Date` predates `POT-Creation-Date`, so new upstream strings may be untranslated/fuzzy elsewhere unless merge/update completed.
- Any drift in placeholders (`%1`), punctuation, or context (`msgctxt`) can cause incorrect rendering or ambiguity.
- Obsolete (`#~`) entries may hide removed/renamed UX concepts; reactivation without source validation would be risky.

**Study notes**
- Confirm pluralized entries when present against Ukrainian grammar rules and placeholder ordering.
- Spot-check high-impact strings tied to destructive/confirmation flows (unsaved changes, reset/apply actions).
- Compare current active entries vs `#~` block to understand UX evolution (older view modes, intro/help flows).

