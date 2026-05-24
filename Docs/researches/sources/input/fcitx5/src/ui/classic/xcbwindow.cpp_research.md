# Research: sources/input/fcitx5/src/ui/classic/xcbwindow.cpp

Source group: `group-022631-7293f26a83c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/ui/classic/xcbui.cpp`

- **Purpose**: Core X11/XCB backend implementation of Classic UI runtime behavior (screen discovery, DPI/font policy, XSettings consumption, compositor handling, tray/input window orchestration, pointer grabs).
- **Important symbols/configuration**:
  - `addEventMaskToWindow()`: merges event masks safely instead of overwriting.
  - `forcedDpi()`: parses `RESOURCE_MANAGER` (`Xft.dpi`, `Xft.antialias`, `Xft.hintstyle`, `Xft.rgba`) into `XCBFontOption`.
  - `XCBFontOption::setupPangoContext()`: maps Xft-like options to Cairo/Pango font rendering options.
  - `XCBUI::initScreen()`: multi-screen detection (`Randr` first, fallback `Xinerama`), monitor rect/DPI collection, primary/max DPI tracking.
  - `refreshCompositeManager()`: chooses ARGB-capable visual/colormap when compositor is present.
  - `refreshManager()` + `readXSettings()`: tracks `_XSETTINGS_Sn` owner and parses `_XSETTINGS_SETTINGS` payload, currently consuming `Net/IconThemeName`.
  - `scaledDPI()`/`dpiByPosition()`: per-screen DPI scaling policy with XWayland/perScreenDPI gates.
- **Dependencies**:
  - XCB core + extensions: `randr`, `xinerama`, property/selection/event APIs.
  - Cairo/Pango for rendering options.
  - fcitx utilities (`EventLoop`, `Rect`, `UniqueCPtr`, endian helpers) and Classic UI module interfaces (`IXCBModule`, tray/input window classes).
- **Integration role**:
  - Acts as bridge between fcitx UI interface and low-level X server state/events.
  - Feeds `XCBInputWindow` and `XCBTrayWindow` lifecycle/update events.
  - Central owner of display-specific atoms, color map/visual policy, and screen geometry data used by popup placement/scaling.
- **Risks / edge cases**:
  - `readXSettings()` does raw `reinterpret_cast` loads from `vector<char>`; correctness depends on platform tolerance for unaligned reads.
  - Parsing expects specific resource line prefixes like `"Xft.dpi:\t"`; alternate whitespace formats may be ignored.
  - DPI math can divide by zero if monitor mm dimensions are invalid (`mm_width/mm_height == 0`) unless upstream guarantees nonzero.
  - Event-driven reinit (`scheduleUpdateScreen`) relies on timer debounce; rapid topology churn could transiently use stale geometry.
- **Study notes**:
  - Understand how compositor presence changes visual/colormap path (`visualId()` + `refreshCompositeManager()`).
  - Trace DPI precedence: `perScreenDPI` flag, XWayland override, `fontOption_.dpi`, `screenDpi_`, per-output scaling formula.
  - XSettings parser is intentionally selective; only icon theme side effect is implemented here.

## `sources/input/fcitx5/src/ui/classic/xcbui.h`

- **Purpose**: Public/class-private contract for `XCBUI`, font option model, and X11 multi-screen/rendering state.
- **Important symbols/configuration**:
  - Enums: `MultiScreenExtension`, `XCBHintStyle`, `XCBRGBA`.
  - `XCBFontOption` fields (`dpi`, `antialias`, `hint`, `rgba`) and `setupPangoContext()`.
  - `XCBUI` UIInterface overrides: `update`, `updateCursor`, `updateCurrentInputMethod`, `suspend`, `resume`, `setEnableTray`.
  - DPI APIs: `screenRects()`, `dpiByPosition()`, `scaledDPI()`.
  - Resource ownership: `UniqueCPtr<cairo_device_t, destroyCairoDevice>`, `unique_ptr` for input/tray windows and timer.
- **Dependencies**:
  - Cairo/Pango types, XCB/EWMH types, fcitx event/handler/rect/userinterface abstractions.
- **Integration role**:
  - Defines the stateful façade consumed by other classic UI XCB classes (notably `XCBWindow` descendants).
  - Captures shared display/session-level state (atoms, colormap, compositor window, screen data, event handlers).
- **Risks / edge cases**:
  - Raw pointers (`ClassicUI*`, `xcb_connection_t*`, `xcb_ewmh_connection_t*`, `XCBWindow*`) require strict external lifetime discipline.
  - `screenRects()` returns mutable reference-like auto; callers can potentially alter internal geometry state if not careful.
- **Study notes**:
  - Header cleanly shows responsibility boundaries: global display management in `XCBUI`, per-window drawing/event logic in `XCBWindow`.
  - `destroyCairoDevice` custom deleter indicates nontrivial cairo-xcb device lifecycle semantics.

## `sources/input/fcitx5/src/ui/classic/xcbwindow.cpp`

- **Purpose**: Base implementation for concrete XCB UI windows: creation/destruction, surface setup, resize, double-buffer-like render path.
- **Important symbols/configuration**:
  - `createWindow(vid, overrideRedirect)`: chooses colormap strategy, creates X window, sets `_XEMBED_INFO`, installs event filter, creates Cairo XCB surface.
  - `destroyWindow()`: unregisters event filter, destroys X window, frees private colormap, ungrabs pointer if owned.
  - `resize()`: updates X window size + cairo surface size + base `Window` dimensions.
  - `prerender()`/`render()`: render-to-similar-surface then blit with `CAIRO_OPERATOR_SOURCE`.
- **Dependencies**:
  - `XCBUI` for connection/screen/context, atom lookup via `IXCBModule`, pointer grab coordination.
  - Cairo XCB backend (`cairo-xcb.h`), XCB aux helpers for visual/depth lookup.
- **Integration role**:
  - Provides shared low-level window machinery for specialized windows (input panel/tray implementations via subclassing and `filterEvent()`/`postCreateWindow()` hooks).
  - Synchronizes cairo device ownership back to `XCBUI` (`setCairoDevice`).
- **Risks / edge cases**:
  - If `xcb_aux_get_depth_of_visual` or visual lookup fails unexpectedly, window creation/rendering path may degrade or fail silently except debug logs.
  - `valueMask` includes `XCB_CW_OVERRIDE_REDIRECT` unconditionally and conditionally again; harmless but confusing maintenance signal.
  - `resize()` assumes `surface_` exists when called; misuse before `createWindow()` would be unsafe.
- **Study notes**:
  - `_XEMBED_INFO` initialization indicates tray/system embedding compatibility expectations.
  - Rendering path currently always creates a new similar surface in `prerender()`; investigate allocation frequency/perf if profiling UI jank.

## `sources/input/fcitx5/src/ui/classic/xcbwindow.h`

- **Purpose**: Abstract base class declaration for XCB-backed window objects in Classic UI.
- **Important symbols/configuration**:
  - Lifecycle methods: `createWindow`, `destroyWindow`, `resize`, `prerender`, `render`.
  - Extension points: pure virtual `filterEvent(xcb_generic_event_t*)`, optional `postCreateWindow()`.
  - State members: `wid_`, `vid_`, optional owned colormap (`colorMapNeedFree_`), event filter handle, cairo front/content surfaces.
- **Dependencies**:
  - Inherits from generic `Window`; composes with `XCBUI`.
  - Uses handler table entry for event filter registration lifetime.
- **Integration role**:
  - Defines the per-window contract used by concrete classes while reusing common XCB/cairo plumbing.
- **Risks / edge cases**:
  - Requires subclasses to implement robust `filterEvent`; poor filtering can break input/popup behavior.
  - Manual ordering matters: UI/window destruction and event filter teardown must stay consistent to avoid stale callbacks.
- **Study notes**:
  - Good starting point for tracing popup/tray class behavior: inspect subclasses overriding `filterEvent`, `postCreateWindow`, and drawing code paths.

