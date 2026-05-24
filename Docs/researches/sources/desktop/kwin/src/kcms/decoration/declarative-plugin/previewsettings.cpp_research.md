# Research: sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewsettings.cpp

Source group: `group-011263-c47e931b8c17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/CMakeLists.txt`
- **Purpose:** Builds the internal QML module `org.kde.kwin.private.kdecoration` (`kdecorationprivatedeclarative`) for decoration preview/config UI.
- **Important config/symbols:** `ecm_add_qml_module(... GENERATE_PLUGIN_SOURCE)`, `target_sources(...)` (preview classes + shared decoration palette/logging), `ecm_finalize_qml_module(...)`.
- **Dependencies:** `KDecoration3` public/private APIs, `Qt::Quick`, `Qt::DBus`, and KDE Frameworks (`CoreAddons`, `KCMUtils`, `I18n`, `Service`, `ColorScheme`).
- **Integration role:** Packaging point that exposes these C++ types to QML and links the plugin against decoration and KCM infrastructure.
- **Risks/study notes:** Pulls in `KDecoration3Private` and relative-path shared sources; ABI/layout shifts in those internals can break this module.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/buttonsmodel.cpp`
- **Purpose:** QAbstractListModel of `DecorationButtonType` used by QML to display/reorder titlebar buttons.
- **Important symbols:** `buttonToName()` i18n mapping, roles `display`/`button`, mutators `add/remove/up/down/move/clear/replace`.
- **Dependencies:** Qt model APIs; KLocalizedString for translated labels; KDecoration enum values.
- **Integration role:** Backbone model for left/right/available button lists consumed by preview settings UI.
- **Risks/study notes:** `add(int index, int type)` and `move(...)` do not validate all bounds robustly; correctness depends on caller/QML discipline.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/buttonsmodel.h`
- **Purpose:** Declares QML-exposed `ButtonsModel` (`QML_ELEMENT`) with invokables for list editing.
- **Important symbols:** `buttons()` accessor, invokables (`clear/remove/up/down/move/add(index,type)`), `replace/add(enum)` non-invokable helpers.
- **Dependencies:** `KDecoration3/DecorationButton`, `QAbstractListModel`, QQml macros.
- **Integration role:** Shared type used by `PreviewSettings` for left/right/available button configuration.
- **Risks/study notes:** Exposes int-based add path to QML; enum validation is not enforced in API surface.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewbridge.cpp`
- **Purpose:** Bridge between QML preview UI and dynamically loaded decoration plugin + settings/client creation.
- **Important symbols/config:** plugin namespace constants (`org.kde.kdecoration3`, `org.kde.kdecoration3.kcm`), factory lifecycle (`createFactory()`), creation paths (`createDecoration`, `createButton`), KCM dialog launcher (`configure`), DBus `org.kde.KWin.reloadConfig`.
- **Dependencies:** KPluginMetaData/Factory, KCMultiDialog/KCModule, Qt DBus, QQuick render/window plumbing.
- **Integration role:** Central runtime coordinator; owns plugin validity state and constructs preview internals used by `PreviewItem`, `PreviewButtonItem`, and `Settings`.
- **Risks/study notes:** `setKcmoduleName()` emits `themeChanged()` instead of `kcmoduleNameChanged()`; likely notification bug affecting QML bindings and `BridgeItem` signal forwarding.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewbridge.h`
- **Purpose:** Declares `PreviewBridge` (anonymous QML type) and `BridgeItem` (`QML_NAMED_ELEMENT(Bridge)`) wrapper for QML-friendly properties.
- **Important symbols:** Q_PROPERTY set (`plugin/theme/kcmoduleName/valid`), creation APIs, `configure(QQuickItem*)`, bridge pointer exposure in `BridgeItem`.
- **Dependencies:** KDecoration private bridge interface, KPluginFactory pointer ownership, Qt/QML object model.
- **Integration role:** Contract between decoration backend and declarative frontend.
- **Risks/study notes:** Keeps raw pointers to “last created” client/settings and a list of preview items; lifetime assumptions rely on usage order and Qt ownership.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewbutton.cpp`
- **Purpose:** QQuickPaintedItem that renders a single preview titlebar button for a chosen button type.
- **Important symbols:** `componentComplete()->createButton()`, `syncGeometry()`, special icon handling for `Spacer` and `ExcludeFromCapture`, color overlay via `CompositionMode_SourceAtop`.
- **Dependencies:** `PreviewBridge`, `Settings`, `KDecoration3::Decoration`/`DecorationButton`, QPainter.
- **Integration role:** Visual per-button preview in customization UI, reusing real decoration plugin button painting.
- **Risks/study notes:** Button object is created once; later changes to `type/bridge/settings` don’t trigger recreation, so dynamic rebind scenarios may show stale visuals.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewbutton.h`
- **Purpose:** Declares QML `Button` item with properties for bridge/settings/type/color.
- **Important symbols:** Q_PROPERTY definitions, dual `setType` overloads (`int` and enum), lifecycle hook `componentComplete`.
- **Dependencies:** QQuickPaintedItem, KDecoration button types.
- **Integration role:** Declarative API surface for rendering configurable decoration buttons in QML.
- **Risks/study notes:** Internal `m_decoration`/`m_button` are raw pointers; safe mainly because parented/owned by Qt objects, but update semantics are limited.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewclient.cpp`
- **Purpose:** Implements mock/preview `DecoratedWindowPrivateV4` state and request handlers for decoration rendering/testing.
- **Important symbols:** Extensive signal forwarding to `DecoratedWindow`, request toggles (`requestToggleMaximization`, keep-above/below, exclude-from-capture, shade, desktops), edge flags -> `adjacentScreenEdges`, macro-generated setters.
- **Dependencies:** KDecoration private decorated window API, shared `DecorationPalette`, Qt event system/icons.
- **Integration role:** Simulated window backend so decoration plugins can behave as if attached to a real client.
- **Risks/study notes:** Several request handlers are no-op placeholders (tooltips/context menu/app menu popup); preview fidelity is intentionally partial. `qApp->installEventFilter(this)` appears without custom `eventFilter` override in this class.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewclient.h`
- **Purpose:** Interface for QML-visible preview client state plus override surface required by KDecoration private API.
- **Important symbols:** Large Q_PROPERTY set (caption/icon/state/size/border-edge flags), action request overrides, change signals, state fields.
- **Dependencies:** `DecoratedWindowPrivateV4`, Qt metaobject/QML.
- **Integration role:** Defines what decoration code can query and what preview UI can manipulate.
- **Risks/study notes:** API mirrors many booleans; consistency depends on emitting paired signals correctly (implemented mostly through setter macros).

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewitem.cpp`
- **Purpose:** Main decoration preview canvas (`QQuickPaintedItem`) that paints decoration + optional window background and proxies input events.
- **Important symbols:** `createDecoration`, `syncSize`, `paintShadow` (manual 9-slice-like shadow composition with overlap handling), event proxy templates adjusting for shadow padding.
- **Dependencies:** `PreviewBridge`, `PreviewClient`, `Settings`, KDecoration (`Decoration`, `DecorationShadow`), Qt painting/event APIs.
- **Integration role:** Core visual integration point where real decoration plugin output is rendered in KCM preview.
- **Risks/study notes:** `createDecoration()` short-circuits once `m_decoration` exists; changing bridge/settings after creation won’t rebuild decoration, which can cause stale preview context.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewitem.h`
- **Purpose:** Declares QML `Decoration` preview item and its bindable properties.
- **Important symbols:** properties for `decoration`, `bridge`, `settings`, `client`, `shadow`, `windowColor`, `drawBackground`; overridden mouse/hover handlers.
- **Dependencies:** QQuickPaintedItem, KDecoration forward declarations, QPointer lifecycle tracking.
- **Integration role:** Declarative façade for the full preview surface consumed by UI.
- **Risks/study notes:** Event forwarding complexity and shadow offset logic make this a key regression hotspot for interaction bugs.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewsettings.cpp`
- **Purpose:** Implements preview settings backend (`PreviewSettings`) and QML wrapper (`Settings`) plus `BorderSizesModel`.
- **Important symbols:** default left/right/available button sets, border size model enum list, signal wiring to `DecorationSettings`, bridge-driven `createSettings()`.
- **Dependencies:** KDecoration settings private/public APIs, `ButtonsModel`, Qt model + font database + i18n.
- **Integration role:** Supplies mutable settings/state used by preview decorations and button arrangement UI.
- **Risks/study notes:** `setBorderSizesIndex()` has no range guard; invalid indices can propagate invalid `BorderSize` reads. Wrapper stores raw `m_previewSettings` from bridge “last created” object, so ordering assumptions matter.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/previewsettings.h`
- **Purpose:** Declares border-size model, decoration-settings private implementation, and QML-facing `Settings` object.
- **Important symbols:** `BorderSizesModel` enum list, `PreviewSettings` Q_PROPERTY set (button models, border index, font), `Settings` bridge/settings pointer exposure.
- **Dependencies:** `DecorationSettingsPrivateV2`, Qt object/model/QML macros.
- **Integration role:** Type definitions for all preview configuration data exposed to QML.
- **Risks/study notes:** Split between shared_ptr `DecorationSettings` and raw `PreviewSettings*` requires careful lifetime assumptions during bridge swaps.

## `sources/desktop/kwin/src/kcms/decoration/declarative-plugin/types.h`
- **Purpose:** Registers foreign KDecoration types for QML meta-type availability without redefining them.
- **Important symbols:** `DecorationForeign`, `DecorationShadowForeign`, `QML_FOREIGN(...)`, `QML_ANONYMOUS`.
- **Dependencies:** QQmlEngine macros, KDecoration headers.
- **Integration role:** Enables QML property typing/introspection for `KDecoration3::Decoration` and `DecorationShadow` in this module.
- **Risks/study notes:** Minimal logic; mainly a compile-time/type-registration glue point.

