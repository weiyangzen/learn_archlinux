# Research: sources/desktop/qtbase/src/gui/kernel/qplatformgraphicsbufferhelper.cpp

Source group: `group-014354-9b348e629a07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qpalette.cpp`
- **Purpose:** Implements `QPalette` behavior: construction defaults, brush/color mutation, implicit sharing detach, equality/resolve logic, streaming, and debug printing.
- **Important symbols/config:** `qt_placeholder_from_text()` (derives `PlaceholderText`), `qt_ensure_default_accent_color()` (fills `Accent`, defaults to `Highlight`), `resolveMask` bit logic (`QPalettePrivate::bitPosition()`), `allResolveMask()`, copy-on-write `detach()`.
- **Dependencies:** `qpalette_p.h`, `qguiapplication_p.h` (app palette + shutdown guard patterns), `QDataStream`, `QMetaEnum`, `QVariant`, `QDebug`.
- **Integration role:** Core palette engine for QWidget/QtGui state coloring; ties style/application palette defaults to runtime role resolution and serialization compatibility across Qt stream versions.
- **Risks:** Resolve-bit mapping is subtle (`Accent` shares `NoRole` bit-position semantics); enum/order changes can silently break serialization and resolve behavior; many APIs rely on `Current` group fallback and warning paths.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qpalette.h`
- **Purpose:** Public API declaration for `QPalette` value type.
- **Important symbols/config:** `ColorGroup`/`ColorRole` enum order is ABI/serialization critical; `ResolveMask = quint64`; move/swap support; convenience role accessors.
- **Dependencies:** `QColor`, `QBrush`, `QVariant`, datastream/debug stream declarations.
- **Integration role:** Contract consumed broadly by widgets/styles/theme code and by streaming/metatype systems.
- **Risks:** Header warns not to reorder role/group enums; `NColorRoles` growth must still fit resolve-mask width assumptions.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qpalette_p.h`
- **Purpose:** Private storage/model for `QPalette`.
- **Important symbols/config:** `QPalettePrivate::Data` (`QBrush br[NColorGroups][NColorRoles]`, unique `ser_no`), atomic counters, `bitPosition()` remapping `Accent -> NoRole`.
- **Dependencies:** `QExplicitlySharedDataPointer`, `QAtomicInt`, `qToUnderlying`.
- **Integration role:** Enables implicit sharing + cache key identity and resolve-bit addressing.
- **Risks:** Private bit math is tightly coupled to public enum layout; changing role counts or mask type needs coordinated updates.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qpixelformat.cpp`
- **Purpose:** Documentation-heavy implementation unit plus debug stream and YUV creation helper for `QPixelFormat`.
- **Important symbols/config:** `QtPrivate::QPixelFormat_createYUV()` maps `YUVLayout` to fixed `bits_per_pixel`; `operator<<` prints normalized format summary.
- **Dependencies:** `qpixelformat.h`, `QDebug`.
- **Integration role:** Central utility for describing pixel memory layout across `QImage`/buffer subsystems.
- **Risks:** YUV bpp table must stay correct for all layouts; debug output logic assumes internal field semantics in header.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qpixelformat.h`
- **Purpose:** Defines compact `QPixelFormat` bit-packed value type and helper constructors (`qPixelFormatRgba`, `qPixelFormatYuv`, etc.).
- **Important symbols/config:** Field widths/offset static asserts; `resolveByteOrder()` special-cases `UnsignedByte`; constexpr accessors for channel sizes/alpha/type/order.
- **Dependencies:** Qt global/objectdefs, endian macros.
- **Integration role:** Low-level format descriptor used by graphics buffers, image conversions, GL upload codepaths.
- **Risks:** Bitfield packing ABI is fixed (`sizeof == quint64`); any field-width change is breaking; byte-order semantics can be misread (unit-level endian, not channel reordering).

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformclipboard.cpp`
- **Purpose:** Default QPA clipboard backend implementation when platform plugin does not provide richer behavior.
- **Important symbols/config:** `QClipboardData` global static owning `QMimeData*`; `emitChanged()` guard against shutdown (`is_app_closing`).
- **Dependencies:** `qplatformclipboard.h`, `qguiapplication_p.h`, `QMimeData`.
- **Integration role:** Provides baseline Clipboard mode support for `QGuiApplication::clipboard()`.
- **Risks:** Only supports `QClipboard::Clipboard`; ownership transfer of `QMimeData*` is manual and replaces previous data.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformclipboard.h`
- **Purpose:** QPA interface for clipboard backends.
- **Important symbols/config:** Virtual `mimeData/setMimeData/supportsMode/ownsMode`; `emitChanged()` helper.
- **Dependencies:** `QClipboard`, `QMimeData` forward usage.
- **Integration role:** Implemented by platform plugins, consumed by QtGui clipboard facade.
- **Risks:** API is QPA-internal and unstable across versions; mode support beyond Clipboard requires plugin override.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformcursor.cpp`
- **Purpose:** Base cursor backend behavior plus built-in bitmap cursor image table.
- **Important symbols/config:** `QPlatformCursor::pos/setPos/size`; `setPos()` fallback synthesizes mouse event + one-time warning; `QPlatformCursorImage` static cursor tables and bitmap decoding.
- **Dependencies:** `QGuiApplication`, `QWindowSystemInterface`, `QImage/QBitmap/QPainter`, `qplatformscreen`.
- **Integration role:** Fallback cursor management for QPA plugins; supplies standard cursor shapes when native cursors unavailable.
- **Risks:** Large static cursor bitmap tables are maintenance-heavy; fallback `setPos()` is emulation (not true system cursor movement); static globals not explicitly freed.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformcursor.h`
- **Purpose:** QPA cursor abstractions (`QPlatformCursor`, `QPlatformCursorImage`).
- **Important symbols/config:** Mandatory `changeCursor()` (unless cursor disabled), optional override-cursor capability flags, cursor image creation/set APIs.
- **Dependencies:** `QObject`, `QImage`, `QMouseEvent`, `QCursor`, `qplatformscreen`.
- **Integration role:** Platform plugin contract for pointer cursor visuals and pointer-position control.
- **Risks:** Capability flags are global/static (`m_capabilities`), so behavior can become process-wide and must be set carefully.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformdialoghelper.cpp`
- **Purpose:** Implements dialog helper infrastructure and option-carrier objects for font/color/file/message dialogs.
- **Important symbols/config:** `buttonRoleLayouts` matrix by orientation+policy; `Q*DialogOptions` copyable via “Combined” private/public structs and `QSharedPointer::create`; file-filter regex parsing; static color palettes (`QColorDialogStaticData`).
- **Dependencies:** `QCoreApplication`, `QRegularExpression` (optional), `QUrl`, `QDir`, `QPixmap`, Qt metatype registration.
- **Integration role:** Shared cross-platform dialog option model + default policy logic used by platform/native dialog helpers.
- **Risks:** Layout matrices and role flags (`Reverse`, `Stretch`) are easy to desync from button-box semantics; global static custom colors are process-global mutable state.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformdialoghelper.h`
- **Purpose:** Declares QPA dialog helper interfaces and associated option classes.
- **Important symbols/config:** `QPlatformDialogHelper` base (`exec/show/hide` pure virtual), `StandardButton` bitmask compatibility requirements, per-dialog option enums, helper signals.
- **Dependencies:** QtCore containers/shared pointers, `QDir`, `QUrl`, `QPixmap`, `QRgb`.
- **Integration role:** Core ABI for native dialog plugins and Qt dialog wrappers.
- **Risks:** Comments explicitly require enum sync with `QDialogButtonBox`/`QMessageBox`; mismatch would break behavior and button mapping.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformdrag.cpp`
- **Purpose:** Base drag-and-drop backend logic and response value objects.
- **Important symbols/config:** `QPlatformDropQtResponse`, `QPlatformDragQtResponse`, `defaultAction()` modifier mapping and fallback action selection, `updateAction()` emitting `QDrag::actionChanged`, default pixmap singleton.
- **Dependencies:** `qdnd_p.h` (`QDragManager`), `QGuiApplication`, `QEventLoop`.
- **Integration role:** Shared drag behavior for QPA plugins; default fallback used by `QSimpleDrag`-style in-process DnD.
- **Risks:** `updateAction()` assumes `currentDrag()` non-null at emit site; modifier precedence and fallback order are policy-sensitive.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformdrag.h`
- **Purpose:** QPA drag backend interface declarations.
- **Important symbols/config:** Pure virtual `drag(QDrag*)`; overridable `cancelDrag`, `defaultAction`, `ownsDragObject`; response classes for drop/drag answers.
- **Dependencies:** `QPixmap`, Qt DnD config gate.
- **Integration role:** Implemented by platform plugins to bridge native DnD systems.
- **Risks:** Ownership contract (`ownsDragObject`) must match implementation or `QDrag` lifetime bugs can occur.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformgraphicsbuffer.cpp`
- **Purpose:** Base abstraction for native graphics buffers with lock/unlock semantics.
- **Important symbols/config:** `AccessType` lock flags, `lock()` delegates to `doLock()` and tracks granted access, `unlock()` emits `unlocked(previous)`, defaults for `bindToTexture/data/bytesPerLine` return failure/null.
- **Dependencies:** OpenGL headers for docs/context expectations, `QPixelFormat`.
- **Integration role:** Shared base for platform buffer implementations consumed by rendering/upload helpers.
- **Risks:** Derived classes must honor atomic lock semantics (all requested types or fail); default methods are inert, so misuse can silently no-op if subclass incomplete.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformgraphicsbuffer.h`
- **Purpose:** Declares `QPlatformGraphicsBuffer` interface.
- **Important symbols/config:** `AccessTypes` flags, `Origin` enum, pure virtual `doLock/doUnlock`, signal `unlocked`.
- **Dependencies:** `QObject`, `QSize`, `QRect`, `QPixelFormat`.
- **Integration role:** Contract between platform buffers and higher-level texture upload/compositor code.
- **Risks:** Incorrect `bytesPerLine/data/origin` implementations in subclasses can cause rendering corruption.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformgraphicsbufferhelper.cpp`
- **Purpose:** Utility functions to lock graphics buffers and upload/bind them into current GL texture.
- **Important symbols/config:** `lockAndBindToTexture()` tries `TextureAccess` first, then SW fallback; `bindSWToTexture()` maps `QImage::Format` to GL formats/types, handles row-length/subrect edge cases and GLES2 limitations.
- **Dependencies:** `QPlatformGraphicsBuffer`, `QOpenGLContext/Functions`, `QImage`, GL constants.
- **Integration role:** Glue between generic graphics buffers and OpenGL texture paths in QtGui/scenegraph-like consumers.
- **Risks:** Format conversion path has subtle pitfalls (`image.convertTo(...)` call here is suspicious vs typical `convertToFormat` usage); GL row-length handling differs across GLES versions; assumes 4-byte channels in several calculations.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformgraphicsbufferhelper.h`
- **Purpose:** Declares graphics-buffer helper APIs.
- **Important symbols/config:** Exported `lockAndBindToTexture`; internal `bindSWToTexture`.
- **Dependencies:** `qplatformgraphicsbuffer.h`.
- **Integration role:** Public-in-module entry for shared GL upload helpers.
- **Risks:** Caller must manage lock lifecycle and trust out-params (`swizzle`, `premultiplied`) correctly.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatforminputcontext.cpp`
- **Purpose:** Base input method context implementation plus utility coordinate/query helpers.
- **Important symbols/config:** Deferred init of `m_inputDirection` via queued invoke; emit helpers (`emitKeyboardRectChanged`, etc.); static `setSelectionOnFocusObject` and query/geometry conversion using `QHighDpi`.
- **Dependencies:** `QGuiApplication`, `QInputMethod`, `qplatforminputcontext_p.h`, `qhighdpiscaling_p.h`, `QTransform`.
- **Integration role:** Core IME abstraction used by platform input method plugins and `QInputMethod`.
- **Risks:** Default `isValid()` false means plugins must override; static `s_inputMethodAccepted` is global state; focus/coordinate transforms are easy failure points with mixed DPI/transforms.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatforminputcontext.h`
- **Purpose:** Declares QPA input context interface.
- **Important symbols/config:** `Capability::HiddenTextCapability`; panel visibility/animation/locale/direction/focus hooks; static focus query/rect helpers.
- **Dependencies:** `QInputMethod`.
- **Integration role:** Plugin contract for virtual keyboard/IME systems.
- **Risks:** API is internal QPA and may change; implementers must emit matching QInputMethod signals when state changes.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatforminputcontext_p.h`
- **Purpose:** Private companion for `QPlatformInputContext`.
- **Important symbols/config:** `QPlatformInputContextPrivate` with static `s_inputMethodAccepted` and setter/accessor.
- **Dependencies:** `QObjectPrivate`, `qtguiglobal_p.h`.
- **Integration role:** Shared private state bridged by GUI internals.
- **Risks:** Global static acceptance flag can cause cross-widget/plugin coupling if not updated consistently.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatforminputcontextfactory.cpp`
- **Purpose:** Factory for loading input context plugins and selecting requested module(s).
- **Important symbols/config:** Reads `QT_IM_MODULES` (semicolon list) then `QT_IM_MODULE`; `QFactoryLoader` path `/platforminputcontexts`; key parsing supports `name:param:param`.
- **Dependencies:** `qplatforminputcontextplugin_p.h`, `qfactoryloader_p.h`, env access (`qgetenv`), settings-config gates.
- **Integration role:** Runtime plugin discovery/instantiation for IME backend.
- **Risks:** Environment-variable parsing/order determines behavior; invalid plugin instances are created then deleted if `!isValid()`.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatforminputcontextfactory_p.h`
- **Purpose:** Private header for input context factory API.
- **Important symbols/config:** Static `keys/requested/create` overloads.
- **Dependencies:** `QStringList`, private Qt GUI globals.
- **Integration role:** Internal entrypoint used by GUI application startup/plugin setup.
- **Risks:** Private API stability not guaranteed.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatforminputcontextplugin.cpp`
- **Purpose:** Minimal ctor/dtor implementation for plugin base class.
- **Important symbols/config:** `QPlatformInputContextPlugin` QObject base plumbing.
- **Dependencies:** `qplatforminputcontextplugin_p.h`.
- **Integration role:** Required base for plugin metadata + factory instantiation.
- **Risks:** None significant here; behavior defined in subclasses.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatforminputcontextplugin_p.h`
- **Purpose:** Declares private plugin interface for input context modules.
- **Important symbols/config:** IID `org.qt-project.Qt.QPlatformInputContextFactoryInterface.5.1`; pure virtual `create(key,paramList)`.
- **Dependencies:** Qt plugin/factory interfaces.
- **Integration role:** Contract implemented by IME plugins discovered by factory loader.
- **Risks:** IID/version coupling; plugin mismatch means load failure.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformintegration.cpp`
- **Purpose:** Default implementations for large parts of `QPlatformIntegration` (core QPA entry object).
- **Important symbols/config:** Lazy singletons for font DB/clipboard/drag/keymapper/accessibility; capability defaults; style-hint mapping to `QPlatformTheme`; default factories (many returning null + warnings); `quit()` routes to `QWindowSystemInterface::handleApplicationTermination`.
- **Dependencies:** Many QPA interfaces (`qplatformtheme`, `qplatformclipboard`, `qplatformdrag`, etc.), GUI private internals.
- **Integration role:** Baseline behavior for platform plugins; central bridge from QtGui to OS backend capabilities/services.
- **Risks:** Process-global static singletons can leak intentionally; platform plugins must override many defaults to avoid feature gaps (OpenGL, services, offscreen, etc.).

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformintegration.h`
- **Purpose:** Declares primary QPA integration interface.
- **Important symbols/config:** `Capability` enum, creation factories (windows/backing store/contexts), style hints, theme/session/sync/beep/quit, `call<func>` native-interface proxy helper.
- **Dependencies:** surface/OpenGL/vulkan/window-system forward types.
- **Integration role:** Main extension point implemented per platform plugin (xcb, cocoa, wayland, etc.).
- **Risks:** Very broad contract; partial implementations rely on defaults which may be functionally insufficient.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformintegrationfactory.cpp`
- **Purpose:** Loads platform integration plugins by key.
- **Important symbols/config:** Global `QFactoryLoader` on `/platforms`; `setExtraSearchPath(platformPluginPath)` before create/keys.
- **Dependencies:** `qplatformintegrationplugin.h`, `qfactoryloader_p.h`.
- **Integration role:** Startup-time resolver for `-platform` / environment-selected backend.
- **Risks:** Search-path manipulation influences plugin resolution precedence.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformintegrationfactory_p.h`
- **Purpose:** Private declarations for integration factory.
- **Important symbols/config:** `keys()` and `create()` static API including argc/argv forwarding.
- **Dependencies:** private gui globals, `QStringList`.
- **Integration role:** Internal helper for `QGuiApplication` platform bootstrap.
- **Risks:** Private API instability.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformintegrationplugin.cpp`
- **Purpose:** Base class implementation for platform integration plugins.
- **Important symbols/config:** Default `create(key,paramList)` returns `nullptr`; argc/argv overload forwards to legacy overload.
- **Dependencies:** `qplatformintegrationplugin.h`.
- **Integration role:** Backward-compatible plugin interface evolution (old plugins can still work).
- **Risks:** Plugin authors forgetting to override correct overload may drop argc/argv parsing behavior.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformintegrationplugin.h`
- **Purpose:** Declares QPA platform plugin base interface.
- **Important symbols/config:** IID `org.qt-project.Qt.QPA.QPlatformIntegrationFactoryInterface.5.3`; two `create` overloads.
- **Dependencies:** Qt plugin/factory headers.
- **Integration role:** Implemented by each platform plugin shared library.
- **Risks:** Interface ID/version lock; wrong IID prevents discovery.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformkeymapper.cpp`
- **Purpose:** Implements generic key-mapper hooks delegating to platform integration.
- **Important symbols/config:** Logging category `qt.qpa.keymapper`; `possibleKeyCombinations()` converts legacy combined-int keys to `QKeyCombination`.
- **Dependencies:** `qguiapplication_p.h`, `qplatformintegration.h`.
- **Integration role:** Adapter layer between platform-specific key mapping and Qt’s typed key-combination API.
- **Risks:** Depends on platform integration returning meaningful `possibleKeys`; empty default means reduced shortcut matching fidelity.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformkeymapper.h`
- **Purpose:** Declares key mapper interface and exported logging category.
- **Important symbols/config:** Virtual `possibleKeyCombinations` and `queryKeyboardModifiers`.
- **Dependencies:** logging category + QtGui globals.
- **Integration role:** Overridable platform key mapping policy object returned by integration.
- **Risks:** Internal QPA API; custom mappers must preserve expected keyboard-modifier semantics.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformmenu.cpp`
- **Purpose:** Provides base implementations for platform menu/menu item tagging and default creation via platform theme.
- **Important symbols/config:** `m_tag` defaults to object address (`reinterpret_cast<quintptr>(this)`), `createMenuItem/createSubMenu/createMenu` route through `QGuiApplicationPrivate::platformTheme()`.
- **Dependencies:** `qplatformtheme.h`, `qguiapplication_p.h`.
- **Integration role:** Glue between abstract menu APIs and theme-provided concrete menu objects.
- **Risks:** Tag default equals pointer identity (process-local, non-stable across runs); relies on platform theme presence/quality.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformmenu.h`
- **Purpose:** Declares abstract QPA menu interfaces (`QPlatformMenuItem`, `QPlatformMenu`, `QPlatformMenuBar`).
- **Important symbols/config:** `MenuRole` sync requirement with `QAction`; pure virtual setters/sync/insert/remove; popup/show/dismiss hooks.
- **Dependencies:** `QObject`, `QFont`, `QIcon`, optional `QKeySequence`.
- **Integration role:** Platform-native menu integration contract (menubar, popup menus, menu items).
- **Risks:** Role sync drift with QAction/QMenu semantics can cause incorrect native menu behavior; many required pure virtuals increase plugin surface area.

## FILE: `sources/desktop/qtbase/src/gui/kernel/qplatformmenu_p.h`
- **Purpose:** Private native-interface declarations for platform menu interop.
- **Important symbols/config:** Cocoa native interfaces `QCocoaMenu`/`QCocoaMenuBar` exposing `NSMenu*` and dock-menu hook.
- **Dependencies:** `qnativeinterface.h`, Objective-C forward declarations when on macOS/QDoc.
- **Integration role:** Enables native-handle access (`QNativeInterface`) for menu objects on Cocoa.
- **Risks:** Platform-conditional API; callers must guard by platform/interface availability.

