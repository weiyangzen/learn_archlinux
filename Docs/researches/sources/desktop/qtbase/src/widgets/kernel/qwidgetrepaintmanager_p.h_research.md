# Research: sources/desktop/qtbase/src/widgets/kernel/qwidgetrepaintmanager_p.h

Source group: `group-014847-d11a7f897bde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qtooltip.cpp`
- **Purpose:** Implements runtime behavior of `QToolTip` via internal `QTipLabel` singleton widget (creation, reuse, placement, timing, hide logic, style/effects).
- **Important symbols/configuration:** `QTipLabel::instance`, `showText()`, `hideTip()/hideTipImmediately()`, `restartExpireTimer()`, `placeTip()`, `tipChanged()`, `Q_GLOBAL_STATIC(QPalette, tooltip_palette)`. Feature gates: `QT_CONFIG(tooltip/effects/style_stylesheet/wayland)`, OS branches (`Q_OS_WIN32`, `Q_OS_MACOS`, `Q_OS_QNX`, `Q_OS_WASM`).
- **Dependencies:** `QLabel`, `QWidgetPrivate`, `QStyle`, `QPlatformScreen/Cursor/Window`, `QHighDpi`, optional `qFadeEffect/qScrollEffect`, style sheet internals.
- **Integration role:** Central tooltip service used by widgets/actions; reacts to app-wide events through event filter and platform-specific positioning rules; uses inactive palette group and class font `"QTipLabel"`.
- **Risks:** Global singleton and app-wide event filter make lifecycle/order sensitive; many platform branches can diverge behavior; tooltip movement suppression when text unchanged may surprise callers.
- **Study notes:** Trace path `QWidget::setToolTip`/help events -> `QToolTip::showText()`; review timer logic (`expire` vs `hide`); inspect Wayland transient-parent/control-geometry special handling.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qtooltip.h`
- **Purpose:** Public API declaration for tooltips.
- **Important symbols/configuration:** Static-only `QToolTip` class, `showText(...)`, inline `hideText()`, `isVisible()`, `text()`, `palette/font` getters/setters. `QT_REQUIRE_CONFIG(tooltip)`.
- **Dependencies:** `QWidget`, `QPalette`, `QFont`, QtWidgets export macros.
- **Integration role:** Stable public entry point mapped to internal `QTipLabel` implementation.
- **Risks:** API implies global tooltip state; callers may assume per-widget isolation.
- **Study notes:** Compare signature defaults (`rect={}`, `msecShowTime=-1`) with runtime behavior in cpp.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qtooltip_p.h`
- **Purpose:** Private declaration of internal tooltip widget class.
- **Important symbols/configuration:** `QTipLabel final : QLabel`, timers (`QBasicTimer hideTimer/expireTimer`), singleton `instance`, tracked `widget/rect`, `fadingOut`; stylesheet slot under `QT_CONFIG(style_stylesheet)`.
- **Dependencies:** `QLabel`, `QToolTip`, event/paint/mouse/resize virtuals.
- **Integration role:** Internal engine behind public `QToolTip`.
- **Risks:** Private header explicitly unstable; external consumers must not depend on it.
- **Study notes:** Map each declared method to implementation in `qtooltip.cpp` for behavior understanding.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qtwidgetsglobal.h`
- **Purpose:** Public global include aggregator for QtWidgets module-level macros/config.
- **Important symbols/configuration:** Includes `qtguiglobal.h`, `qtwidgets-config.h`, `qtwidgetsexports.h`.
- **Dependencies:** QtGui global headers/config pipeline.
- **Integration role:** Shared baseline include across widgets headers.
- **Risks:** Minimal; mostly build-time/config coupling.
- **Study notes:** Useful for tracking export/config macro origins.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qtwidgetsglobal_p.h`
- **Purpose:** Private module-global header for QtWidgets internals.
- **Important symbols/configuration:** Includes public widgets global + private gui global + private widgets config.
- **Dependencies:** `qtguiglobal_p.h`, `qtwidgets-config_p.h`.
- **Integration role:** Internal compilation surface for private widget code.
- **Risks:** Private ABI instability by design.
- **Study notes:** Follow private feature macros from here into guarded code paths.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwhatsthis.cpp`
- **Purpose:** Implements “What’s This?” context-help mode and popup rendering.
- **Important symbols/configuration:** `QWhatsThat` popup widget (text/doc rendering, link activation), `QWhatsThisPrivate` global mode manager/event filter, optional `QWhatsThisAction` (`QT_CONFIG(action)`), cursor/accessibility updates.
- **Dependencies:** `QApplication`, `QHelpEvent`, `QTextDocument`, `QPlatformTheme` drop-shadow hint, `QAccessible` (optional), action/shortcut infrastructure.
- **Integration role:** Application-wide mode toggling (`enter/leave`) and per-widget help dispatch via `QEvent::WhatsThis`/`QueryWhatsThis`; integrates with widget/action `setWhatsThis`.
- **Risks:** Global singleton/event filter state; mode transitions can be disrupted by custom event handling; manual painting/path for rich text links.
- **Study notes:** Follow eventFilter decision table (mouse/key/custom attribute); inspect `say()` placement heuristics and link click event (`QWhatsThisClickedEvent`).

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwhatsthis.h`
- **Purpose:** Public API for “What’s This?” help.
- **Important symbols/configuration:** `enterWhatsThisMode()`, `inWhatsThisMode()`, `leaveWhatsThisMode()`, `showText()/hideText()`, optional `createAction()` (`QT_CONFIG(action)`).
- **Dependencies:** QObject/QCursor basics, QtWidgets global macros.
- **Integration role:** Front-door API used by apps/toolbars/menus for context help workflows.
- **Risks:** Global mode semantics affect whole UI.
- **Study notes:** Pair with `qwhatsthis.cpp` to understand action-triggered mode flow.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidget.h`
- **Purpose:** Core public `QWidget` API declaration for geometry, input, painting, windowing, actions, properties, and event virtuals.
- **Important symbols/configuration:** Massive `Q_PROPERTY` surface; feature-gated properties/APIs (`tooltip`, `whatsthis`, `action`, `shortcut`, `accessibility`, etc.); `QWidgetData` state struct; many inline convenience methods.
- **Dependencies:** QtCore/QtGui/QtWidgets primitives (`QObject`, `QPaintDevice`, events, palette/font, region, actions, layout, screen/window types).
- **Integration role:** Foundational class all higher-level widgets and helpers depend on (including tooltips, repaint manager, window container, widget actions).
- **Risks:** Very large API/state surface; subtle behavior from attribute bits and window flags; ABI sensitivity.
- **Study notes:** For this group, focus on APIs consumed by other files: `toolTip/whatsThis`, focus/mouse dispatch, mapping methods, `windowHandle/screen`, action convenience methods.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidget_p.h`
- **Purpose:** Private internals of `QWidget` (`QWidgetPrivate`, extra data structs, painting/backing-store, focus chain, platform hooks).
- **Important symbols/configuration:** `QWExtra/QTLWExtra`, `QWidgetPrivate` methods (`setVisible`, `invalidateBackingStore`, `drawWidget`, focus-chain helpers), internal bitfields (`renderToTexture`, `textureChildSeen`, etc.).
- **Dependencies:** Private Qt internals (`qobject_p`, `qapplication_p`, gesture/platform backing store internals), optional graphics view/effects.
- **Integration role:** Internal engine used by repaint manager, window wrapper, container, tooltip sizing/screen selection.
- **Risks:** High complexity and state coupling; private API changes ripple across many kernel files.
- **Study notes:** Track only call-sites used in this work item (`setScreenForPoint`, backing-store invalidation, focus/window handle helpers).

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetaction.cpp`
- **Purpose:** Implements `QWidgetAction` for action entries represented by custom widgets in containers.
- **Important symbols/configuration:** `setDefaultWidget`, `requestWidget/releaseWidget`, `createWidget/deleteWidget`, `createdWidgets`, event handling on `QEvent::ActionChanged`.
- **Dependencies:** `QAction`, `QWidget`, `QWidgetActionPrivate`, `QWidgetPrivate::isExplicitlyHidden`.
- **Integration role:** Bridge between action framework and widget containers (e.g., toolbars/menus) with lifecycle management for per-container widgets.
- **Risks:** Ownership/lifetime pitfalls (default widget single-use, created widget deletion timing via `deleteLater`).
- **Study notes:** Verify container obligations (`requestWidget`/`releaseWidget` pairing) and default-vs-created widget behavior.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetaction.h`
- **Purpose:** Public declaration of `QWidgetAction`.
- **Important symbols/configuration:** Virtual hooks `createWidget/deleteWidget`, management APIs `setDefaultWidget`, `requestWidget/releaseWidget`, protected `createdWidgets`.
- **Dependencies:** `QAction`, QtWidgets globals, `QT_REQUIRE_CONFIG(action)`.
- **Integration role:** Extension point for custom action visualizations.
- **Risks:** Misuse of ownership rules by subclasses/containers.
- **Study notes:** Read with cpp to understand default implementation assumptions.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetaction_p.h`
- **Purpose:** Private state for `QWidgetAction`.
- **Important symbols/configuration:** `defaultWidget` (`QPointer`), `createdWidgets` list, flags `defaultWidgetInUse`/`autoCreated`, `widgetDestroyed` cleanup helper.
- **Dependencies:** `qaction_widgets_p.h`, private widgets globals.
- **Integration role:** Tracks widget lifecycle and prevents dangling entries.
- **Risks:** Private-only contract; flag consistency crucial for reuse semantics.
- **Study notes:** Observe how cpp transitions `defaultWidgetInUse` across request/release/destructor.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetrepaintmanager.cpp`
- **Purpose:** Implements dirty-region tracking, repaint scheduling, backing-store sync/flush, texture-composition paths for top-level widgets.
- **Important symbols/configuration:** `QWidgetRepaintManager::markDirty/sync/paintAndFlush/flush`, `QPlatformTextureListWatcher`, static-content optimization, fast scroll/move env toggles (`QT_NO_FAST_MOVE`, `QT_NO_FAST_SCROLL`), `UpdateNow/UpdateLater`, `BufferValid/BufferInvalid`.
- **Dependencies:** `QBackingStore`, `QPlatformBackingStore`, `QWidgetPrivate`, `QWindowPrivate`, optional graphics effects/view, platform texture lists.
- **Integration role:** Core rendering pipeline between widget invalidation and platform presentation; used by QWidget internals and `QWidgetWindow`.
- **Risks:** Complex region math and async texture-lock synchronization; platform/RHI differences can cause stale frames or missed syncs if incorrect.
- **Study notes:** Follow full path: widget invalidation -> dirty accumulation -> `sendUpdateRequest` -> `paintAndFlush` -> `flush`; pay attention to render-to-texture special handling.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetrepaintmanager_p.h`
- **Purpose:** Private declaration of repaint manager API/state.
- **Important symbols/configuration:** enums `UpdateTime`, `BufferState`; templates for `markDirty`; dirty/static/flush tracking members.
- **Dependencies:** `QWidget`, `QBackingStore`, `QWidgetPrivate`.
- **Integration role:** Internal contract for repaint logic consumed from multiple kernel components.
- **Risks:** Private interface evolution can break internal callers if not updated together.
- **Study notes:** Cross-reference member fields with cpp lifecycle transitions for debugging repaint issues.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetsvariant.cpp`
- **Purpose:** Registers QtWidgets metatype helper into QVariant system.
- **Important symbols/configuration:** `QVariantWidgetsHelper::interfaceForType`, `qRegisterWidgetsVariant()`, `Q_CONSTRUCTOR_FUNCTION`.
- **Dependencies:** `qvariant`, `qmetatype_p`, widget metatype macro expansion (`QT_FOR_EACH_STATIC_WIDGETS_CLASS`).
- **Integration role:** Enables QVariant/metatype resolution for widgets module types at startup.
- **Risks:** Registration order/static init concerns if platform/toolchain behavior differs.
- **Study notes:** Useful for understanding how module-specific metatypes plug into global QVariant infra.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetwindow.cpp`
- **Purpose:** Implements `QWidgetWindow` (`QWindow` wrapper/adaptor) handling event translation, visibility sync, focus routing, expose/repaint coupling, and platform-window lifecycle for widgets.
- **Important symbols/configuration:** `QWidgetWindowPrivate::setVisible/eventReceiver/setFocusToTarget`, large `QWidgetWindow::event()` switch with handlers (`handleMouseEvent`, `handleExposeEvent`, `handleResizeEvent`, DnD, touch, tablet, context menu), globals `qt_button_down`, popup tracking variables.
- **Dependencies:** `QWindowPrivate`, `QWidgetPrivate`, `QWidgetRepaintManager`, `QApplicationPrivate`, QPA interfaces, optional accessibility/gestures/tablet/dnd/wheel.
- **Integration role:** Central adapter between native window-system events and QWidget event model; drives backing-store sync on expose/update.
- **Risks:** High event-flow complexity and reentrancy/lifetime hazards (uses `QPointer` guards); popup/modal edge cases are fragile.
- **Study notes:** Build an event-flow map from `event()` dispatch; inspect special cases: popup replay, focus transitions, DPR/screen-change repaint scheduling.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwidgetwindow_p.h`
- **Purpose:** Private declaration of `QWidgetWindow`.
- **Important symbols/configuration:** Handler method declarations for all event categories, focus helper enum, stored pointers (`m_widget`, drag target).
- **Dependencies:** `QWindow`, private Qt event internals, `QWidget`.
- **Integration role:** Internal interface for QWidget-QWindow bridging.
- **Risks:** Private header instability; behavior depends on matching cpp dispatch.
- **Study notes:** Use as index to handler responsibilities when navigating cpp.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwindowcontainer.cpp`
- **Purpose:** Implements `QWidget::createWindowContainer` and `QWindowContainer` for embedding `QWindow` inside QWidget hierarchy.
- **Important symbols/configuration:** `QWindowContainerPrivate` (`window`, `fakeParent`, `usesNativeWidgets`, `syncingFocus`), geometry sync, parent-chain native promotion, focus forwarding, drag/drop forwarding, paint “punch-through” fallback for stacked native child windows.
- **Dependencies:** `QWidgetPrivate`, `QWidgetWindow`, `QWindowPrivate`, `QPlatformIntegration`, optional `QMdiSubWindow`/`QAbstractScrollArea`.
- **Integration role:** Interop bridge for mixed QWidget/QWindow content; handles lifecycle/reparenting when container/toplevel changes.
- **Risks:** Known limitations documented in comments (stacking, rendering integration, focus behavior, performance with many native children); event filter must handle ownership changes safely.
- **Study notes:** Track orphan -> real parent transition on `Show`; review static helpers (`toplevelAboutToBeDestroyed`, `parentWasChanged/Moved/Raised/Lowered`) for reparent maintenance.

### FILE: `sources/desktop/qtbase/src/widgets/kernel/qwindowcontainer_p.h`
- **Purpose:** Private declaration for `QWindowContainer`.
- **Important symbols/configuration:** Constructor/destructor, `containedWindow()`, `minimumSizeHint()`, static parent-chain hooks, overridden `event`/`eventFilter`.
- **Dependencies:** private widgets globals, `QWidget`.
- **Integration role:** Internal API surface used by widget internals during parent/toplevel lifecycle transitions.
- **Risks:** Private contract; misuse of static hooks could desync embedded window parentage.
- **Study notes:** Pair with cpp to understand when each static hook is invoked in widget lifecycle.

