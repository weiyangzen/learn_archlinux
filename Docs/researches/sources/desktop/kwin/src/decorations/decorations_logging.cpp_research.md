# Research: sources/desktop/kwin/src/decorations/decorations_logging.cpp

Source group: `group-011250-eb930ed2306e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/decorations/decoratedwindow.cpp`
- Purpose: Implements `DecoratedWindowImpl`, the runtime adapter between KWin `Window` state/actions and the KDecoration3 decorated-window private API.
- Important symbols/configuration: constructor signal wiring; macro-based delegate getters/actions; tooltip timers (`m_toolTipWakeUp`, `m_toolTipFallAsleep`); queued ops in `requestClose()` and maximize toggle; `adjacentScreenEdges()` from requested `Tile`.
- Dependencies: KWin `Window`, `Workspace`, `options`, `DecorationPalette`, `Tile`; KDecoration3 `DecoratedWindow`/`Decoration`; Qt `QToolTip`, `QStyle`, `QMenu`, `QMetaObject`.
- Integration role: feeds decoration plugins live window metadata (caption/icon/palette/scales/menu info), and routes user decoration requests back into core window operations.
- Risks: shading is effectively unsupported (`isShadeable/isShaded` false, `requestToggleShade` empty); heavy reliance on `isDeleted()` guards to avoid use-after-delete windows; async queued operations can reorder relative to immediate state changes.
- Study notes: trace `Window::invalidateDecoration()`, `Window::setDecoratedWindow()`, and plugin-side expectations for maximize/minimize naming (`isMaximizeable` vs `isMaximizable`) when debugging mismatches.

## `sources/desktop/kwin/src/decorations/decoratedwindow.h`
- Purpose: Declares `DecoratedWindowImpl` as `QObject + KDecoration3::DecoratedWindowPrivateV4` implementation.
- Important symbols/configuration: full override surface for decoration-facing state and requests; private slot `delayedRequestToggleMaximization`; tooltip state fields.
- Dependencies: `options.h`, KDecoration3 private decorated-window interface, Qt object/timer types.
- Integration role: ABI contract that decoration plugins consume indirectly through KDecoration3 internals.
- Risks: broad override set means API version drift in KDecoration3 can break build/behavior; `Window *m_window` lifetime coupling must stay valid through teardown.
- Study notes: compare interface version (`V4`) with current KDecoration3 headers in tree when porting.

## `sources/desktop/kwin/src/decorations/decorationbridge.cpp`
- Purpose: Loads/configures decoration plugins and creates decoration/client/settings objects for KWin.
- Important symbols/configuration: plugin constants (`org.kde.kdecoration3`, config group `org.kde.kdecoration2`, defaults/fallback); `migrateAuroraeTheme()` rewrite; `readNoPlugin()`, `readTheme()`, `readDecorationOptions()`; `reconfigure()` and `recreateDecorations()`.
- Dependencies: KPluginFactory/MetaData, KDecoration3 bridge/settings/decorations, KWin `Workspace`, `Window`, Wayland server decoration manager, Qt metaobject reflection.
- Integration role: central decoration lifecycle manager; decides server-side decoration default mode; instantiates per-window decoration and per-system decoration settings.
- Risks: plugin reload path has TODO for unloading old plugin; reconfigure toggles global behavior and may cause broad invalidation churn; config key namespace mismatch (`kdecoration3` plugin id vs `kdecoration2` config group) is intentional legacy but easy to misread.
- Study notes: inspect plugin metadata schema (recommended border size/themes) and callers of `supportInformation()` for diagnostics workflow.

## `sources/desktop/kwin/src/decorations/decorationbridge.h`
- Purpose: Public declaration of KWin decoration bridge (`KDecoration3::DecorationBridge` subclass).
- Important symbols/configuration: `init()`, `reconfigure()`, `createDecoration()`, `createClient()`, `settings()`, `metaDataLoaded` signal; cached plugin/theme/settings state.
- Dependencies: KDecoration3 private bridge API, `KPluginFactory`, Qt object/signals.
- Integration role: shared singleton-like service reached via `Workspace::decorationBridge()`.
- Risks: mutable shared state (`m_factory`, `m_settings`, theme/plugin strings) controls all windows; misuse before `init()` can leave bridge partially configured.
- Study notes: follow all callers of `hasPlugin()` and `showToolTips()` to understand behavior gating.

## `sources/desktop/kwin/src/decorations/decorationpalette.cpp`
- Purpose: Provides decoration color/palette resolution with live config watching and legacy fallback behavior.
- Important symbols/configuration: ctor normalizes `"kdeglobals"`; `KConfigWatcher` -> `update()`; dual model (`ModernColors` via `KColorScheme::Header` vs `LegacyColors` from `[WM]` entries).
- Dependencies: KDE config/color stack (`KSharedConfig`, `KConfigGroup`, `KColorScheme`, `KConfigWatcher`), Qt `QPalette/QColor`.
- Integration role: supplies `Window`/decoration palette values consumed by `DecoratedWindowImpl::color()` and palette getters.
- Risks: inactive title color fallback appears to read default from itself (`inactiveBackground` default `m_legacyColors->inactiveTitleBarColor`) which may be unintended; `isValid()` always true hides load/parse failures.
- Study notes: verify legacy fallback semantics against historical KWin behavior if theme color anomalies appear.

## `sources/desktop/kwin/src/decorations/decorationpalette.h`
- Purpose: Declares `DecorationPalette` QObject API and internal modern/legacy color storage.
- Important symbols/configuration: `color()`, `palette()`, `changed()` signal; `LegacyColors` and `ModernColors` structs; watched config pointer.
- Dependencies: KDecoration3 color enums, KDE color/config classes, Qt palette/watcher types.
- Integration role: encapsulates color-source abstraction for decoration rendering code.
- Risks: optional legacy branch increases branching complexity; no explicit invalid-state signaling beyond always-true `isValid()`.
- Study notes: map emitted `changed()` consumers to confirm palette update propagation chain.

## `sources/desktop/kwin/src/decorations/decorations_logging.cpp`
- Purpose: Defines logging category instance for decorations subsystem.
- Important symbols/configuration: `Q_LOGGING_CATEGORY(KWIN_DECORATIONS, "kwin_decorations", QtWarningMsg)`.
- Dependencies: Qt logging framework.
- Integration role: shared category used by bridge/plugin loading paths for debug/warning output.
- Risks: default threshold `QtWarningMsg` suppresses debug unless category rules are overridden.
- Study notes: use `QT_LOGGING_RULES`/KWin logging config when diagnosing plugin load issues.

## `sources/desktop/kwin/src/decorations/decorations_logging.h`
- Purpose: Declares decorations logging category.
- Important symbols/configuration: `Q_DECLARE_LOGGING_CATEGORY(KWIN_DECORATIONS)`.
- Dependencies: `QDebug`, `QLoggingCategory`.
- Integration role: lightweight include for consistent subsystem logging.
- Risks: none significant; standard Qt pattern.
- Study notes: ensure single cpp definition to avoid ODR/category duplication.

## `sources/desktop/kwin/src/decorations/settings.cpp`
- Purpose: Implements decoration settings backend (`SettingsImpl`) that reads KWin config and emits KDecoration3 setting-change signals.
- Important symbols/configuration: `readSettings()`; button mapping table (`DecorationButtonType` <-> chars like `M,N,S,...`); config keys `ButtonsOnLeft/Right`, `CloseOnDoubleClickOnMenu`, `AlwaysShowExcludeFromCapture`, `BorderSizeAuto`, `BorderSize`; border-size parser `stringToSize()`.
- Dependencies: KWin `Workspace`, `VirtualDesktopManager`, `AppMenu`, `DecorationBridge`; KDE config; KDecoration3 settings; Qt font database.
- Integration role: bridges persistent config + runtime metadata (`recommendedBorderSize`) into decoration plugin-consumable settings and global appmenu visibility.
- Risks: unknown button chars are silently ignored; border-size recommendation fallback depends on plugin metadata quality; frequent `reconfigured()` emissions may trigger plugin-side expensive updates.
- Study notes: inspect config writers/UI module for button string serialization compatibility.

## `sources/desktop/kwin/src/decorations/settings.h`
- Purpose: Declares `SettingsImpl` (`QObject + DecorationSettingsPrivateV2`) with getters for decoration UI policy.
- Important symbols/configuration: private `readSettings()`, `readDecorationButtons()`, cached state fields for buttons, border size, auto-size flag, menu-close behavior, exclude-from-capture policy, title font.
- Dependencies: KDecoration3 private settings API, Qt object/font types.
- Integration role: concrete settings provider created by `DecorationBridge::settings()`.
- Risks: versioned private API (`V2`) ties KWin closely to KDecoration3 internals.
- Study notes: if extending settings, add cache + change signal emission symmetry in `readSettings()`.

