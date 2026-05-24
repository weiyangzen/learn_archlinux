# Research: sources/desktop/qtbase/src/gui/kernel/qoffscreensurface_platform.h

Source group: `group-014353-69e32580be31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/kernel/qinputdevice.cpp`
- **Purpose:** Implements `QInputDevice` lifecycle, device registry, seat/keyboard lookup, and debug formatting.
- **Important symbols/config:** Global `deviceList` + `devicesMutex`; `QInputDevicePrivate::registerDevice/unregisterDevice/fromId/isRegistered`; fallback `primaryKeyboard()` creation; equality by `systemId`.
- **Dependencies:** `QInputDevicePrivate`, `QPointingDevice`, `QWindowSystemInterface`, `QCoreApplication`, Qt logging categories.
- **Integration role:** Central runtime catalog for input devices used by event pipeline (`QInputEvent::device()`), including platform plugin registration.
- **Risks:** `operator==` only compares `systemId` (collision risk if plugins misuse IDs); fallback keyboard auto-creation can hide platform plugin defects; ambiguous core keyboard warns but still returns one.
- **Study notes:** Registry access is mutex-protected and copied before iteration in some calls to reduce lock duration.

## `sources/desktop/qtbase/src/gui/kernel/qinputdevice.h`
- **Purpose:** Public API for describing input device identity/type/capabilities/seat/geometry.
- **Important symbols/config:** `DeviceType`, `Capability` flags, properties (`name`, `type`, `capabilities`, `systemId`, `seatName`, `availableVirtualGeometry`), static `devices()/seatNames()/primaryKeyboard()`.
- **Dependencies:** `QObject`, `QRect`, meta-object system (`Q_PROPERTY`, `Q_FLAG`).
- **Integration role:** Stable app-facing read API over platform-provided input device objects.
- **Risks:** Public consumers may assume full hardware enumeration, but docs note platform incompleteness.
- **Study notes:** `capabilitiesChanged` is revisioned (`Q_REVISION(6, 9)`), relevant for QML/API compatibility.

## `sources/desktop/qtbase/src/gui/kernel/qinputdevice_p.h`
- **Purpose:** Private storage/mutators for `QInputDevice`.
- **Important symbols/config:** Synthetic ID generation (`nextId` starts at `1<<33` when OS ID missing); `setAvailableVirtualGeometry()` auto-adds `NormalizedPosition`; `qqExtra` extension pointer for Qt Quick.
- **Dependencies:** `QObjectPrivate`, private QtGui headers.
- **Integration role:** Internal state transitions + signal emission plumbing for platform/device backends.
- **Risks:** `qqExtra` is raw `void*` (ownership/type-safety external); synthetic ID strategy assumes no conflict with backend IDs.
- **Study notes:** `pointingDeviceType` gates debug stream delegation to `QPointingDevice`.

## `sources/desktop/qtbase/src/gui/kernel/qinputdevicemanager.cpp`
- **Purpose:** Internal hub for input-handler ↔ QtGui coordination on embedded/QPA stacks.
- **Important symbols/config:** `deviceCount()`, `setDeviceCount()` emitting `deviceListChanged`; `setCursorPos()` signal; cached `keyboardModifiers`.
- **Dependencies:** Private manager classes, Qt metatype registration.
- **Integration role:** Enables two-way runtime state exchange beyond one-way `QWindowSystemInterface`.
- **Risks:** Stale counts/modifier state if handlers fail to update manager.
- **Study notes:** Intended as internal infra, not general public API.

## `sources/desktop/qtbase/src/gui/kernel/qinputdevicemanager_p.h`
- **Purpose:** Internal QObject interface for device-count and cursor/modifier coordination.
- **Important symbols/config:** `DeviceType` enum (`Pointer/Keyboard/Touch/Tablet`), signals `deviceListChanged`, `cursorPositionChangeRequested`.
- **Dependencies:** QtCore QObject, private QtGui export macros.
- **Integration role:** Contract used by platform/input handlers.
- **Risks:** Enum width/order is ABI-sensitive for consumers in private API space.
- **Study notes:** Lightweight facade; implementation logic lives in `_p_p.h/.cpp`.

## `sources/desktop/qtbase/src/gui/kernel/qinputdevicemanager_p_p.h`
- **Purpose:** Private data implementation for `QInputDeviceManager`.
- **Important symbols/config:** `std::array<int, NumDeviceTypes> m_deviceCount`, `keyboardModifiers`, `setDeviceCount`.
- **Dependencies:** `QObjectPrivate`, C++ `<array>`.
- **Integration role:** Stores authoritative internal counters/state.
- **Risks:** No synchronization shown; assumes single-threaded or externally serialized updates.
- **Study notes:** `get()` helper offers direct private access for trusted internal code.

## `sources/desktop/qtbase/src/gui/kernel/qinputmethod.cpp`
- **Purpose:** Implements active input-method bridge (virtual keyboard, IM queries, composition actions).
- **Important symbols/config:** Geometry queries (`cursorRectangle`, `anchorRectangle`, `inputItemClipRectangle`), visibility (`show/hide/isVisible`), `update/reset/commit/invokeAction`, `queryFocusObject`.
- **Dependencies:** `QGuiApplication`, `QPlatformInputContext`, `QInputMethodQueryEvent`, private platform integration.
- **Integration role:** Connects focused editor widgets/items with platform IME/virtual keyboard services.
- **Risks:** Behavior depends on focus object implementing query API correctly; hidden-text capability fallback may disable IM unexpectedly on some platforms.
- **Study notes:** Supports both new invoke-based `inputMethodQuery(Qt::InputMethodQuery,QVariant)` and legacy event-based querying.

## `sources/desktop/qtbase/src/gui/kernel/qinputmethod.h`
- **Purpose:** Public API for querying/controlling input method state.
- **Important symbols/config:** Properties for keyboard/cursor/anchor rectangles, visibility, animation, locale, direction; `Action` enum; slots `show/hide/update/reset/commit/invokeAction`.
- **Dependencies:** QObject + Qt meta-object property/signals.
- **Integration role:** App/QML-facing control surface (`Qt.inputMethod` in QML).
- **Risks:** Misuse of `show/hide` can fight platform/editor-driven IM visibility policy.
- **Study notes:** Constructor/destructor are private; managed by Qt internals.

## `sources/desktop/qtbase/src/gui/kernel/qinputmethod_p.h`
- **Purpose:** Private backing state and platform-input-context access.
- **Important symbols/config:** `platformInputContext()` with `testContext` override, `inputItemTransform`, `inputRectangle`, `objectAcceptsInputMethod`.
- **Dependencies:** private GUI app/platform headers, `QTransform`.
- **Integration role:** Internal logic for IM enablement and geometry transform maintenance.
- **Risks:** `testContext` injection path can diverge behavior from production if tests incomplete.
- **Study notes:** Declares focus-object wiring helpers (`_q_connectFocusObject/_q_checkFocusObject`) used elsewhere.

## `sources/desktop/qtbase/src/gui/kernel/qinternalmimedata.cpp`
- **Purpose:** Internal MIME adapter with Qt/system format bridging, especially image/color conversions.
- **Important symbols/config:** `application/x-qt-image` aliasing; image format discovery via `QImageReader/Writer`; `application/x-color` 8-byte conversion; helper APIs `formatsHelper/hasFormatHelper/renderDataHelper`.
- **Dependencies:** `QMimeData`, `QImage`, `QBuffer`, image codecs.
- **Integration role:** Clipboard/drag-drop backend interop layer between platform MIME formats and Qt abstractions.
- **Risks:** Conversion fallback mutates object temporarily (`setData`/`clear`); color parsing assumes exact 8-byte payload; encode path depends on codec availability.
- **Study notes:** Prefers PNG at front when enumerating image MIME types.

## `sources/desktop/qtbase/src/gui/kernel/qinternalmimedata_p.h`
- **Purpose:** Abstract internal MIME data base class with system-specific hooks.
- **Important symbols/config:** Pure virtual `hasFormat_sys/forms_sys/retrieveData_sys`; overridden `retrieveData`.
- **Dependencies:** `QMimeData`, QVariant/meta-type infrastructure.
- **Integration role:** Enables platform-specific subclasses while centralizing conversion logic.
- **Risks:** Subclass contract errors can break clipboard/drag MIME behavior globally.
- **Study notes:** Marked private convenience API, not stable.

## `sources/desktop/qtbase/src/gui/kernel/qkeymapper.cpp`
- **Purpose:** Computes possible key combinations for incoming key events through platform mapper.
- **Important symbols/config:** `possibleKeys(const QKeyEvent*)`; singleton `QKeyMapper::instance()`; native-interface resolution for evdev/vxworks.
- **Dependencies:** `QPlatformIntegration`, `QPlatformKeyMapper`, `QKeySequence` (debug output).
- **Integration role:** Core shortcut-matching input normalization layer.
- **Risks:** Fallback heuristic may produce ambiguous combos on complex layouts if platform mapper returns empty.
- **Study notes:** Debug path prints native text sequence variants for diagnostics.

## `sources/desktop/qtbase/src/gui/kernel/qkeymapper_p.h`
- **Purpose:** Internal key-mapper interface + native extension contracts.
- **Important symbols/config:** `QEvdevKeyMapper`/`QVxKeyMapper` interfaces (`loadKeymap`, `switchLang`).
- **Dependencies:** QObject, native interface macros.
- **Integration role:** Provides optional backend-specific control hooks.
- **Risks:** Private interface ABI and feature-guard (`QT_CONFIG`) variations across builds.
- **Study notes:** Not part of public API surface despite exported symbols.

## `sources/desktop/qtbase/src/gui/kernel/qkeysequence.cpp`
- **Purpose:** Implements key-sequence construction, parsing/encoding, matching, serialization, and platform-specific text rendering.
- **Important symbols/config:** `QKeySequencePrivate::decodeString/encodeString/keyName`; `keyBindings(StandardKey)` via platform theme; Apple glyph mapping + `AA_MacDontSwapCtrlAndMeta`; `qt_set_sequence_auto_mnemonic`.
- **Dependencies:** `QGuiApplicationPrivate`, `QPlatformTheme`, translation context `"QShortcut"`, optional datastream/debug support.
- **Integration role:** Foundation for shortcuts, menu display strings, and portable persistence.
- **Risks:** Parsing is locale/translation sensitive; manual string shortcuts can fail across keyboard layouts; mnemonic extraction warns on multiple `&`.
- **Study notes:** This chunk includes extensive docs/key name tables and core parser/formatter logic; behavior is highly platform-conditional.

## `sources/desktop/qtbase/src/gui/kernel/qkeysequence.h`
- **Purpose:** Public value type for shortcut sequences (up to 4 key chords).
- **Important symbols/config:** `StandardKey`, `SequenceFormat`, `SequenceMatch`, conversion to/from string, list conversions, `mnemonic`, `keyBindings`.
- **Dependencies:** Qt core/value-type macros, optional datastream/debug operators.
- **Integration role:** Public shortcut representation used by actions, shortcut map, persistence.
- **Risks:** Constructor from raw ints is low-level and easier to misuse than standard/custom string APIs.
- **Study notes:** `QT_REQUIRE_CONFIG(shortcut)` gates availability at build time.

## `sources/desktop/qtbase/src/gui/kernel/qkeysequence_p.h`
- **Purpose:** Private storage/utility definitions for `QKeySequence`.
- **Important symbols/config:** `QKeySequencePrivate::MaxKeyCount=4`; refcounted implicit sharing; `QKeyBinding` struct.
- **Dependencies:** private QtGui headers + `<algorithm>`.
- **Integration role:** Shared parsing/encoding backend also reused by internal components (e.g., dbus menu export note).
- **Risks:** Private ABI; changing `MaxKeyCount` has broad ripple (asserts/docs/streaming).
- **Study notes:** Copy ctor performs bounded array copy via checked iterator macros.

## `sources/desktop/qtbase/src/gui/kernel/qoffscreensurface.cpp`
- **Purpose:** Offscreen render target abstraction for OpenGL context usage without visible window.
- **Important symbols/config:** `create()/destroy()/isValid()`, fallback to hidden `QWindow` if platform offscreen unsupported, `setScreen` recreation behavior, surface lifecycle events (`SurfaceCreated`, `SurfaceAboutToBeDestroyed`).
- **Dependencies:** QPA integration (`createPlatformOffscreenSurface`), `QWindow`, screen management, private window internals.
- **Integration role:** Enables resource uploads/FBO rendering from worker-thread contexts (creation/destruction on GUI thread).
- **Risks:** GUI-thread requirement for fallback window path; format compatibility pitfalls if requested format not actual window/context format.
- **Study notes:** Removes fallback window from global window list to survive app-close event-loop edge cases.

## `sources/desktop/qtbase/src/gui/kernel/qoffscreensurface.h`
- **Purpose:** Public API for offscreen surfaces.
- **Important symbols/config:** `create/destroy`, format/query methods, `screenChanged`, native interface accessor.
- **Dependencies:** `QObject`, `QSurface`, native interface framework.
- **Integration role:** App-facing counterpart used with `QOpenGLContext::makeCurrent`.
- **Risks:** Caller may assume pixel-readback semantics; class is for render target context binding, not direct pixel access.
- **Study notes:** Includes platform extension header for native handles.

## `sources/desktop/qtbase/src/gui/kernel/qoffscreensurface_p.h`
- **Purpose:** Private storage for `QOffscreenSurface`.
- **Important symbols/config:** Holds platform surface pointer, fallback `QWindow*`, requested format, target screen, default size `(1,1)`.
- **Dependencies:** `QPlatformOffscreenSurface`, `QWindowPrivate`.
- **Integration role:** Encapsulates dual implementation strategy (native offscreen vs hidden window).
- **Risks:** Raw pointer ownership requires strict create/destroy discipline.
- **Study notes:** `surfaceType` defaults to `OpenGLSurface`.

## `sources/desktop/qtbase/src/gui/kernel/qoffscreensurface_platform.h`
- **Purpose:** Native interface API definitions for `QOffscreenSurface`.
- **Important symbols/config:** Android-specific `QNativeInterface::QAndroidOffscreenSurface` (`fromNative`, `nativeSurface`).
- **Dependencies:** Native interface macros, optional `ANativeWindow`.
- **Integration role:** Escape hatch for platform-native interop.
- **Risks:** Marked source/binary compatibility risk across Qt versions.
- **Study notes:** Platform-gated API surface.

## `sources/desktop/qtbase/src/gui/kernel/qopenglcontext.cpp`
- **Purpose:** Core OpenGL context lifecycle, current-context tracking, sharing groups, function access, and resource cleanup orchestration.
- **Important symbols/config:** TLS current context (`qwindow_context_storage`), global share context (`qt_gl_global_share_context`), `create/destroy/makeCurrent/doneCurrent/swapBuffers`, `QOpenGLContextGroup`, shared-resource classes, renderer-specific workaround toggles.
- **Dependencies:** QPA OpenGL context integration, threading primitives, OpenGL functions/extensions, screen/surface APIs.
- **Integration role:** Central bridge between Qt rendering stack and native GL drivers/platform contexts.
- **Risks:** Strict thread-affinity constraints (`qFatal` on violation unless app attribute disables check); context-loss handling requires caller recovery; renderer heuristics/env vars control workaround flags.
- **Study notes:** `destroy()` emits `aboutToBeDestroyed` before teardown and drains pending shared resource deletions via share-group machinery.

## `sources/desktop/qtbase/src/gui/kernel/qopenglcontext.h`
- **Purpose:** Public API for creating/managing OpenGL contexts and share groups.
- **Important symbols/config:** context format/share/screen setters, current/swap/proc-address APIs, extension queries, `globalShareContext`, native interface accessor, `aboutToBeDestroyed`.
- **Dependencies:** `QSurfaceFormat`, `QSurface`, `QOpenGLFunctions`, native interface framework.
- **Integration role:** Primary app-facing OpenGL context control surface in QtGui.
- **Risks:** Misusing `globalShareContext` (making it current) is explicitly warned against.
- **Study notes:** Entire header gated by `#ifndef QT_NO_OPENGL`.

## `sources/desktop/qtbase/src/gui/kernel/qopenglcontext_p.h`
- **Purpose:** Private internals for GL context/share-group/resource bookkeeping.
- **Important symbols/config:** `QOpenGLSharedResource`, `QOpenGLSharedResourceGuard`, `QOpenGLMultiGroupSharedResource`, `QOpenGLContextPrivate` state (workarounds, function helpers, default FBO redirect, debug trackers).
- **Dependencies:** private QObject machinery, mutexes, Qt containers/atomics.
- **Integration role:** Safe deferred cleanup and cross-context shared-resource lifetime management.
- **Risks:** Complex concurrency/lifetime paths; pending deletion queue relies on contexts becoming current.
- **Study notes:** Debug makeCurrent tracker detects swapBuffers without matching makeCurrent.

## `sources/desktop/qtbase/src/gui/kernel/qopenglcontext_platform.h`
- **Purpose:** Native interface contracts for platform-specific GL context interop.
- **Important symbols/config:** `QCocoaGLContext`, `QWGLContext`, `QGLXContext`, `QEGLContext` with `fromNative` and native handle access.
- **Dependencies:** platform types (`NSOpenGLContext`, `HGLRC`, `GLXContext`, `EGLContext`...), native interface macros.
- **Integration role:** Enables adopting/exporting native contexts in Qt abstraction.
- **Risks:** Versioned native interface API may break across Qt releases; platform conditional availability.
- **Study notes:** `QEGLContext` includes `invalidateContext()` hook for external invalidation scenarios.

## `sources/desktop/qtbase/src/gui/kernel/qpaintdevicewindow.cpp`
- **Purpose:** Implements window update/paint scheduling for `QPaintDeviceWindow`.
- **Important symbols/config:** Dirty region accumulation (`update` overloads), `event()` handling for `UpdateRequest/Paint/Resize`, metric mapping to screen DPI/physical sizes.
- **Dependencies:** `QWindow`, `QPaintDevice`, `QScreen`, private `QPaintDeviceWindowPrivate`.
- **Integration role:** Base event/paint infrastructure for subclasses (e.g., GL-backed paint windows).
- **Risks:** No-op default `paintEvent`; subclasses must implement painting path correctly; exposed-state gating can defer updates.
- **Study notes:** Paint event path intentionally avoids `QExposeEvent::region()` due to platform inconsistency.

## `sources/desktop/qtbase/src/gui/kernel/qpaintdevicewindow.h`
- **Purpose:** Public/protected interface for a `QWindow` that is also a `QPaintDevice`.
- **Important symbols/config:** `update()` API, overridable `paintEvent`, `metric`, `event`, hidden `paintEngine` override.
- **Dependencies:** QtGui window + paint device classes.
- **Integration role:** Convenience base for custom render windows in QtGui layer.
- **Risks:** Not intended as direct end-user class (docs emphasize subclass use).
- **Study notes:** Re-exports `width/height/devicePixelRatio` from `QWindow`.

## `sources/desktop/qtbase/src/gui/kernel/qpaintdevicewindow_p.h`
- **Purpose:** Private helper implementing dirty-region paint/flush lifecycle.
- **Important symbols/config:** Hooks `beginPaint/endPaint/flush/handleResizeEvent`, `paint()`, `doFlush()`, `handleUpdateEvent()`, `markWindowAsDirty()`.
- **Dependencies:** `QWindowPrivate`, `QPaintEvent`, `QRegion`.
- **Integration role:** Shared reusable backend for subclasses with different rendering backends.
- **Risks:** Hook implementations must preserve ordering (`beginPaint` → `paintEvent` → `endPaint` → `flush`).
- **Study notes:** Clears painted portion from `dirtyRegion` before calling virtual hooks so recursive `update()` calls work predictably.

