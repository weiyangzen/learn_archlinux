## `sources/desktop/qtbase/src/widgets/kernel/qwidget.cpp` (chunk `00001/00002`, bytes `0-262144`)

- **Purpose**
  - Core implementation of `QWidget` and `QWidgetPrivate` lifecycle/state machinery for Qt Widgets.
  - Bridges high-level widget API (geometry, visibility, focus, style, palette/font, actions, rendering) to low-level platform window/backing-store behavior.

- **Important symbols and configuration**
  - Core classes/functions: `QWidget`, `QWidgetPrivate`, `QWidgetWindow`, `QWidgetRepaintManager`, `QWidgetEffectSourcePrivate`, `qt_qpa_set_cursor`, `q_evaluateRhiConfig`.
  - Lifecycle: `QWidgetPrivate::init/create/createWinId/createTLSysExtra/deleteTLSysExtra`, `QWidget::~QWidget`.
  - Paint pipeline: `drawWidget`, `paintBackground`, `syncBackingStore`, `paintOnScreen`, `render`, `render_helper`, `prepareToRender`.
  - Geometry/state: `setGeometry_sys`, `move`, `resize`, `setWindowState`, `saveGeometry/restoreGeometry`.
  - Property propagation: palette/font/layoutDirection/locale propagation via resolve-mask logic.
  - Focus chain/proxy logic: `setFocus`, `clearFocus`, `setFocusProxy`, `setTabOrder`, `focusNextPrevChild`.
  - Feature/config gates: many `#if QT_CONFIG(...)` blocks (`style_stylesheet`, `graphicseffect`, `graphicsview`, `accessibility`, `tooltip`, `wayland`, `xcb`, etc.).
  - Env toggles seen in code: `QT_ONSCREEN_PAINT`, `QT_WIDGETS_NO_CHILD_RHI`, `QT_NO_SUBTRACTOPAQUESIBLINGS`, `QT_USE_NATIVE_WINDOWS`.

- **Dependencies**
  - Heavy coupling to `QtWidgets`, `QtGui`, and QPA internals (`QPlatformWindow`, `QWindowPrivate`, backing store/RHI support).
  - Uses event system (`QCoreApplication::sendEvent/postEvent/sendSpontaneousEvent`) extensively.
  - Integrates with optional subsystems: accessibility, graphics effects/view, stylesheet engine, actions/shortcuts, input method.

- **Integration role**
  - Acts as the central “glue” between public `QWidget` API and platform/windowing backend.
  - Coordinates painting, focus, modality, native-window creation, and property inheritance across the widget tree.
  - Ensures consistency between logical widget tree and native resources (`WId`, `QWindow`, transient parent relationships, screen assignment).

- **Risks / sharp edges**
  - High reentrancy risk from event-driven calls (`move/resize/focus/style` may trigger immediate events).
  - Many platform-conditional paths and feature gates can diverge behavior.
  - Native-vs-alien widget transitions (`winId()`, `WA_NativeWindow`) can force ancestor creation and change runtime assumptions.
  - Paint correctness depends on opaque/mask/effect flags; subtle clipping/overdraw bugs are possible.
  - `saveGeometry/restoreGeometry` includes compatibility/version logic and DPI/screen heuristics that can fail on unusual multi-screen setups.
  - Global/static state (`mapper`, `allWidgets`, counters, cursor tracking) increases coupling and debugging complexity.
  - Chunk ends mid-function (`safeAreaMargins()` debug branch), so full safe-area behavior is only partially visible here.

- **Study notes**
  - Good entry points: `QWidgetPrivate::init`, `create`, `drawWidget`, `setGeometry_sys`, `setFocus`.
  - Track state via widget attributes (`WA_*`) and `QWidgetData` fields; many behaviors are attribute-driven.
  - For rendering issues, follow: `update()/repaint` -> repaint manager/`syncBackingStore` -> `drawWidget`.
  - For native handle issues, follow: `winId()` -> `createWinId()` -> `create()` -> `QWidgetWindow/QWindow` setup.
