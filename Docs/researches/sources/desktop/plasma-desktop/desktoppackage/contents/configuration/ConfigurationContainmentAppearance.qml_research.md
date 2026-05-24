# Research: sources/desktop/plasma-desktop/desktoppackage/contents/configuration/ConfigurationContainmentAppearance.qml

Source group: `group-011784-cbf6f1ee7965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `AboutPlugin.qml`
- **Purpose:** Provides the “About” page inside applet configuration, adapted from `Kirigami.AboutPage` to read `Plasmoid.metaData` (`KPluginMetadata`-style fields).
- **Important symbols/config:** `page.metaData`, `personDelegate` for authors/contributors/translators, `licenseComponent` (`Kirigami.OverlaySheet`) opened asynchronously via `incubateObject`, icon path resolution via `StandardPaths.locate`.
- **Dependencies:** QtQuick/Controls/Layouts, `org.kde.kcmutils` (`SimpleKCM`), `org.kde.kirigami`, `org.kde.plasma.plasmoid`, `QtCore` (`StandardPaths`), KDE i18n calls.
- **Integration role:** Opened from configuration category list (the “About” category in `AppletConfiguration.qml`); read-only metadata UI with external links (`mailto:`, website, bug report).
- **Risks:** Assumes metadata fields are present/typed (`authors`, `licenseText`, etc.); icon resolution for absolute metadata paths depends on expected plasmoid install layout; external URL launch is trust-sensitive.
- **Study notes:** Key contract is metadata schema (`name`, `version`, `license`, contributors arrays). Track Plasma 7 migration notes if this page is replaced by a shared component.

## `AppletConfiguration.qml`
- **Purpose:** Main generic applet configuration shell: category sidebar, page stack navigation, change detection, apply/ok/cancel behavior, unsaved-change prompts.
- **Important symbols/config:** `saveConfig()`, `isConfigurationChanged()`, `settingValueChanged()`, `open(item)`, `pushReplace(...)`; `wasConfigurationChangedSignalSent` compatibility flag; `globalAppletConfigModel` (adds keyboard shortcuts); `configDialogFilterModel` filtering on `ConfigModel.VisibleRole`.
- **Dependencies:** `configDialog` context object, `Plasmoid.configuration` (`KConfigPropertyMap`), `KItemModels.KSortFilterProxyModel`, Kirigami app shell/prompt dialog, `ConfigCategoryDelegate`.
- **Integration role:** Central orchestrator for most configuration pages (`ConfigurationShortcuts`, plugin-provided pages, `AboutPlugin`); containment variant extends it (`ContainmentConfiguration.qml`).
- **Risks:** Dynamic signal wiring on `currentItem` can accumulate if page lifetimes/signals are unusual; loose equality/string fallback in change checks can hide type-sensitive diffs; legacy `settingValueChanged()` compatibility path may keep third-party behavior brittle until Plasma 7 cleanup.
- **Study notes:** Core protocol is `cfg_<key>` properties + optional `saveConfig()` + optional `unsavedChanges`/`configurationChanged` signals on pages.

## `ConfigCategoryDelegate.qml`
- **Purpose:** Sidebar entry delegate for config categories (icon + wrapped label), with accessibility and highlighted-state behavior.
- **Important symbols/config:** `signal activated()`, `highlighted`-driven focus and style, `Accessible.PageTab` metadata, click guard (`if highlighted return`).
- **Dependencies:** QtQuick Controls `ItemDelegate`, Kirigami icon/theme units, `Window.active` for active-window styling.
- **Integration role:** Used by repeaters in `AppletConfiguration.qml` to render selectable category tabs.
- **Risks:** Accessibility name/description depend on model fields existing; focus tied to `highlighted` may create surprising keyboard focus jumps if highlight logic changes.
- **Study notes:** Minimal component, but critical for keyboard/screen-reader consistency in config navigation.

## `ConfigurationContainmentActions.qml`
- **Purpose:** UI to manage containment mouse/wheel action bindings and associated action plugins.
- **Important symbols/config:** `prettyStrings` mapping raw trigger/modifier tokens to localized labels; `saveConfig()` calls `currentContainmentActionsModel.save()`; three aligned repeaters for trigger, plugin combo, and row actions; add-action input at bottom.
- **Dependencies:** `configDialog.currentContainmentActionsModel`, `configDialog.containmentActionConfigModel`, custom `MouseEventInputButton`, `KCM.SimpleKCM`.
- **Integration role:** One of the global containment config pages (wired by `ContainmentConfiguration.qml`).
- **Risks:** Depends on synchronized row indexing across multiple repeaters; model API assumptions (`update/remove/showConfiguration/append`) are strong and undocumented in-file.
- **Study notes:** Data model is authoritative; QML primarily formats/edit-dispatches trigger/plugin tuples.

## `ConfigurationContainmentAppearance.qml`
- **Purpose:** Containment appearance page for layout plugin + wallpaper plugin selection and wallpaper plugin-specific config UI.
- **Important symbols/config:** `unsavedChanges`, `saveConfig()`, `checkUnsavedChanges()`, `main.sourceFile` + `loadSourceFile()` dynamic component loading, temporary component workaround to pre-seed only supported `cfg_*` props, containment-switch warning page (`switchContainmentWarning`).
- **Dependencies:** `configDialog` (`currentWallpaper`, `wallpaperConfiguration`, `applyWallpaper`, containment models), `Plasmoid.wallpaperGraphicsObject.configuration`, `NewStuff.Button`.
- **Integration role:** Primary containment visual configuration page; emits/propagates change signals used by parent apply flow in `AppletConfiguration.qml`.
- **Risks:** Dynamic component creation/replacement and temporary object probing can fail on malformed plugin UIs; workaround complexity indicates fragile third-party compatibility surface; null wallpaper config timing handled but still lifecycle-sensitive.
- **Study notes:** Most complex config page here; important pattern is compatibility bridge for third-party wallpaper plugins until Plasma 7.

## `ConfigurationShortcuts.qml`
- **Purpose:** Simple page to set applet activation global shortcut.
- **Important symbols/config:** `unsavedChanges`, `saveConfig()` writing `Plasmoid.globalShortcut`, `KeySequenceItem` with `Modifier | ModifierAndKey` pattern.
- **Dependencies:** `org.kde.kquickcontrols` (`KeySequenceItem`), Kirigami form layout, `Plasmoid`.
- **Integration role:** Injected as global “Keyboard Shortcuts” category by `AppletConfiguration.qml`.
- **Risks:** Single-setting page; risk is mainly shortcut conflict/user environment handling outside this QML.
- **Study notes:** Canonical example of page-level `unsavedChanges` contract consumed by parent shell.

## `ContainmentConfiguration.qml`
- **Purpose:** Containment-specific wrapper around generic applet config shell.
- **Important symbols/config:** Sets `isContainment: true`, custom min/preferred geometry, overrides `globalConfigModel` with containment categories.
- **Dependencies:** Inherits `AppletConfiguration`; `ConfigModel`/`ConfigCategory` definitions for `ConfigurationContainmentAppearance.qml` and `ConfigurationContainmentActions.qml`.
- **Integration role:** Entry point for containment config dialog, selecting containment-tailored category set.
- **Risks:** Hardcoded category sources; missing files or renamed pages break startup routing.
- **Study notes:** Thin composition layer; behavior mostly inherited.

## `MouseEventInputButton.qml`
- **Purpose:** Reusable button that captures next mouse click/wheel gesture and converts it to action trigger string.
- **Important symbols/config:** `eventString`, checkable capture mode, `MouseArea` handlers (`onClicked`, `onWheel`), duplicate/availability checks via model (`isTriggerUsed`), calls to model conversion helpers (`mouseEventString`, `wheelEventString`).
- **Dependencies:** `configDialog.currentContainmentActionsModel` API and Qt mouse/wheel event data.
- **Integration role:** Used in containment actions page for editing and adding trigger bindings.
- **Risks:** Direct dependency on global `configDialog` object; capture UX can be confusing if trigger rejected (silent no-op except staying in capture mode logic path).
- **Study notes:** Encapsulates trigger-capture semantics; model decides validity and canonical encoding.

## `PanelConfiguration.qml`
- **Purpose:** Full panel settings UI (position, alignment, size mode, visibility, opacity, floating, thickness, focus shortcut, clone/delete/add items).
- **Important symbols/config:** `panelConfiguration` required property, `vertical` orientation derivation, `panelRuler` integration (`Ruler` component), multiple `PanelRepresentation` previews + combobox controls, multi-screen edge indicators via `Instantiator` and `PlasmaCore.Dialog`, panel actions (`clonePanelTo`, `fixUnsupportedConfiguration`, `internalAction("remove"/"configure")`).
- **Dependencies:** `panel`/`plasmoid`/`configDialog` context objects, PlasmaCore/Panel enums, Kirigami/PC3/PlasmaExtras, local `panelconfiguration` imports (`Ruler`, `PanelRepresentation`).
- **Integration role:** Dedicated richer configuration surface for Plasma panels (not generic applet KCM pattern).
- **Risks:** High coupling to runtime panel shell objects and screen geometry; many direct writes to live panel properties mean immediate side effects; keyboard/focus transfer logic across dialogs/windows is complex and potentially fragile.
- **Study notes:** This is a live editor, not deferred `cfg_*` form. Understanding external context properties (`panel`, `configDialog`, helper components) is essential before refactoring.

## `ShellContainmentConfiguration.qml`
- **Purpose:** Standalone window to manage/move panels and desktops across screens.
- **Important symbols/config:** `Kirigami.AbstractApplicationWindow` with explanatory header, close footer, `ScrollablePage` containing `Flow` + `Repeater` bound to `ShellContainmentModel`, delegate from `shellcontainmentconfiguration/Delegate`.
- **Dependencies:** `ShellContainmentModel` (context/model provider), local delegate import path, Kirigami and QtQuick controls.
- **Integration role:** Higher-level shell management UI distinct from single-applet/panel config pages.
- **Risks:** Assumes model/delegate availability from runtime environment; sizing/wrapping in `Flow` may behave differently with many screens/items.
- **Study notes:** Thin window scaffold around external model+delegate logic; deeper behavior likely lives in `shellcontainmentconfiguration/Delegate.qml` and model provider code.

