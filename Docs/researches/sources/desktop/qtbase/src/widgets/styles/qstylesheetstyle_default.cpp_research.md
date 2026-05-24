# Research: sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle_default.cpp

Source group: `group-014851-76283032c8b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/styles/qstyleoption.cpp`
- **Purpose**: Implements constructors/default initialization and docs-backed behavior for `QStyleOption` family and `QStyleHintReturn` family used by `QStyle` drawing and style-hint APIs.
- **Important symbols/config**: `QStyleOption::initFrom(QWidget*)` populates `state/direction/rect/palette/fontMetrics/styleObject`; many option subclasses initialize strict defaults (`SO_*`, `Version`); `QStyleOptionGraphicsItem::levelOfDetailFromTransform()` computes LOD via transformed unit vectors; debug stream operators for option type/object behind `QT_NO_DEBUG_STREAM`.
- **Dependencies**: `QWidget`, `QStyle`, `QGuiApplication`, `QStyleHelper`, many widget classes via option members, `qmath` for LOD, debug infra.
- **Integration role**: Central data-contract layer between widgets/delegates and style engines (`QCommonStyle`, `QWindowsStyle`, stylesheet style). `qstyleoption_cast`-based polymorphism relies on `type/version` set here.
- **Risks**: Behavioral regressions if defaults change (focus/active/horizontal flags, frame flags, etc.); stale or incorrect `styleObject` affects style hints/accessibility paths; compile-time feature guards (`QT_CONFIG(...)`) can change available option types.
- **Study notes**: Pay attention to version evolution classes (`HeaderV2`, `MenuItemV2`) and documented “Qt7 merge” intent in headers; verify call sites assume these defaults (notably `State_Horizontal`, menu/check defaults, toolbar/tab positional defaults).

## `sources/desktop/qtbase/src/widgets/styles/qstyleoption.h`
- **Purpose**: Public API declarations for all style option structs, hint-return structs, and `qstyleoption_cast` templates.
- **Important symbols/config**: `QStyleOption::OptionType` namespace (normal + complex/custom ranges), per-class `Type/Version`, POD-like public fields, `Q_DECLARE_FLAGS` for feature bitmasks, overloaded `qstyleoption_cast` for `QStyleOption` and `QStyleHintReturn`.
- **Dependencies**: Core/Gui/Widgets headers for all embedded types (`QIcon`, `QPalette`, `QAbstractSpinBox`, `QTabBar`, model index, etc.), plus `QT_CONFIG` feature gating.
- **Integration role**: ABI/API boundary consumed by widget code and third-party styles/plugins; template cast logic is the runtime-safe downcast mechanism used broadly in style code.
- **Risks**: Cast predicates are subtle (`QStyleOption` cast checks `opt->version >= Opt::Version`, `QStyleHintReturn` uses `hint->version <= Opt::Version`); wrong `Type/Version` in custom options breaks style dispatch; bitfield packing (`QStyleOptionHeaderV2`, `QStyleOptionMenuItemV2`) is ABI-sensitive.
- **Study notes**: Track enum/version drift vs cpp docs (some docs mention newer versions/features); custom controls should use `SO_CustomBase` / `SO_ComplexCustomBase` ranges to avoid collisions.

## `sources/desktop/qtbase/src/widgets/styles/qstylepainter.cpp`
- **Purpose**: Documentation-only TU for `QStylePainter`; implementation is inline in header.
- **Important symbols/config**: Describes convenience wrappers over `QStyle::drawPrimitive/drawControl/drawComplexControl/drawItemText/drawItemPixmap`.
- **Dependencies**: `qstylepainter.h` only.
- **Integration role**: Keeps API docs tied to module while runtime code stays header-inline for low call overhead.
- **Risks**: Low runtime risk here; doc/code divergence is the main maintenance risk.
- **Study notes**: Real behavior must be read in `qstylepainter.h`, not this file.

## `sources/desktop/qtbase/src/widgets/styles/qstylepainter.h`
- **Purpose**: Inline convenience painter that binds `QPainter` to a widget/style once, then forwards style drawing calls.
- **Important symbols/config**: `begin(pd,w)` asserts non-null widget, caches `widget` + `wstyle`, enables `SmoothPixmapTransform`; wrapper methods pass `this` painter and cached widget/style.
- **Dependencies**: `QPainter`, `QStyle`, `QWidget`.
- **Integration role**: Reduces boilerplate in custom paint code and keeps style-consistent rendering with minimal call-site params.
- **Risks**: Caller misuse if `begin()` fails or if wrapper called before successful begin; `wstyle` lifetime assumes widget/style remains valid during painting; unconditional `SmoothPixmapTransform` may affect perf/appearance.
- **Study notes**: This class is intentionally thin; no ownership semantics for widget/style, and copy is disabled.

## `sources/desktop/qtbase/src/widgets/styles/qstyleplugin.cpp`
- **Purpose**: Minimal implementation of `QStylePlugin` ctor/dtor with API docs for plugin authors.
- **Important symbols/config**: Pure-virtual `create(const QString &key)` contract documented; moc include for plugin metaobject.
- **Dependencies**: `qstyleplugin.h`, `qstyle.h`, Qt plugin/moc system.
- **Integration role**: Base for dynamically loaded style plugins via `QStyleFactory`.
- **Risks**: Plugin implementers must handle key matching/case-insensitivity and null return on unsupported keys; incorrect metadata or moc/plugin export breaks discovery.
- **Study notes**: Lifecycle is framework-managed; explicit destruction/creation management by app code is usually unnecessary.

## `sources/desktop/qtbase/src/widgets/styles/qstyleplugin.h`
- **Purpose**: Public abstract plugin interface for style factories.
- **Important symbols/config**: `QStyleFactoryInterface_iid` string, `QStylePlugin : QObject`, pure virtual `create`.
- **Dependencies**: `qplugin.h`, `qfactoryinterface.h`, forward `QStyle`.
- **Integration role**: Defines ABI that plugin binaries target for style loading.
- **Risks**: ABI compatibility and IID correctness are critical for plugin loading; no default implementation means incomplete subclasses fail at link/runtime.
- **Study notes**: Keep metadata + IID + exported class aligned with Qt plugin conventions.

## `sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle_default.cpp`
- **Purpose**: Builds Qt’s internal default stylesheet programmatically (instead of parsing static CSS) to define style capability defaults.
- **Important symbols/config**: Macro DSL (`SET_ELEMENT_NAME`, `ADD_PSEUDO`, `SET_PROPERTY`, etc.) emits `QCss::StyleSheet`; conditional behavior via `styleIsPixmapBased` (`QMacStyle` or `QWindowsVistaStyle` excluding `QWindows11Style`); sets origin `StyleSheetOrigin_UserAgent` and calls `buildIndexes()`.
- **Dependencies**: `QStyleSheetStyle` private API, `QCss` parser/value enums, base style introspection (`inherits()`), `QT_CONFIG(cssparser)`.
- **Integration role**: Baseline user-agent rules for stylesheet engine, especially `-qt-background-role`, native border usage, and limited `-qt-style-features`.
- **Risks**: Small rule changes can globally alter widget rendering; string-based style-class detection is brittle; comments explicitly warn against adding visual defaults beyond capability mapping.
- **Study notes**: Distinguish capability flags from theme styling; inspect pixmap-based branching when debugging inconsistencies across platform styles.

## `sources/desktop/qtbase/src/widgets/styles/qstylesheetstyle_p.h`
- **Purpose**: Private declaration for `QStyleSheetStyle`, Qt’s stylesheet-aware style wrapper over `QWindowsStyle`, plus cache structures.
- **Important symbols/config**: Overrides most style virtuals (draw/control metrics/layout/hints/polish); `baseStyle()` delegation path; refcounted lifetime (`ref/deref`); cache container `QStyleSheetStyleCaches` stores style rules/render rules/parsed sheets and tampered palette/font rollback state.
- **Dependencies**: Private Qt headers (`qwindowsstyle_p.h`, `qcssparser_p.h`), Widgets/Gui/Core types, `QT_NO_STYLE_STYLESHEET` gating.
- **Integration role**: Core engine bridging CSS-like rules with standard `QStyle` pipeline, including widget repolish, property/palette/font mutation, and render-rule lookup.
- **Risks**: It is private/unstable API; heavy caching and mutable parser state can create invalidation complexity; tampered palette/font restoration bugs can leak visual state across widgets.
- **Study notes**: Key areas for deep dive are cache invalidation (`objectDestroyed/styleDestroyed`) and render rule keying (`part`, `quint64` state hash).

## `sources/desktop/qtbase/src/widgets/styles/qwindowsstyle.cpp`
- **Purpose**: Main implementation of classic Windows-like widget style (`QWindowsStyle`) on top of `QCommonStyle`.
- **Important symbols/config**: Event filter tracks Alt key visibility behavior for mnemonics; `polish()` pulls system/palette caption colors; `pixelMetric` combines Win32 metrics (`GetSystemMetricsForDpi`, `SystemParametersInfoForDpi`) + fixed constants + DPI scaling; extensive custom painting in `drawPrimitive`, `drawControl`, `drawComplexControl`; many `QT_CONFIG(...)` and `Q_OS_WIN` branches.
- **Dependencies**: Broad Widgets stack (`QMenu`, `QTabBar`, `QDockWidget`, `QSlider`, etc.), private helpers (`QStyleHelper`, animations), platform APIs (`qt_windows.h`, SPI/system metrics), high-DPI internals.
- **Integration role**: Default baseline style behavior for Windows targets and fallback style logic for many controls/metrics/hints; also base for stylesheet wrapper (`QStyleSheetStyle` inherits `QWindowsStyle`).
- **Risks**: High complexity and many platform/feature branches; visual regressions easy from metric or state-flag tweaks; mnemonic/Alt handling spans event filter + style hints + accessibility property checks; hardcoded constants may age poorly with new Windows UI conventions.
- **Study notes**: For debugging, trace `QStyleOption` state flags first, then proxy metric/hint calls, then primitive/control path. Pay extra attention to progressbar animation path, tab shape branches, and menu item layout math.

