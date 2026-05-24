# Research: sources/desktop/qtbase/src/gui/image/qpaintengine_pic_p.h

Source group: `group-014347-bd408145aaad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/image/qimagewriter.cpp`
- **Purpose:** Implements `QImageWriter` write path: handler selection, device validation, option propagation, and actual image encoding.
- **Important symbols/config:** `createWriteHandlerHelper()`, `QImageWriterPrivate::canWriteHelper()`, `QImageWriter::write()`, `supportsOption()`, `supportedImageFormats()`. Compile-time gates like `QT_NO_IMAGEFORMATPLUGIN`, `QT_NO_IMAGEFORMAT_PNG/BMP/XPM/XBM/PPM`.
- **Dependencies:** `QImageIOHandler`, `QImageIOPlugin`, `QFactoryLoader` via `QImageReaderWriterHelpers`, built-in handlers (`QPngHandler`, `QBmpHandler`, etc.), `QIODevice/QFileDevice`.
- **Integration role:** Central format-agnostic writer used by higher-level APIs (`QImage::save()`, `QPixmap::save()` indirectly). Bridges public options to handler-specific options.
- **Risks:** Plugin/built-in precedence is subtle; `canWrite()` may create temporary files; mutable state in `const` methods (`supportsOption`) can surprise callers; undefined behavior if shared device is modified externally while writer exists.
- **Study notes:** Track lifecycle of `d->handler` across `setDevice()` and multiple writes; test suffix-based format inference and plugin override behavior.

### `sources/desktop/qtbase/src/gui/image/qimagewriter.h`
- **Purpose:** Public API for format-independent image writing.
- **Important symbols/config:** `ImageWriterError`, setters for quality/compression/subtype/transformation, `canWrite()`, `write()`, static discovery APIs (`supportedImageFormats`, `supportedMimeTypes`).
- **Dependencies:** `QImageIOHandler` options and transformations; `QIODevice`, `QImage`.
- **Integration role:** Stable façade over handler/plugin ecosystem.
- **Risks:** API allows state combinations handlers may ignore; caller must inspect `error()/errorString()` for failure diagnosis.
- **Study notes:** Pair with `.cpp` to see which options are conditional on `supportsOption()`.

### `sources/desktop/qtbase/src/gui/image/qmovie.cpp`
- **Purpose:** Implements animated image playback (`QMovie`) on top of `QImageReader`, including timing, loop handling, caching, and signals.
- **Important symbols/config:** `QMoviePrivate`, `QFrameInfo`, `CacheNone/CacheAll`, `_q_loadNextFrame()`, `infoForFrame()`, `speedAdjustedDelay()`, `jumpToFrame()`.
- **Dependencies:** `QImageReader`, `QTimer`, `QPixmap`, bindable properties (`Q_OBJECT_BINDABLE_PROPERTY`), `QImageIOHandler::Animation`.
- **Integration role:** Convenience runtime for UI animation consumers (`QLabel::setMovie`, signal-driven frame updates).
- **Risks:** Parser-facing input (`critical` score) from untrusted animated formats; recursion in loop restart path (`next()` calling itself); sequential device rewinding limitations; cache-all memory growth for large/long animations.
- **Study notes:** Verify frame indexing logic in both cache modes; loop behavior differs based on `loopCount()` and device seekability.

### `sources/desktop/qtbase/src/gui/image/qmovie.h`
- **Purpose:** Public QObject API for animation playback.
- **Important symbols/config:** `MovieState`, `CacheMode`, properties `speed` and `cacheMode`, signals (`updated`, `frameChanged`, `finished`, `error`).
- **Dependencies:** `QImageReader` error enum, `QBindable`.
- **Integration role:** Thin public contract over `QMoviePrivate`.
- **Risks:** Caller expectations around pause/start/stop and frame seeking must match backend limits.
- **Study notes:** Map each slot to private state transitions in `.cpp`.

### `sources/desktop/qtbase/src/gui/image/qpaintengine_pic.cpp`
- **Purpose:** Recording paint engine for `QPicture`; serializes painter state changes and draw commands into picture stream format.
- **Important symbols/config:** `QPicturePaintEngine`, `SERIALIZE_CMD`, `writeCmdLength()`, `sizeLimitExceeded`, command IDs (`QPicturePrivate::Pdc*`), format-version handling for text serialization.
- **Dependencies:** `QDataStream`, `QPicturePrivate` buffer/state, `QPainter` state, geometry/path/text types.
- **Integration role:** Producer side of QPicture metafile pipeline (`QPainter` -> serialized command stream).
- **Risks:** Manual byte-buffer shifting (`memmove`) and length patching are fragile; truncation on size limit changes success semantics (`end()` returns false); format-version compatibility branches are easy regression points.
- **Study notes:** Cross-read with `QPicture::exec()` to ensure write/read command symmetry.

### `sources/desktop/qtbase/src/gui/image/qpaintengine_pic_p.h`
- **Purpose:** Private declaration of `QPicturePaintEngine`.
- **Important symbols/config:** Overrides of draw/update hooks, `type() == Picture`, private `writeCmdLength`.
- **Dependencies:** `QPaintEngine` internals, picture feature compiled under `!QT_NO_PICTURE`.
- **Integration role:** Internal API boundary between picture recording logic and Qt paint engine framework.
- **Risks:** Private header instability by design.
- **Study notes:** Useful index of which operations QPicture explicitly serializes.

### `sources/desktop/qtbase/src/gui/image/qpicture.cpp`
- **Purpose:** Implements `QPicture` data model, loading/saving, format checks, and replay executor (`exec`) for serialized paint commands.
- **Important symbols/config:** Header tag `qt_mfhdr_tag` (`"QPIC"`), checksum validation, `QPicturePrivate::checkFormat()`, `play()`, recursive `exec()`, `QFakeDevice` for DPI-aware text replay.
- **Dependencies:** `QDataStream`, `QPicturePaintEngine`, `QPainter`, many draw/state types, implicit sharing via `QExplicitlySharedDataPointer`.
- **Integration role:** Consumer side of picture metafile pipeline and persistence format.
- **Risks:** Binary parser of potentially untrusted data (explicit doc warning); compatibility complexity across `formatMajor`; command dispatch must stay synchronized with recorder.
- **Study notes:** Pay close attention to versioned text rendering (`PdcDrawTextItem`) and transform scaling with default DPI.

### `sources/desktop/qtbase/src/gui/image/qpicture.h`
- **Purpose:** Public `QPaintDevice` API for recording/replaying painter commands.
- **Important symbols/config:** `setData()/data()/size()`, `play()`, `load()/save()`, `boundingRect` override, implicit-sharing helpers (`detach`, `isDetached`), stream operators.
- **Dependencies:** `QPainter`, `QDataStream`, picture private engine.
- **Integration role:** User-facing metafile abstraction interoperating with `QPainter`.
- **Risks:** Raw `setData` allows malformed payload injection; state is not preserved across `play()`.
- **Study notes:** API is lightweight; behavior details are in `.cpp` and private struct.

### `sources/desktop/qtbase/src/gui/image/qpicture_p.h`
- **Purpose:** Internal storage and command enum for picture format.
- **Important symbols/config:** `PaintCommand` enum (`PdcDraw*`, `PdcSet*`), `pictbData/pictb`, format fields (`formatMajor/minor`, `formatOk`), resource lists for in-memory mode.
- **Dependencies:** Qt core/gui primitives and `QPaintEngine`.
- **Integration role:** Shared schema between `QPicturePaintEngine` writer and `QPicture::exec` reader.
- **Risks:** Enum/order stability is format-critical; private changes can break replay compatibility if mishandled.
- **Study notes:** Treat as protocol definition for picture command stream.

### `sources/desktop/qtbase/src/gui/image/qpixmap.cpp`
- **Purpose:** Core `QPixmap` implementation (lifecycle, loading/saving, conversion, detach/copy semantics, scaling/transforming, thread checks).
- **Important symbols/config:** `qt_pixmap_thread_test()`, `doInit()`, `load()/save()/doImageIO()`, `detach()`, `fromImage()/fromImageReader()`, cache key handling.
- **Dependencies:** `QPlatformPixmap` abstraction, `QGuiApplicationPrivate`, `QPixmapCache`, `QImageReader/Writer`, `QPainter`.
- **Integration role:** Main GUI-side image container bridging API to platform pixmap backends.
- **Risks:** GUI-thread/platform capability constraints; active-painter mutation guards; implicit-sharing/detach pitfalls; file cache key uses mtime/size assumptions.
- **Study notes:** Follow transitions between null, shared, detached, and painted states; many behaviors delegated to `QPlatformPixmap`.

### `sources/desktop/qtbase/src/gui/image/qpixmap.h`
- **Purpose:** Public `QPixmap` API and value-semantics contract.
- **Important symbols/config:** constructors, load/save/fromImage, transformation APIs, DPR (`devicePixelRatio`, `deviceIndependentSize`), detach/isDetached, stream/debug operators.
- **Dependencies:** `QPlatformPixmap` shared pointer internals, `QImage/QTransform/QPaintDevice`.
- **Integration role:** High-level UI image object used pervasively in Qt GUI stack.
- **Risks:** Some operations expensive (`transformed`, mask operations); misuse without `QGuiApplication` leads to runtime warnings/failures.
- **Study notes:** Cross-reference with `.cpp` for thread checks and fallback behavior.

### `sources/desktop/qtbase/src/gui/image/qpixmap_blitter.cpp`
- **Purpose:** Blitter-backed `QPlatformPixmap` implementation (`QBlittablePlatformPixmap`).
- **Important symbols/config:** lazy `blittable()`, `fill()` capability checks (`AlphaFillRectCapability`, `SolidRectCapability`), `paintEngine()` creating `QBlitterPaintEngine`, optional `QT_BLITTER_RASTEROVERLAY` diagnostics.
- **Dependencies:** `QBlittable`, `QBlitterPaintEngine`, `QGuiApplication::primaryScreen`, `QImage`.
- **Integration role:** Alternative backend optimized for blit-capable platforms.
- **Risks:** Reallocation when alpha requirements change; overlay debug path adds state complexity; relies on platform depth at resize time.
- **Study notes:** Compare with raster backend for behavioral differences (alpha handling, conversion path).

### `sources/desktop/qtbase/src/gui/image/qpixmap_blitter_p.h`
- **Purpose:** Private interface for blitter pixmap backend.
- **Important symbols/config:** abstract `createBlittable()`, overlay marking helpers, backend members (`m_engine`, `m_blittable`, `m_alpha`, DPR).
- **Dependencies:** QPA pixmap base and blitter paint engine internals.
- **Integration role:** Extension point for platform-specific blitter implementations.
- **Risks:** Several overlay-marking overloads are explicitly “not ported yet” when debug macro enabled.
- **Study notes:** Header documents intended instrumentation surfaces and backend contract.

### `sources/desktop/qtbase/src/gui/image/qpixmap_raster.cpp`
- **Purpose:** Raster `QPlatformPixmap` backend (`QRasterPlatformPixmap`) using `QImage` storage.
- **Important symbols/config:** `systemNativeFormat()`, `createPixmapForImage()`, `fromData/fromImage/fromImageReader`, `fill()`, `toImage(rect)` fast-path aliasing, metrics overriding DPI.
- **Dependencies:** `QImage`, `QImageReader`, `QGuiApplication/QScreen`, drawhelper/image-private utilities.
- **Integration role:** Default software pixmap backend and conversion foundation for non-raster backends.
- **Risks:** Format selection heuristics (alpha/opaque detection) can affect memory/perf; `toImage(rect)` may return aliased view depending on alignment; conversion cost on load paths.
- **Study notes:** Understand `Qt::NoOpaqueDetection` and `Qt::NoFormatConversion` impact on chosen pixel format.

### `sources/desktop/qtbase/src/gui/image/qpixmap_raster_p.h`
- **Purpose:** Private declaration of raster pixmap backend.
- **Important symbols/config:** overrides for image ingestion/output, scroll, DPR, metrics, and `createPixmapForImage()`.
- **Dependencies:** `QPlatformPixmap`, `QImageReader`.
- **Integration role:** Declares software backend contract used by `QPixmap` and cache internals.
- **Risks:** Private API, backend-specific assumptions exposed to friends.
- **Study notes:** Minimal but useful map of raster responsibilities.

### `sources/desktop/qtbase/src/gui/image/qpixmap_win.cpp`
- **Purpose:** Windows-native conversion utilities between Qt image/pixmap types and Win32 `HBITMAP`/`HICON`.
- **Important symbols/config:** `qt_imageToWinHBITMAP`, `qt_imageFromWinHBITMAP`, `QImage::toHBITMAP/fromHBITMAP/toHICON/fromHICON`, helper structs and format mapping (`HBitmapFormat`).
- **Dependencies:** Win32 GDI APIs (`GetDIBits`, `CreateDIBSection`, `GetIconInfo`, `DrawIconEx`), raster pixmap backend, `QImage` format conversions.
- **Integration role:** Platform bridge for interop with native Windows APIs/icons.
- **Risks:** Parser/conversion boundary (`critical` score) for external handles and bitmap metadata; manual buffer sizing/bit-depth assumptions; alpha reconstruction heuristics for icons.
- **Study notes:** Validate top-down/bottom-up DIB handling and bit-count-dependent format mapping when debugging interop issues.

### `sources/desktop/qtbase/src/gui/image/qpixmap_win_p.h`
- **Purpose:** Private declarations for Windows pixmap/image conversion helpers.
- **Important symbols/config:** function exports for HBITMAP/HICON conversion utilities.
- **Dependencies:** `qt_windows.h`, Qt image/pixmap/bitmap types.
- **Integration role:** Internal header consumed by Windows-specific implementation/users in Qt.
- **Risks:** Private, platform-locked ABI surface.
- **Study notes:** Pair directly with `qpixmap_win.cpp`.

### `sources/desktop/qtbase/src/gui/image/qpixmapcache.cpp`
- **Purpose:** Implements global application pixmap cache (`QPixmapCache`) with LRU-ish `QCache` behavior and key management.
- **Important symbols/config:** `QPMCache`, `cost()`, main-thread guard `qt_pixmapcache_thread_test()`, timed `flushDetachedPixmaps()`, `Key/KeyData` validity lifecycle.
- **Dependencies:** `QCache`, `QHash`, `QBasicTimer`, `QThread`, `QCoreApplication`, `QPixmapCacheEntry`.
- **Integration role:** Shared cache used directly by apps and internally (e.g., pixmap file-load caching).
- **Risks:** Main-thread-only semantics silently fail on other threads; key validity can expire on eviction; timer-based shrink policy may cause surprising churn under memory pressure.
- **Study notes:** Understand difference between string keys and generated keys; eviction invalidates keys via destructor side effects.

### `sources/desktop/qtbase/src/gui/image/qpixmapcache.h`
- **Purpose:** Public static API for process-wide pixmap caching.
- **Important symbols/config:** `QPixmapCache::Key`, `find/insert/remove/clear`, `cacheLimit`.
- **Dependencies:** `QPixmap`.
- **Integration role:** Consumer-facing access to `QPMCache` singleton.
- **Risks:** Thread restriction is documented but easy to violate; deprecated `replace()` path preserved for compatibility.
- **Study notes:** `Key::isValid()` is essential before reuse after potential eviction.

### `sources/desktop/qtbase/src/gui/image/qpixmapcache_p.h`
- **Purpose:** Private internals for cache keys and entries.
- **Important symbols/config:** `QPixmapCache::KeyData` (`isValid`, numeric id, ref), `QPixmapCacheEntry` destructor releasing keys, raster paint-engine cleanup optimization in entry ctor.
- **Dependencies:** `QPlatformPixmap`, `QRasterPlatformPixmap`, `QImage` private data.
- **Integration role:** Bridges public key objects with underlying `QCache` entry lifecycle.
- **Risks:** Key validity/ref-count logic is manual; private coupling to raster backend internals.
- **Study notes:** Important for understanding why evicted keys become invalid automatically.

### `sources/desktop/qtbase/src/gui/image/qplatformpixmap.cpp`
- **Purpose:** Base implementation utilities for platform pixmap abstraction (`QPlatformPixmap`).
- **Important symbols/config:** static `create()`, `fromFile/fromData/fromImageReader`, bitmap compliance helper (`makeBitmapCompliantIfNeeded`), `mask()/setMask()`, cleanup hooks (`callDestructionHooks()`), `cacheKey` components.
- **Dependencies:** `QGuiApplicationPrivate::platformIntegration()`, `QImageReader`, `QImagePixmapCleanupHooks`, `QBitmap`.
- **Integration role:** Shared behavior used by concrete backends (raster/blitter/etc.) and by `QPixmap`.
- **Risks:** Requires valid `QGuiApplication`/platform integration (`qFatal` on missing); mask operations can be costly and format-sensitive.
- **Study notes:** Base class handles many conversions; subclasses mainly supply storage/metrics/paint engine specifics.

### `sources/desktop/qtbase/src/gui/image/qplatformpixmap.h`
- **Purpose:** Internal QPA abstraction for native pixmap backends.
- **Important symbols/config:** `PixelType`, `ClassId`, virtual interface for resize/load/convert/paint/devicePixelRatio/metrics, `cacheKey()` composition.
- **Dependencies:** Qt GUI core types plus backend implementations.
- **Integration role:** Contract between `QPixmap` API and platform-specific pixmap engines.
- **Risks:** Not public/stable API; cache-key semantics depend on serial/detach bookkeeping correctness.
- **Study notes:** Read with raster/blitter implementations to see required override set and lifecycle expectations.

