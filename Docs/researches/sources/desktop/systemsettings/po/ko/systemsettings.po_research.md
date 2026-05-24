# Research: sources/desktop/systemsettings/po/ko/systemsettings.po

Source group: `group-017600-1aa1c4ed3087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/ko/systemsettings.po`

- **Purpose**
  - Korean localization catalog for KDE `systemsettings` (and related `Info Center` strings), mapping English `msgid` UI text to Korean `msgstr`.

- **Important symbols / configuration**
  - Header metadata defines catalog identity and workflow:
    - `Project-Id-Version: systemsettings`
    - `POT-Creation-Date: 2026-04-25`
    - `PO-Revision-Date: 2026-02-03`
    - `Language: ko`, `X-Generator: Lokalize`
  - Plural rule: `Plural-Forms: nplurals=1; plural=0;` (Korean uses single plural form index).
  - `#, kde-format` indicates KDE i18n formatting/placeholder handling.
  - `msgctxt` used to disambiguate identical source strings (e.g., translator identity fields, button semantics).
  - Placeholder-bearing strings (`%1`, `:q:`) must preserve tokens exactly.

- **Dependencies**
  - GNU gettext PO toolchain semantics (`msgid/msgstr`, obsolete `#~`, fuzzy markers).
  - KDE localization stack (KI18n / ECM gettext integration) consuming this catalog at runtime/build.
  - Source references (`app/*.cpp`, `app/qml/*.qml`, `runner/*.cpp`) tie entries to code locations.

- **Integration role**
  - Provides Korean UI text for:
    - Main app identity and descriptions (`System Settings`, `Info Center`).
    - Module lifecycle actions (apply/discard/reset/relaunch).
    - QML navigation/search labels.
    - KRunner module discovery description.
  - Obsolete entries (`#~`) preserve translation history for removed/changed upstream strings.

- **Risks**
  - **Template drift**: `PO-Revision-Date` predates `POT-Creation-Date`, so new/changed upstream strings may be untranslated or outdated.
  - **Token integrity risk**: mistranslating/removing `%1` or `:q:` would break runtime formatting/search hint behavior.
  - **Context sensitivity**: wrong handling of `msgctxt` can cause semantically incorrect translations.
  - **Fuzzy/obsolete noise**: large legacy block can hide active translation gaps during maintenance.

- **Study notes**
  - Prioritize verification of active (non-`#~`) entries referenced by:
    - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`, `runner/systemsettingsrunner.cpp`.
  - Audit placeholder strings first (`%1`, `:q:`), then action labels and confirmation dialogs (high UX impact).
  - Review whether any fuzzy/obsolete entries now reappear in current POT to recover prior translations quickly.

