# Research: sources/desktop/kwin/src/kcms/rules/kcm_kwinrules.json

Source group: `group-011270-2e044678e20c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/kcms/rules/CMakeLists.txt`
- Purpose: Builds the KWin “Window Rules” KCM backend objects and QML KCM plugin target.
- Important symbols/configuration: `TRANSLATION_DOMAIN="kcm_kwinrules"`, `KCMRULES`, static PIC target `KWinRulesObjects`, optional `KWIN_BUILD_X11` XCB libs, optional `KWIN_BUILD_ACTIVITIES` Plasma Activities link.
- Dependencies: Qt Quick, KF6 KCM/I18n/KCMUtilsQuick/WindowSystem/XmlGui/ColorScheme, optional XCB and Activities.
- Integration role: Central build wiring for rule models (`optionsmodel`, `ruleitem`, `rulesmodel`, `rulebookmodel`) plus shared core sources (`rules.cpp`, settings, utils), then packaged via `kcmutils_add_qml_kcm(kcm_kwinrules ...)`.
- Risks: Feature flags (`KWIN_BUILD_X11`, `KWIN_BUILD_ACTIVITIES`) change behavior/ABI surface; missing optional deps can silently alter UI capabilities.
- Study notes: Good entry point for understanding compile-time platform branches and link-time coupling.

### `sources/desktop/kwin/src/kcms/rules/Messages.sh`
- Purpose: Extracts translatable strings into `kcm_kwinrules.pot`.
- Important symbols/configuration: Uses `$XGETTEXT` over `*.cpp`, `*.h`, `*.qml`; output path `$podir/kcm_kwinrules.pot`.
- Dependencies: KDE translation tooling environment variables.
- Integration role: i18n extraction hook for this KCM.
- Risks: Uses backticks and `find` expression without grouping; usually fine, but shell portability/spacing issues can bite in atypical trees.
- Study notes: Confirms translation scope includes both C++ and QML.

### `sources/desktop/kwin/src/kcms/rules/kcm_kwinrules.json`
- Purpose: Plugin metadata for System Settings registration/discovery.
- Important symbols/configuration: `KPlugin` name/description translations, icon, bug URL, category keywords, parent category `windowmanagement`, `X-KDE-Weight: 40`, `X-DocPath`, and `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`.
- Dependencies: KDE plugin loader/System Settings metadata conventions.
- Integration role: Controls UI placement, searchability, and localized presentation.
- Risks: Platform visibility says Wayland-only while code still contains X11-oriented logic; potential UX mismatch depending on deployment expectations.
- Study notes: Useful for product-level behavior (where shown, under what platform) independent of code paths.

### `sources/desktop/kwin/src/kcms/rules/kcmrules.cpp`
- Purpose: KCM controller: lifecycle (`load/save`), rule CRUD, import/export, argument parsing, and window-property-driven rule bootstrap.
- Important symbols/configuration: `KCMKWinRules`, `parseArguments`, async DBus calls to `org.kde.KWin` (`getWindowInfo`, reload signal), `findRuleWithProperties`, `fillSettingsFromProperties`.
- Dependencies: `RuleBookModel`, `RulesModel`, `RuleSettings`, KConfig, Qt DBus, i18n.
- Integration role: Bridge between UI model layer and persisted rulebook; also integrates with KWin runtime via DBus.
- Risks:
  - `importFromFile()`: if `deleteRule=true` and no matching description found, `newIndex` stays `-2` then `removeRow(-2)` attempted.
  - `exportToFile()`: bounds check uses `index > rowCount()` (should be `>=`), so `index == rowCount()` can slip through.
  - `fillSettingsFromProperties()`: final line sets `setTagmatch(Rules::UnimportantBoolMatch)` after `setHastransientparent(...)`; likely wrong field/method pairing.
- Study notes: Matching/scoring logic is core behavior for “detect existing rule vs create new” and worth line-by-line validation against legacy dialog behavior.

### `sources/desktop/kwin/src/kcms/rules/kcmrules.h`
- Purpose: Public interface for the KCM controller exposed to QML.
- Important symbols/configuration: QML-facing `Q_PROPERTY` for `ruleBookModel`, `rulesModel`, `editIndex`; invokables for CRUD/import/export; overrides `load/save`.
- Dependencies: `KQuickConfigModule`, `RuleBookModel`, `RulesModel`.
- Integration role: Defines the API boundary the QML UI consumes.
- Risks: Lifetime/state coupling via raw pointers and `QPersistentModelIndex` requires model-reset discipline (handled in cpp but still sensitive).
- Study notes: Use as map of user actions routed into backend methods.

### `sources/desktop/kwin/src/kcms/rules/optionsmodel.cpp`
- Purpose: Generic options list model and rule-policy option handling.
- Important symbols/configuration: `OptionsModel::Data`, roles (`display`, `value`, `optionType`, `bitMask`), `useFlags` mode, `allOptionsMask`, `RulePolicy` types/options.
- Dependencies: Qt model APIs, `Rules` enums, i18n.
- Integration role: Backing model for selectable values (window types, placement, layers, policy choices).
- Risks: `allOptionsMask()` uses `mask += bitMask(index)`; works for disjoint bits but semantically should be bitwise OR.
- Study notes: Key place for understanding how UI selections map to stored scalar/bitmask values.

### `sources/desktop/kwin/src/kcms/rules/optionsmodel.h`
- Purpose: Declarations for reusable options model and policy-specialized subclass.
- Important symbols/configuration: `OptionType` (`Normal`, `Exclusive`, `SelectAll`), `OptionsRole` enum, `RulePolicy::Type` and `policyKey()` contract.
- Dependencies: `rules.h`, Qt model/types.
- Integration role: Shared typed interface used by `RuleItem`/`RulesModel` for both property values and policy values.
- Risks: Public `m_data` is mutable from outside, weakening encapsulation invariants.
- Study notes: `policyKey()` naming (`<key>match`, `<key>rule`) is central to reading/writing `RuleSettings`.

### `sources/desktop/kwin/src/kcms/rules/rulebookmodel.cpp`
- Purpose: List model wrapper over persistent rulebook (`RuleBookSettings` + `RuleSettings` instances).
- Important symbols/configuration: roles `display` (description) and `isEnabled`; row insertion/removal/move; `load/save`; `copySettingsTo`.
- Dependencies: `RuleBookSettings`, `RuleSettings`, Qt model signals.
- Integration role: Canonical source for list of rules shown in the KCM and saved to config.
- Risks:
  - `removeRows()`: removes `row + i` while list shrinks, risking skipped/wrong removals for `count > 1`.
  - `rowCount()` ignores valid parent and always returns count (non-fatal for list models but non-idiomatic).
- Study notes: `copySettingsTo()` clones through KConfigSkeleton item properties, preserving schema-driven behavior.

### `sources/desktop/kwin/src/kcms/rules/rulebookmodel.h`
- Purpose: API for rulebook list model.
- Important symbols/configuration: role IDs (`DescriptionRole`, `EnabledRole`), row ops, per-row accessor/mutators, persistence hooks.
- Dependencies: `rulebooksettings.h`, `rulesettings.h`.
- Integration role: Contract consumed by `KCMKWinRules` and likely QML list views.
- Risks: Methods assume valid indices via `Q_ASSERT`; release builds rely on caller correctness.
- Study notes: Keep in sync with cpp role names (`display`, `isEnabled`) used by QML bindings.

### `sources/desktop/kwin/src/kcms/rules/ruleitem.cpp`
- Purpose: Per-rule-field state container (enabled/value/policy/options/suggestion) with type normalization.
- Important symbols/configuration: `RuleItem::Type`, flags (`AlwaysEnabled`, `SuggestionOnly`, etc.), `typedValue()` coercion including `NetTypes` mask normalization and string trimming.
- Dependencies: `RulePolicy`, `OptionsModel`, Qt core types.
- Integration role: Core unit manipulated by `RulesModel`; mediates between UI edits and config-ready values.
- Risks: `NetTypes` normalization assumes `m_options` presence for all mask operations; currently satisfied by setup, but implicit coupling.
- Study notes: `SuggestionOnly` + `processSuggestion()` path is how window-detection helper fields update real matching fields.

### `sources/desktop/kwin/src/kcms/rules/ruleitem.h`
- Purpose: Declaration of rule field abstraction and metadata.
- Important symbols/configuration: type/flag enums, options/policy interfaces, `reset()` lifecycle.
- Dependencies: `optionsmodel.h`, Qt icon/variant/flags.
- Integration role: Typed domain model driving editor row behavior (editable/selectable/warning-affecting).
- Risks: Non-`QObject` class with Q_ENUM macros is fine here but limits signal-driven granularity to parent model updates.
- Study notes: Flags provide most UX semantics; trace them in `populateRuleList()` for behavior understanding.

### `sources/desktop/kwin/src/kcms/rules/rulesmodel.cpp`
- Purpose: Main editable model of all rule properties, their policies, options, warnings, and property-detection suggestions.
- Important symbols/configuration: `populateRuleList()` (defines full schema + sections), `setSettings()`/`writeToSettings()`, warning calculators, DBus detection (`queryWindowInfo`), virtual desktop DBus fetch, option model builders (types/desktops/activities/placement/focus/colors/layer).
- Dependencies: `RuleItem`, `RuleSettings`, Qt DBus/QML, KColorSchemeManager, KWindowSystem, optional KActivities.
- Integration role: Translates between UI row-level edits and underlying `RuleSettings`; drives dynamic data and user guidance.
- Risks:
  - `opacityWarning()`: inactive branch checks `opacityActive->policy()` instead of `opacityInactive->policy()`.
  - Heavy constructor population and many hard-coded keys increase regression risk when schema keys change.
  - Uses DBus async updates; UI must tolerate stale/late suggestion/desktop data.
- Study notes: This file is the behavior center; start with `populateRuleList()` then `setData()/writeToSettings()` then warning and DBus flows.

### `sources/desktop/kwin/src/kcms/rules/rulesmodel.h`
- Purpose: Interface for the main rules editor model exposed to QML.
- Important symbols/configuration: role enum (`KeyRole`, `EnabledRole`, `PolicyRole`, `SuggestedValueRole`, etc.), properties (`description`, `warningMessages`), signals for suggestions/errors/desktop updates.
- Dependencies: `ruleitem.h`, `rules.h`, `rulesettings.h`, `virtualdesktopsdbustypes.h`, optional Activities consumer.
- Integration role: Declares editing/query surface consumed by UI and controller (`KCMKWinRules`).
- Risks: Large role surface means QML-role mismatch bugs are easy if role names/IDs drift.
- Study notes: Use alongside cpp `roleNames()` to verify bindings and expected role payload types.

