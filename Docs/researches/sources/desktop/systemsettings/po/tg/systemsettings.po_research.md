# Research: sources/desktop/systemsettings/po/tg/systemsettings.po

Source group: `group-017642-736c318ada4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/systemsettings/po/tg/systemsettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/systemsettings/po/tg/systemsettings.po)

- **Purpose**
  - Tajik (`tg`) localization catalog for KDE System Settings / Info Center UI strings.
  - Maps English `msgid` text (from code/QML) to Tajik `msgstr` translations.

- **Important symbols / configuration**
  - PO header metadata:
    - `Project-Id-Version: systemsettings`
    - `POT-Creation-Date: 2026-04-25`
    - `PO-Revision-Date: 2021-09-09` (notably older than template date)
    - `Plural-Forms: nplurals=2; plural=n != 1;`
    - `X-Generator: Lokalize 21.08.1`
  - Context and formatting markers:
    - `msgctxt` used to disambiguate same text in different UI contexts.
    - `#, kde-format` indicates KDE formatting/i18n handling.
    - `#, fuzzy` marks uncertain/outdated translations needing review.
  - Obsolete history:
    - `#~` entries preserve removed/old strings for translator reference; not active at runtime.
  - Gaps visible in this snapshot:
    - Several `msgstr ""` untranslated entries remain (for current active strings).

- **Dependencies**
  - GNU gettext PO tooling (`msgfmt`, merge/update workflows).
  - KDE i18n stack (KI18n/ECM translation extraction and runtime loading).
  - Source linkage via references like `app/main.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`.

- **Integration role**
  - Provides Tajik UI text for app shell, module navigation, actions, and runner descriptions.
  - Covers both C++ and QML surfaces (dialogs, buttons, search/empty states, sidebar labels).
  - Acts as locale resource consumed when user language is Tajik.

- **Risks / quality concerns**
  - **Staleness risk:** template updated in 2026 while translation revision is from 2021, so newer strings may be untranslated or semantically outdated.
  - **Incomplete localization:** empty `msgstr` values cause English fallback in Tajik UI.
  - **Fuzzy entries:** can ship with imperfect wording unless reviewed/confirmed.
  - **Terminology drift:** strings like “System Settings”, “Info Center”, “System Information” need consistent terminology across updated and legacy entries.

- **Study notes**
  - Prioritize audit of active untranslated/fuzzy messages first (ignore `#~` unless reviving old wording).
  - Validate placeholders and punctuation exactly (`%1`, ellipsis style, sentence breaks).
  - Run translation checks (`msgfmt --check`) and compare with current upstream POT to close 2021→2026 delta.
  - Review context-heavy strings (`msgctxt` tagged actions/buttons) in UI to avoid ambiguous translations.

