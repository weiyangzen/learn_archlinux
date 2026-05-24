# Research: sources/desktop/plasma-workspace/kcms/region_language/ui/AdvancedLanguageSelectPage.qml

Source group: `group-012594-6fb020dc0a50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/region_language/ui/AdvancedLanguageSelectPage.qml`

- **Purpose**: Advanced language-order editor page for Region & Language KCM. Lets users reorder, add, replace, and remove UI languages, and previews locale-related examples (number/currency/metric/time).
- **Important symbols/configuration**:
- `KCM.ScrollViewKCM` root with `title: "Language"` and `replaceLangIndex` state for “change existing language” flow.
- `LanguageListModel` initialized via `setRegionAndLangSettings(kcm.settings, kcm)` on completion.
- Header inline warnings driven by `selectedLanguageModel.shouldWarnMultipleLang` and `selectedLanguageModel.unsupportedLanguage`.
- Main selected-language `ListView` uses drag handle (`Kirigami.ListItemDragHandle`) + buttons (`move to top`, `remove`, `change` when only one item).
- Add/replace dialog (`Kirigami.Dialog` `addLanguagesSheet`) includes `SearchField` and filtered model via `ItemModels.KSortFilterProxyModel` on `nativeName`.
- Footer shows live examples: `numberExample`, `currencyExample`, `metric`, `timeExample`.
- **Dependencies**:
- QtQuick/QQC2/Layouts; Kirigami + `org.kde.kirigami.dialogs`; `org.kde.kcmutils`; `org.kde.kitemmodels`.
- Backend plugin `kcmregionandlang` (not shown here) must provide `LanguageListModel` and `selectedLanguageModel` API (`move`, `remove`, `addLanguage`, `replaceLanguage`, warning properties, examples).
- **Integration role**:
- Loaded from `main.qml` through a `Loader` and pushed onto KCM page stack.
- Mutates shared KCM settings indirectly through model methods; UI state resets dialog title/search on close.
- **Risks/edge cases**:
- `replaceLangIndex` is transient state; any unexpected close path must reset it (mostly handled).
- Filtering only by `nativeName` may miss discoverability for users searching localized/English names differently.
- `cacheBuffer: Math.max(0, contentHeight)` can increase memory use with very large language lists.
- UX relies on backend model correctness for unsupported language detection and warning policy.
- **Study notes**:
- Good reference for Kirigami list editing patterns (drag + action buttons + placeholder + search dialog).
- Track `selectedLanguageModel` contract in C++/plugin code to fully understand persistence and apply/save semantics.

## FILE: `sources/desktop/plasma-workspace/kcms/region_language/ui/main.qml`

- **Purpose**: Top-level Region & Language KCM page. Shows configurable locale categories, system status messages during locale generation/install, and routes to specialized subpages (language, binary dialect, locale selectors).
- **Important symbols/configuration**:
- Root `KCM.ScrollViewKCM` bound to `kcm.enabled`; size hints via `Kirigami.Units.gridUnit`.
- Message header with multiple `Kirigami.InlineMessage` blocks:
- “take effect next login” + optional restart action (`kcm.reboot()`).
- generation/install lifecycle messages (`dontShutdownMsg`, `installFontMsg`, `manualInstallMsg`, `installSuccessMsg`, `encountedErrorMsg`).
- `Connections { target: kcm }` handles events like `onStartGenerateLocale`, `onGenerateFinished`, `onTakeEffectNextTime`, `onEncountedError`.
- Main `ListView` over `kcm.optionsModel`; `Modify…` action pushes one of:
- `AdvancedLanguageSelectPage.qml` (`languageSelectPage` loader),
- inline binary dialect page (`BinaryDialectModel`, radio delegates),
- inline locale list page (`LocaleListModel`, `KSortFilterProxyModel`, searchable subtitle delegates).
- Locale selection maps `SettingType.*` to specific `kcm.settings` fields; “Default” triggers `kcm.unset(setting)`.
- **Dependencies**:
- QtQuick/QQC2/Layouts, Kirigami, KCM Utils, `org.kde.kitemmodels`, `kcmregionandlang`.
- Requires backend objects/enums: `kcm`, `kcm.settings`, `kcm.optionsModel`, `SettingType`, `BinaryDialectModel`, `LocaleListModel`.
- **Integration role**:
- Navigation hub for the KCM: manages stack depth with `kcm.push()`/`kcm.takeLast()` and recenters UI to root on save/defaults/load.
- Orchestrates user messaging around backend locale generation and package/font installation workflow.
- **Risks/edge cases**:
- Event names/messages include typo `encounted` (likely mirrored backend signal); fragile if API spelling changes.
- Repetitive stack-pop loops appear in several handlers; behavior depends on consistent `kcm.depth` semantics.
- `title` binding inside locale page mutates model state (`selectedConfig`) as side effect; coupling title evaluation to logic can surprise maintainers.
- Comparison against `i18n("Default")` for sentinel default locale is translation-sensitive unless backend guarantees exact localized string.
- **Study notes**:
- This file is the best entry point for understanding user flow and backend signal contract.
- Follow up by inspecting C++ model/signal definitions to confirm state lifecycle, persistence timing, and install/generation error paths.

