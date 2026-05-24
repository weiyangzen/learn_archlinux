# Research: sources/desktop/systemsettings/po/bg/systemsettings.po

Source group: `group-017557-00ab890d5059`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/bg/systemsettings.po`

### Purpose
Bulgarian (`bg`) gettext PO catalog for KDE `systemsettings`/`kinfocenter` UI text. It localizes user-visible strings from C++ and QML sources (app shell, module view, sidebar, runner, and dialogs).

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-29`
  - `Language: bg`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 26.03.70`
- Translator identity fields via context keys:
  - `msgctxt "NAME OF TRANSLATORS"`
  - `msgctxt "EMAIL OF TRANSLATORS"`
- Context-sensitive entries use `msgctxt` (e.g., no-search-results, button semantics, accessibility text).

### Dependencies
- GNU gettext PO format and KDE i18n extraction pipeline.
- Consumes source references from:
  - C++: `app/main.cpp`, `ModuleView.cpp`, `SettingsBase.cpp`, `SidebarMode.cpp`, `ExternalAppModule.cpp`, runner.
  - QML/UI: `IntroPage.qml`, `CategoriesPage.qml`, `SubCategoryPage.qml`, `HamburgerMenuButton.qml`, `externalModule.ui`.
- Runtime integration relies on KDE Frameworks i18n loading correct locale catalog.

### Integration Role
- Provides localized labels, actions, prompts, and descriptions for:
  - App identity (`System Settings`, `Info Center`)
  - Navigation (`Back`, `Show menu`, `Sidebar`, `Most Used`)
  - State/actions (`Apply Settings`, reset/discard warnings)
  - CLI/help text (module listing/options)
  - KRunner module discovery description
- Supports both interactive GUI flows and command/help output.

### Risks
- Translation quality/semantic drift in some strings can mislead users:
  - Runner description references “Plasma widgets” instead of system settings modules.
  - Minor grammar/typo issues in unsaved-changes text.
  - “Automatically launched” translated with wording closer to “reloaded.”
- Brand consistency risk between `Info Center` and `System Settings` terms if not intentionally distinct in UX.
- If source strings changed after `PO-Revision-Date`, untranslated/fuzzy gaps may appear (not visible in this excerpt).

### Study Notes
- Validate high-impact action prompts first (apply/discard/reset), since mistranslation can affect user decisions.
- Compare `msgctxt` entries carefully; same English `msgid` can require different Bulgarian wording by context.
- Check runner and CLI strings separately from GUI copy; terminology should stay consistent with module discovery behavior.

