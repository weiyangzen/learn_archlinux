# Research: sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/application.cpp

Source group: `group-011877-d273d77348bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/CMakeLists.txt`
- **Purpose:** Builds the `tastenbrett` executable (Qt Quick/X11 keyboard preview tool) and installs it into KDE targets.
- **Important symbols/config:** `CMAKE_AUTORCC ON`; `pkg_check_modules(XKBCommon REQUIRED ...)`; debug-only `QT_QML_DEBUG`; explicit source list includes object model classes plus `qml.qrc`.
- **Dependencies:** Qt (`Core`, `Quick`, `Gui`, `GuiPrivate`), KF6 (`CoreAddons`, `I18n`), X11/XKB (`XCB::XCB`, `X11::xkbfile`, `X11::X11`, `xkbcommon` via pkg-config).
- **Integration role:** Declares all native + QML resource linkage needed by the keyboard KCM preview binary.
- **Risks/study notes:** Uses `Qt::GuiPrivate` and X11 stack, so API/ABI fragility and Wayland portability limits are expected.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/README.md`
- **Purpose:** High-level module intent: visualize keyboard layout/model from XKB geometry.
- **Important symbols/config:** States reliance on X11 parser for XKB geometry (avoids custom parser); requires Qt `xcb` platform plugin.
- **Dependencies:** XKB geometry spec and X11 ecosystem.
- **Integration role:** Design note explaining why the implementation is X11/XKB-geometry driven.
- **Risks/study notes:** Confirms runtime hard dependency on X11/XCB; non-xcb sessions are out-of-scope.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/application.cpp`
- **Purpose:** Global event interception layer via `Application::notify`.
- **Important symbols/config:** Emits `keyEvent(QKeyEvent*)` for `KeyPress`/`KeyRelease`; `instance()` returns casted `qGuiApp`.
- **Dependencies:** Qt event system (`QGuiApplication`, `QEvent`, `QKeyEvent`).
- **Integration role:** Central key-event bus used by key press highlighting and indicator refresh.
- **Risks/study notes:** Emits raw event pointer during notify path; safe only while consumers treat it as transient.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/application.h`
- **Purpose:** Declares `Application` subclass and key event signal contract.
- **Important symbols/config:** `notify` override + `keyEvent` signal.
- **Dependencies:** Qt object model/signals.
- **Integration role:** Enables application-wide key state observation without per-widget hooks.
- **Risks/study notes:** Behavior depends on whole app using this subclass as the actual `QGuiApplication`.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/doodad.cpp`
- **Purpose:** Instantiates and initializes XKB doodad variants (shape/text/indicator/logo).
- **Important symbols/config:** `Doodad::factorize` type switch on `doodad->any.type`; `IndicatorDoodad::refreshState()` queries `XkbGetNamedIndicator`.
- **Dependencies:** X11 XKB structs/APIs, `QX11Info::display()`, `Application::keyEvent`, `Shape`.
- **Integration role:** Bridges decorative/indicator geometry elements into QObject/QML-visible models.
- **Risks/study notes:** `Q_UNREACHABLE()` on unknown doodad type can crash on unexpected upstream formats; indicator state polling tied to key events (not dedicated XKB indicator notifications).

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/doodad.h`
- **Purpose:** Defines doodad model class hierarchy and Q_PROPERTY exposure.
- **Important symbols/config:** Macro-generated read-only properties from XKB C structs; specialized classes: `ShapeDoodad`, `TextDoodad`, `IndicatorDoodad`, `LogoDoodad`.
- **Dependencies:** `XkbObject`, `Shape`, Qt meta-object system.
- **Integration role:** Type-rich data contract consumed by QML rendering logic.
- **Risks/study notes:** Properties directly dereference raw XKB pointers; lifecycle correctness depends on shared `XkbDescPtr` ownership discipline.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/geometry.cpp`
- **Purpose:** Root geometry model construction and ownership of XKB keyboard descriptor cleanup.
- **Important symbols/config:** Captures size/colors; builds doodad and section child lists; destructor calls `XkbFreeKeyboard(xkb, 0, True)`.
- **Dependencies:** `Doodad`, `Section`, XKB geometry internals.
- **Integration role:** Top-level QObject (`geometry`) injected into QML context.
- **Risks/study notes:** Geometry destructor frees shared XKB state; other wrappers must not outlive it (main.cpp comment acknowledges ordering sensitivity).

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/geometry.h`
- **Purpose:** Declares top-level geometry data surface for QML.
- **Important symbols/config:** `doodads`, `sections`, `widthMM`, `heightMM`, `baseColor`, `labelColor` as constant properties.
- **Dependencies:** `XkbObject`, Qt container/property types.
- **Integration role:** Single entry point for rendering full keyboard scene.
- **Risks/study notes:** Exposes mutable members as constants at API level; downstream assumes immutability post-construction.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/key.cpp`
- **Purpose:** Resolves key labels/symbols, maps internal key names to scan codes, tracks live pressed state.
- **Important symbols/config:** `keySymToString` fallback chain (`xkbcommon utf8/name` -> `XKeysymToString` + dead-key map/prefix cleanup); `nativeScanCodeFromName` searches key names and aliases; `resolveCap` models first group + up to 4 levels.
- **Dependencies:** X11 keysyms/XKB, `xkbcommon`, Qt (`QMetaEnum`, `QChar`), `Application::keyEvent`, `Shape`.
- **Integration role:** Core semantic mapping from physical key geometry to human-readable caps and runtime interaction state.
- **Risks/study notes:** Known intentional limitation to 4 levels and group 0 only (layouts like NEO partially represented); scan code match assumes XKB keycode equivalence with `QKeyEvent::nativeScanCode()`.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/key.h`
- **Purpose:** Declares `KeyCap` and `Key` models for rendering and interaction.
- **Important symbols/config:** `KeyCap::Level` positional enum mapping; `INVALID_KEYCODE`; properties for shape/cap/colors/pressed.
- **Dependencies:** `XkbObject`, `Shape`, Qt property/meta system.
- **Integration role:** Per-key model object consumed by row/section/QML components.
- **Risks/study notes:** API documents niche-layout compromises explicitly; callers should not assume complete symbol coverage.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/main.cpp`
- **Purpose:** Program entrypoint: parse CLI model/layout options, load XKB geometry, boot QML UI.
- **Important symbols/config:** Forces `QT_QPA_PLATFORM=xcb`; resolves rules via `XkbRF_GetNamesProp`/`XkbRF_Load`; loads keyboard with `XkbGetKeyboardByName`; fallback diagnostics through `setxkbmap -print | xkbcomp -`; sets QML context properties `geometry`, `errorDescription`, `errorDetails`; registers doodad QML types.
- **Dependencies:** Qt Quick/QML, KF6 i18n/about, X11/XKB rules APIs, external tools `setxkbmap` and `xkbcomp`.
- **Integration role:** Orchestrates data acquisition + error handling + UI binding for standalone preview app.
- **Risks/study notes:** Hard X11 path (`Q_ASSERT(platformName=="xcb")`), blocking subprocess fallback, and dependency on system XKB files (`XKBDIR`) constrain portability and robustness.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/outline.cpp`
- **Purpose:** Converts XKB outline point arrays into Qt point list.
- **Important symbols/config:** Iterates `outline->num_points`, stores `QPointF(x,y)` in `QVariantList`.
- **Dependencies:** XKB outline struct, Qt point/variant types.
- **Integration role:** Low-level polygon geometry consumed by shape rendering QML.
- **Risks/study notes:** No validation of degenerate/self-intersecting outlines; assumes upstream data quality.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/outline.h`
- **Purpose:** Declares outline wrapper and exposed properties.
- **Important symbols/config:** Macro-exposed `corner_radius`; `points` property.
- **Dependencies:** `XkbObject`, Qt meta-object.
- **Integration role:** Serializable/renderable representation of a key or doodad contour.
- **Risks/study notes:** Direct raw-pointer property access shares same lifetime constraints as other wrappers.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/qml.qrc`
- **Purpose:** Embeds QML UI files into binary resources.
- **Important symbols/config:** Includes `main.qml`, canvas/shape/key/doodad QML components.
- **Dependencies:** Qt resource system (`RCC`) and Qt Quick runtime.
- **Integration role:** Ensures UI loads from `qrc:/qml/main.qml` without external file deployment.
- **Risks/study notes:** Resource list is explicit; missing additions here will silently break runtime component loads.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/row.cpp`
- **Purpose:** Wraps XKB row and materializes child `Key` objects.
- **Important symbols/config:** Orientation from `row->vertical`; bounds from `row->bounds`; iterates `num_keys`.
- **Dependencies:** `Key`, XKB row structs, Qt rect/orientation.
- **Integration role:** Mid-level layout grouping between sections and keys.
- **Risks/study notes:** Bounds conversion uses x1/y1/x2/y2 directly into `QRect` ctor (x,y,width,height semantics), worth validating for potential coordinate interpretation mismatch.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/row.h`
- **Purpose:** Declares row model properties for QML.
- **Important symbols/config:** Exposes `top`, `left`, `orientation`, `keys`, `bounds`.
- **Dependencies:** `XkbObject`, Qt types.
- **Integration role:** Data contract for row-level placement/render loops.
- **Risks/study notes:** Same raw struct dereference and immutable-after-build assumptions.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/section.cpp`
- **Purpose:** Builds section-level structure: doodads + rows.
- **Important symbols/config:** Iterates `num_doodads` via factory and `num_rows` via `Row`; explicit comment documents intentional ignore of XKB overlays.
- **Dependencies:** `Doodad`, `Row`, XKB section structs.
- **Integration role:** Organizes keyboard into major zones before row/key rendering.
- **Risks/study notes:** Ignoring overlays may diverge from some geometry-provided legends, but chosen to prefer dynamic keymap-derived caps.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/section.h`
- **Purpose:** Declares section wrapper and geometry-placement properties.
- **Important symbols/config:** `priority`, `top`, `left`, `width`, `height`, `angle`, plus child `rows`/`doodads`.
- **Dependencies:** `XkbObject`, Qt property system.
- **Integration role:** Section metadata informs relative positioning/orientation in scene.
- **Risks/study notes:** No normalization of units/angles; consumers must interpret raw XKB values consistently.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/shape.cpp`
- **Purpose:** Wraps XKB shape and selects which outline(s) to expose.
- **Important symbols/config:** Uses `shape->bounds`; if `primary` exists, only that outline is kept; otherwise all outlines added.
- **Dependencies:** `Outline`, XKB shape structs.
- **Integration role:** Core geometric primitive for keys and several doodad types.
- **Risks/study notes:** Intentional single-outline bias simplifies label placement but can lose visual fidelity for complex multi-outline shapes.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/shape.h`
- **Purpose:** Declares shape model with outlines and bounds.
- **Important symbols/config:** `QList<QObject*> outlines`, `QRectF bounds`.
- **Dependencies:** `XkbObject`, Qt object model.
- **Integration role:** Shared geometry object attached to keys/doodads for drawing.
- **Risks/study notes:** Rendering behavior depends on consumer interpretation of outline winding/coordinates (not handled here).

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/xkbobject.cpp`
- **Purpose:** Common base behavior: asserts valid `XkbDescPtr`, color conversion helpers.
- **Important symbols/config:** `colorFromName` handles Qt-known names, `gray/greyNN`, special-case `green30`; `colorFromIndex` resolves through `xkb->geom->colors[index].spec`.
- **Dependencies:** Qt `QColor`; XKB geometry color tables.
- **Integration role:** Central utility inherited by all model wrappers for consistent color parsing.
- **Risks/study notes:** `colorFromIndex` has no bounds check on `index`; relies on valid upstream indices.

## FILE: `sources/desktop/plasma-desktop/kcms/keyboard/tastenbrett/xkbobject.h`
- **Purpose:** Base class declaration and XKB include boundary.
- **Important symbols/config:** Includes XKB headers and undefines many X11 macros (`Status`, `None`, `KeyPress`, etc.) to reduce symbol pollution.
- **Dependencies:** X11/XKB C APIs + Qt QObject/QColor.
- **Integration role:** Shared foundation that keeps raw XKB pointer accessible across wrappers and mitigates common X11 macro conflicts.
- **Risks/study notes:** Extensive macro `#undef` hints fragile include-order interactions; safest to keep this header as central include point for XKB model classes.

