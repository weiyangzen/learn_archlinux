# Research: sources/desktop/qtbase/src/gui/platform/darwin/qapplefileiconengine_p.h

Source group: `group-014383-102d7ad5bee1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/platform/darwin/qapplefileiconengine.mm`
Purpose: Darwin-specific `QAbstractFileIconEngine` implementation that fetches native file icons and returns Qt pixmaps.  
Important symbols/configuration: `QAppleFileIconEngine`, platform split (`Q_OS_MACOS` uses `NSWorkspace iconForFile`, `QT_PLATFORM_UIKIT` uses `UIDocumentInteractionController.icons`), `availableSizes()` delegates to `QAppleIconEngine::availableIconSizes()`, single cached `m_pixmap`.  
Dependencies: AppKit/UIKit, `QFileInfo`, `QUrl`, `qcoregraphics` conversion helpers.  
Integration role: Supplies per-file icons to Qt icon/theme paths on Apple platforms.  
Risks: Manual retain/release lifetime, only one-size cache (potential churn), icon may become stale if underlying file icon changes after construction, no explicit thread-safety around cached pixmap.  
Study notes: Compare with non-Apple file icon engines for cache invalidation behavior and canonical-path failure handling.

### `sources/desktop/qtbase/src/gui/platform/darwin/qapplefileiconengine_p.h`
Purpose: Private declaration for Apple file icon engine.  
Important symbols/configuration: `QAppleFileIconEngine` overrides `isNull`, `availableSizes`, `filePixmap`; `m_image` type is `NSImage*` or `UIImage*` by platform macro; private API warning indicates no source compatibility guarantees.  
Dependencies: `qabstractfileiconengine_p.h`, `qcore_mac_p.h`, Objective-C forward declarations.  
Integration role: Interface used by Darwin GUI backend to instantiate native file icon provider.  
Risks: Private header stability risk for downstream internal users.  
Study notes: Keep paired with `.mm`; behavior is entirely in implementation file.

### `sources/desktop/qtbase/src/gui/platform/darwin/qappleiconengine.mm`
Purpose: Apple theme icon engine mapping freedesktop-style icon names to SF Symbols and rendering tinted symbol images into Qt pixmaps.  
Important symbols/configuration: Huge `iconMap`, `loadImage()`, `availableIconSizes(aspectRatio)`, `actualSize()`, `scaledPixmap()` cache, `paint()` color-by-`QIcon::Mode`, `virtual_hook(QIconPrivate::PlatformIconHook)` exposing native image pointer.  
Dependencies: AppKit/UIKit symbol APIs, `QPainter`, `QPalette`, `QGuiApplication::devicePixelRatio`, CoreGraphics bridge (`QMacCGContext`).  
Integration role: Backend for `QIcon::fromTheme` on Apple platforms with native symbol look and RTL-aware drawing.  
Risks: Symbol availability/version drift can yield null images; cache can grow per mode/size/scale; palette used for tint is constructed locally (theme propagation assumptions); manual ObjC memory mgmt.  
Study notes: Check how callers handle `isNull()` fallbacks and whether cache invalidation is needed on palette/style changes.

### `sources/desktop/qtbase/src/gui/platform/darwin/qappleiconengine_p.h`
Purpose: Private class definition for `QAppleIconEngine`.  
Important symbols/configuration: `CacheKey` combines mode/state/palette/size/scale; custom `qHash`/`operator==`; `m_cache` stores generated pixmaps; static `availableIconSizes`.  
Dependencies: `QIconEngine`, `QPalette`, `QHash`, ObjC class forwards.  
Integration role: Defines engine contract used by Qt icon subsystem on Darwin.  
Risks: Hash excludes `paletteCacheKey` (correctness preserved by equality but may increase collisions); private API evolution risk.  
Study notes: Review cache-key construction in `.mm` to verify intended palette sensitivity.

### `sources/desktop/qtbase/src/gui/platform/darwin/qapplekeymapper.mm`
Purpose: Translates macOS/iOS native key/modifier events into Qt key semantics, including layout-aware shortcut combination generation.  
Important symbols/configuration: `swapModifiersIfNeeded` controlled by `Qt::AA_MacDontSwapCtrlAndMeta`; macOS maps (`cocoaModifierMap`, Carbon mapping), layout-independent key tables, `updateKeyboard()` via TIS input source, `keyMapForKey()` over 16 modifier layers using `UCKeyTranslate`, `possibleKeyCombinations()` heuristic for Command/Latin behavior; iOS path includes `fromNSString`, `fromUIKitKey`, UIKit modifier mapping.  
Dependencies: AppKit/UIKit, Carbon (`UCKeyTranslate`, `TIS*`, `LMGetKbdType`), Qt key event/sequence classes, logging categories.  
Integration role: Core input-method/keybinding bridge for QPA on Apple platforms; critical for shortcut correctness across layouts.  
Risks: Documented FIXME areas (runtime Ctrl/Meta swap cache invalidation, partial modifier-layer iteration), dependency on current key-down event for Cocoa mapping checks, dead-key complexity, heuristic conflicts across exotic layouts.  
Study notes: High-value file for regression testing with non-Latin layouts, Command-modified shortcuts, and modifier-only events.

### `sources/desktop/qtbase/src/gui/platform/darwin/qapplekeymapper_p.h`
Purpose: Private interface for Apple key mapper implementation.  
Important symbols/configuration: `QAppleKeyMapper` subclass of `QPlatformKeyMapper`; macOS-only `KeyMap` sentinel initialization (`Qt::Key_unknown`), cached `m_keyMap` keyed by virtual key, keyboard source/layout state fields.  
Dependencies: `qplatformkeymapper.h`, `QKeyEvent`, `qcore_mac_p.h`, Carbon on macOS.  
Integration role: Defines the stateful mapper object used by platform event dispatch.  
Risks: Private API, mutable cache/state requires careful event-thread assumptions.  
Study notes: `kNumModifierCombinations=16` aligns with logic in `.mm`; keep consistency if modifiers expand.

### `sources/desktop/qtbase/src/gui/platform/darwin/qmacmimeregistry.mm`
Purpose: Global registry/lifecycle manager for Darwin MIME↔UTI converters and drag-enabled type list.  
Important symbols/configuration: `Q_GLOBAL_STATIC` lists (`globalMimeList`, `globalDraggedTypesList`), `initializeMimeTypes()`, `destroyMimeTypes()`, `registerMimeConverter` prepends for priority, `flavorToMime()`, `all(scope)`.  
Dependencies: `QUtiMimeConverter`, `QGuiApplication::closingDown`, Qt containers.  
Integration role: Central dispatch point for clipboard/drag conversion selection order and type enablement.  
Risks: Global mutable state with no explicit locking; converter ordering is implicit and easy to misuse; shutdown behavior differs (`unregister` no-op when closing down).  
Study notes: Priority model is “last registered wins”; required context for debugging conversion mismatches.

### `sources/desktop/qtbase/src/gui/platform/darwin/qmacmimeregistry_p.h`
Purpose: Private declarations for MIME registry functions.  
Important symbols/configuration: Publicly exported internal namespace API for init/destroy/register/query and dragged type controls.  
Dependencies: `qtguiglobal_p.h`, `qutimimeconverter.h`, CoreFoundation include.  
Integration role: Shared internal header consumed by converter implementations and platform clipboard/DnD code.  
Risks: Private header churn across Qt versions.  
Study notes: Function names map 1:1 to `.mm` implementation; minimal logic here.

### `sources/desktop/qtbase/src/gui/platform/darwin/qmetallayer.mm`
Purpose: Custom `CAMetalLayer` subclass that synchronizes display invalidation/presentation between main and secondary threads.  
Important symbols/configuration: `QMetalLayer`, recursive `QReadWriteLock` (`displayLock`), overridden `setNeedsDisplay(InRect)` with write-lock + 5s timeout, `mainThreadPresentation` block reset in `nextDrawable`.  
Dependencies: QuartzCore `CAMetalLayer`, Qt locking/logging, `QMacAutoReleasePool`, chrono literals.  
Integration role: Concurrency guard in Qt’s Metal rendering path to avoid ordering/race issues during presentation/display callbacks.  
Risks: Timeout path skips marking needs-display (possible dropped redraw), lock ownership relies on complementary unlock elsewhere, recursive locks can hide reentrancy issues.  
Study notes: Trace with callers of `displayLayer`/presentation code to validate lock lifecycle.

### `sources/desktop/qtbase/src/gui/platform/darwin/qmetallayer_p.h`
Purpose: Private ObjC interface declaration for `QMetalLayer`.  
Important symbols/configuration: Declares exported logging category `lcMetalLayer`, `displayLock` property returning Qt lock reference, `mainThreadPresentation` atomic copied block property.  
Dependencies: Qt core/gui private headers, `CAMetalLayer`.  
Integration role: Shared declaration enabling mixed C++/ObjC usage in Metal backend.  
Risks: ABI sensitivity around ObjC/C++ boundary and property semantics.  
Study notes: Property contract implies external code must respect lock protocol defined in `.mm`.

### `sources/desktop/qtbase/src/gui/platform/darwin/qutimimeconverter.h`
Purpose: Public QtGui class defining extensible MIME↔UTI conversion interface for macOS/iOS clipboard and drag-and-drop.  
Important symbols/configuration: `QUtiMimeConverter` abstract methods (`utiForMime`, `mimeForUti`, `convertToMime`, `convertFromMime`), `HandlerScopeFlag` bitmask, default `count()` implementation, constructor-based registry enrollment.  
Dependencies: QtCore/QtGui types (`QMimeData`, `QVariant`, `QList`).  
Integration role: Extension point for built-in and custom converters; registry uses instances for conversion dispatch.  
Risks: Converter lifetime/order affects behavior globally; subclasses must guarantee symmetric mappings to avoid ambiguous conversions.  
Study notes: Scope flags are important for limiting converter participation (DnD vs clipboard vs compatibility).

### `sources/desktop/qtbase/src/gui/platform/darwin/qutimimeconverter.mm`
Purpose: Implements built-in Darwin converters and conversion details between common MIME types and Apple UTIs.  
Important symbols/configuration: Built-ins `QMacMimeAny`, `QMacMimeTypeName`, `QMacMimePlainTextFallback`, `QMacMimeUnicodeText`, `QMacMimeHTMLText`, `QMacMimeRtfText`, `QMacMimeFileUri`, `QMacMimeUrl`, `QMacMimeVCard`, `QMacMimeTiff`; `registerBuiltInTypes()` registration order establishes priority; platform-specific UTF-16 BOM handling and URL normalization (`NFC`/`NFD`, localhost host rules).  
Dependencies: CoreFoundation, ImageIO, UniformTypeIdentifiers, AppKit/UIKit, Qt URL/image/string conversion utilities, MIME registry.  
Integration role: Default interoperability layer enabling Qt clipboard/DnD exchange with native/macOS/iOS apps.  
Risks: Several converters warn and effectively handle only first payload item; some Objective-C conversion errors ignored; normalization/host rewriting may subtly alter round-trip URLs/paths; fallback “anymime” can widen accepted types.  
Study notes: Registration order plus `prepend` semantics in registry is key to understanding which converter wins for overlapping mappings.

