# Research: sources/desktop/kwin/po/tok/kcm_kwinrules.po

Source group: `group-011193-f2353be227bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/kwin/po/tok/kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/tok/kcm_kwinrules.po)

- **Purpose**
  - Toki Pona (`Language: tok`) localization catalog for KWin’s Window Rules KCM (`kcm_kwinrules`), covering rule creation/editing UI, matching modes, tooltips, and import/export actions.
  - Maps upstream `msgid` strings to `msgstr` translations used at runtime by KDE i18n.

- **Important symbols/configuration**
  - PO header metadata: `Project-Id-Version: kwin`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2024-07-07`, `X-Generator: Lokalize`.
  - `Plural-Forms: nplurals=2; plural=n != 1;` controls plural selection for entries like `"%1 selected"` and `"After %1 seconds"`.
  - Extensive use of `msgctxt` (e.g., `@item:inlistbox`, `@info:tooltip`) to disambiguate same-source strings.
  - Source anchors (`rulesmodel.cpp`, `optionsmodel.cpp`, `ui/*.qml`) show coverage across both C++ model logic and QML UI text.

- **Dependencies**
  - GNU gettext PO workflow and KDE KI18n extraction/lookup.
  - Upstream source string stability in `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, and QML files.
  - Translation tooling (Lokalize) and KDE l10n QA process (`#, fuzzy` markers).

- **Integration role**
  - Supplies locale-specific UI text when KWin Rules KCM is displayed in Toki Pona.
  - Falls back to English/default strings where `msgstr` is empty or still fuzzy.
  - Acts as part of KDE’s packaged translation assets for `kwin`.

- **Risks / quality signals**
  - Many untranslated entries (`msgstr ""`) and fuzzy entries indicate partial localization; user-facing mixed-language UI is likely.
  - `PO-Revision-Date` (2024) is older than template creation (2026), suggesting catalog lag behind current source strings.
  - Terminology consistency risk for specialized concepts (focus stealing prevention, compositing, adaptive sync, geometry restrictions) due to missing translations.

- **Study notes**
  - Prioritize translating high-frequency UI controls first: add/edit/delete/import/export, match modes, and property action modes (`Apply initially`, `Force`, `Remember`, etc.).
  - Resolve all `#, fuzzy` entries before filling remaining empty `msgstr` to reduce ambiguity debt.
  - Validate plural behavior and short UI labels in-context in QML screens (`OptionsComboBox.qml`, `RulesEditor.qml`) after updates.

