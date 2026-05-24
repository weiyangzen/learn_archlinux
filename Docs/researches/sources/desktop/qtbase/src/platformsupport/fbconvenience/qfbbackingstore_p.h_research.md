# Research: sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbbackingstore_p.h

Source group: `group-014502-4731302909c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/CMakeLists.txt`
- **Purpose:** Declares internal static module `FbSupportPrivate` for framebuffer convenience support in Qt platform code.
- **Important symbols/config:** `qt_internal_add_module`, `CONFIG_MODULE_NAME fb_support`, `STATIC`, `INTERNAL_MODULE`, `QT_NO_CAST_FROM_ASCII`, `NO_GENERATE_CPP_EXPORTS`.
- **Dependencies:** Links against `Qt::CorePrivate` and `Qt::GuiPrivate`; uses Qt private precompiled header `../../corelib/global/qt_pch.h`.
- **Integration role:** Collects and builds the fbconvenience implementation units (`qfbbackingstore`, `qfbcursor`, `qfbscreen`, `qfbvthandler`, `qfbwindow`) as a private backend support layer.
- **Risks:** Private/internal module ABI is unstable by design; downstream code should not rely on it as public API.
- **Study notes:** This file is the assembly map for the whole mini-stack; useful starting point for tracing compile-time feature composition.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbbackingstore.cpp`
- **Purpose:** Implements `QPlatformBackingStore` for framebuffer windows, managing an offscreen `QImage` and flush-to-screen requests.
- **Important symbols/config:** `QFbBackingStore::flush`, `resize`, `beginPaint/endPaint`, `lock/unlock`, constructor behavior with pending backing stores.
- **Dependencies:** `QFbWindow`, `QFbScreen`, `QPlatformWindow`, `QPainter`, `QScreen`.
- **Integration role:** Window painting writes into `mImage`; `flush()` tells `QFbWindow` to repaint regions, which propagates dirty areas to `QFbScreen` compositor.
- **Risks:** Uses `static_cast` on `window->handle()` and `screen()->handle()` assumptions; manual mutex lock/unlock (non-RAII) can be fragile if future changes add early returns/exceptions.
- **Study notes:** `beginPaint` clears alpha regions with `CompositionMode_Source`, which matters for correct transparency semantics in the compositor.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbbackingstore_p.h`
- **Purpose:** Private declaration of framebuffer backing store class.
- **Important symbols/config:** `QFbBackingStore : QPlatformBackingStore`, `paintDevice()`, `flush`, `resize`, `toImage`, `mImage`, `mImageMutex`.
- **Dependencies:** QPA backing store API (`qplatformbackingstore.h`), `QMutex`, Qt private globals.
- **Integration role:** Provides the paint device consumed by Qt paint engine and the image source consumed by `QFbScreen` compositing.
- **Risks:** API intentionally private and mutable; friend coupling (`friend class QFbWindow`) increases cross-class internal dependency.
- **Study notes:** Header confirms thread-safety intent around image access via explicit mutex interface.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbcursor.cpp`
- **Purpose:** Implements software cursor tracking, rendering, and pointer-device-driven visibility in framebuffer mode.
- **Important symbols/config:** `QFbCursor`, `QFbCursorDeviceListener`, `drawCursor`, `dirtyRect`, `setDirty`, `updateMouseStatus`; env var `QT_QPA_FB_HIDECURSOR`.
- **Dependencies:** `QFbScreen`, `QPlatformCursorImage`, `QGuiApplicationPrivate::inputDeviceManager`, `QInputDeviceManager`, `QPainter`, mouse events.
- **Integration role:** Marks dirty regions on movement/shape changes, then `QFbScreen` compositor redraws cursor over window content.
- **Risks:** Visibility toggling depends on pointer-device count, so hotplug behavior can affect cursor unexpectedly; geometry translations (global/local) are sensitive to multi-screen offsets.
- **Study notes:** Cursor scheduling is region-driven (`scheduleUpdate`) rather than continuous repaint, minimizing unnecessary compositing.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbcursor_p.h`
- **Purpose:** Private declarations for framebuffer cursor and pointer-device listener.
- **Important symbols/config:** `QFbCursorDeviceListener::hasMouse/onDeviceListChanged`, `QFbCursor` input/output methods, dirty/on-screen state fields.
- **Dependencies:** `QPlatformCursor`, `QInputDeviceManager` private API, `QObject`/signals-slots.
- **Integration role:** Bridges input-device notifications into cursor visibility and repaint invalidation paths.
- **Risks:** Direct use of Qt private input device manager API can shift across Qt versions.
- **Study notes:** State model is explicit (`mCurrentRect`, `mPrevRect`, `mDirty`, `mOnScreen`), useful for debugging cursor artifacts.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbscreen.cpp`
- **Purpose:** Core framebuffer compositor/screen implementation: manages window stack, dirty regions, redraw loop, and focus/top-window transitions.
- **Important symbols/config:** `addWindow/removeWindow/raise/lower`, `setDirty`, `scheduleUpdate`, `doRedraw`, `topWindow`, `topLevelAt`.
- **Dependencies:** `QFbWindow`, `QFbBackingStore`, `QFbCursor`, `QPainter`, `QCoreApplication` event posting, `QWindowSystemInterface`.
- **Integration role:** Central coordinator: consumes per-window backing stores and cursor state, composites into `mScreenImage`, tracks exposure/focus interactions.
- **Risks:** Heavy reliance on event-driven update batching; missed scheduling or stale geometry can leave visual artifacts. Manual painter lifetime and lock boundaries require discipline for thread safety/perf.
- **Study notes:** Composition order iterates window stack back-to-front (higher index first for background layers, topmost later), then overlays cursor with `SourceOver`.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbscreen_p.h`
- **Purpose:** Private interface for framebuffer screen/compositor object.
- **Important symbols/config:** `QFbScreen` flags (`DontForceFirstWindowToFullScreen`), window stack/dirty region members, geometry/depth/format accessors, `initializeCompositor`, `doRedraw`.
- **Dependencies:** `QPlatformScreen`, Qt core/gui geometry/image types, `QFbCursor`.
- **Integration role:** Defines the extension surface for platform-specific subclasses (`initialize`, `flags`, `topWindowChanged`, compositor hooks).
- **Risks:** Dual inheritance (`QObject`, `QPlatformScreen`) and friend access to `QFbWindow` increase coupling and lifecycle sensitivity.
- **Study notes:** `addPendingBackingStore` reveals a lifecycle workaround for window-handle creation ordering.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbvthandler.cpp`
- **Purpose:** Linux VT/TTY signal and keyboard-state handler for framebuffer apps (suspend/resume/interrupt behavior).
- **Important symbols/config:** `VTH_ENABLED` feature gate, `setTTYCursor`, `setKeyboardEnabled`, `handleSignal`, `handleInt`; env vars `QT_QPA_PRESERVE_CONSOLE_STATE`, `QT_QPA_NO_SIGNAL_HANDLER`, `QT_QPA_ENABLE_TERMINAL_KEYBOARD`.
- **Dependencies:** Linux-specific syscalls/ioctls (`socketpair`, `sigaction`, `ioctl`, `kill`), `QSocketNotifier`, Qt unix wrappers, `linux/kd.h`.
- **Integration role:** Protects terminal usability and app behavior across Ctrl+C/Ctrl+Z/SIGCONT; emits Qt signals (`interrupted`, `aboutToSuspend`, `resumed`) for higher-level integration.
- **Risks:** Platform-conditional behavior can diverge across builds; global static handler pointer (`vth`) implies singleton-like assumptions; `_exit(1)` bypasses normal teardown.
- **Study notes:** Signal handling uses self-pipe/socketpair pattern to defer unsafe work out of signal context into Qt event loop.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbvthandler_p.h`
- **Purpose:** Private declaration of VT handler object and related signals/slots.
- **Important symbols/config:** `QFbVtHandler` ctor/dtor, `interrupted/aboutToSuspend/resumed`, private `setKeyboardEnabled`, static `signalHandler`.
- **Dependencies:** `QObject`, `QSocketNotifier`, Qt private GUI globals.
- **Integration role:** Encapsulates terminal state transitions and exposes them as QObject signals for framebuffer platform plugin code.
- **Risks:** Stores raw file descriptors and tty mode state; correctness depends on constructor/destructor/signal flow always balancing state restoration.
- **Study notes:** Header makes clear this component is event-driven and tied to runtime signal delivery, not just startup/shutdown.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbwindow.cpp`
- **Purpose:** Implements framebuffer platform window behavior: visibility, geometry changes, stacking, state flags, and repaint dirty propagation.
- **Important symbols/config:** `QFbWindow`, atomic `winIdGenerator`, `setVisible`, `setGeometry`, `raise/lower`, `repaint`; env var `QT_QPA_FB_FORCE_FULLSCREEN`.
- **Dependencies:** `QFbScreen`, `QWindowSystemInterface`, `QPlatformWindow`, `QScreen`.
- **Integration role:** Acts as per-window bridge between Qt window events and screen compositor invalidation/focus/expose handling.
- **Risks:** First-window fullscreen policy is environment/flag dependent and may surprise apps; expose events are emitted in several branches and can be sensitive to geometry timing.
- **Study notes:** `repaint()` tracks `mOldGeometry` to invalidate both old and new positions on move, preventing stale pixels.

### `sources/desktop/qtbase/src/platformsupport/fbconvenience/qfbwindow_p.h`
- **Purpose:** Private declaration of framebuffer platform window class.
- **Important symbols/config:** Overrides for visibility/geometry/stacking/state; backing-store association APIs; `mOldGeometry`, `mWindowFlags`, `mWindowState`, `mWindowId`.
- **Dependencies:** `QPlatformWindow`, Qt private globals, forward refs to `QFbScreen` and `QFbBackingStore`.
- **Integration role:** Defines the contract used by screen compositor and backing store code to map window lifecycle and drawing updates.
- **Risks:** No keyboard/mouse grab support (`false` returns), so behavior differs from richer backends and may affect certain app assumptions.
- **Study notes:** Tight friendship/field access with `QFbScreen` highlights this backend’s intentionally compact, internally coupled architecture.

