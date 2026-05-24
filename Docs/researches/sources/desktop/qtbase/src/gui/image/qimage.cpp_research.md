# Research: sources/desktop/qtbase/src/gui/image/qimage.cpp

Source group: `group-014345-f54a06a1c71c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/image/qimage.cpp`

**Purpose**
- Core implementation of `QImage` and `QImageData`: memory ownership, implicit sharing (copy-on-write), pixel access/mutation, format conversion, transforms, I/O, serialization, and color-space transforms.

**Important symbols/configuration**
- Allocation/lifecycle: `QImageData::create(...)`, `QImageData::~QImageData`, `QIMAGE_SANITYCHECK_MEMORY`.
- Sharing/caching: `detach()`, `detachMetadata()`, `cacheKey()` (`ser_no` + `detach_no`), cleanup hooks.
- Pixel ops: `pixel()`, `setPixel()`, `pixelColor()`, `setPixelColor()`, `fill()`, `invertPixels()`, `checkForAlphaPixels()`.
- Format conversion: `convertToFormat_helper()`, `convertWithPalette()`, `reinterpretAsFormat()`, `QImageData::convertInPlace()`.
- Geometry/transforms: `copy()`, `scaled*()`, `transformed()`, `mirrored_helper()/mirrored_inplace()`, `rgbSwapped_*()`, `rotated90/180/270`, `qt_xForm_helper`.
- Color management: `setColorSpace()`, `convertToColorSpace()`, `colorTransformed()`, `applyColorTransform()`.
- I/O surface: `load*()`, `fromData*()`, `save*()`, stream operators `<<` / `>>`.
- Build/config gates: `QT_CONFIG(qtgui_threadpool)`, `QT_CONFIG(raster_fp)`, `QT_CONFIG(raster_64bit)`, `QT_NO_IMAGEFORMAT_XPM`, `QT_NO_DATASTREAM`.

**Dependencies**
- Public Qt GUI/Core APIs (`QImageReader/Writer`, `QPainter`, `QTransform`, `QDataStream`, `QBuffer`).
- Internal/private subsystems: `qpixellayout_p`, `qimagescale_p`, `qmemrotate_p`, color-space/transform privates, raster paint engine, platform integration.
- Converter dispatch tables: `qimage_converter_map`, `qimage_inplace_converter_map`, `qPixelLayouts`, `qMemRotateFunctions`.

**Integration role**
- Central image engine for QtGui: bridges raw memory buffers, CPU pixel pipelines, painter/raster backend, plugin-based file codecs, and color management.

**Risks**
- High attack surface from untrusted image bytes via `load/fromData` and stream decode paths.
- Raw-buffer constructors require caller-managed lifetime/stride/alignment; misuse can yield UAF/corruption outside Qt ownership.
- Many format/endian/bit-depth branches; subtle regressions likely in rare formats (mono, 24-bit packed, FP, CMYK, premultiplied).
- Copy-on-write semantics can hide expensive deep copies (`bits()`, `scanLine()` non-const).
- `reinterpretAsFormat()` explicitly allows logically invalid pixel reinterpretation if caller violates format assumptions.

**Study notes**
- Track format invariants through `qPixelLayouts` + `pixelformats` mapping.
- Understand when metadata-only detach is used vs full detach.
- Follow transformation fast paths (`rotated*`, `smoothScaled`) before generic painter/xform paths.
- Color transform code splits by color model and precision; threadpool segmentation is line-range based.

---

### `sources/desktop/qtbase/src/gui/image/qimage.h`

**Purpose**
- Public API contract for `QImage`: constructors, data access, conversion, transforms, color-space APIs, I/O, and metadata.

**Important symbols/configuration**
- Enums: `Format` (all supported storage layouts), `InvertMode`.
- Ownership-sensitive constructors: mutable/const raw-buffer overloads with optional cleanup callback.
- Value semantics with implicit sharing: copy/move, `detach()`, `isDetached()`.
- Conversion and reinterpretation APIs: `convertToFormat*`, `convertTo`, `reinterpretAsFormat`.
- Pixel/scanline interfaces: `bits()`, `scanLine()`, `pixel*`, `setPixel*`, palette APIs.
- Transform APIs: `scaled*`, `transformed`, `flipped/flip`, deprecated `mirrored/mirror`, `rgbSwapped/rgbSwap`.
- Color management APIs: `colorSpace`, `convertToColorSpace`, `colorTransformed`, `applyColorTransform`.
- I/O APIs: `load`, `loadFromData`, `save`, `fromData`.
- Platform-conditional conversions: CoreGraphics/Win32 handles.
- Meta integration: `Q_GADGET`, `Q_ENUM(Format)`, shared type declaration (`Q_DECLARE_SHARED(QImage)`).

**Dependencies**
- QtGui (`QPaintDevice`, `QColor`, `QPixelFormat`, `QTransform`) and QtCore types (`QByteArrayView`, `QRect`, `QString`, containers).
- Forward-declared private backing `QImageData`.

**Integration role**
- Stable high-level façade over `qimage.cpp` internals; consumed broadly by painting, image codecs, widgets/quick, and application code.

**Risks**
- API misuse hazards: raw memory lifetime, invalid palette/index usage, costly per-pixel APIs in hot paths, and unsafe semantic reinterpretation.
- Version/deprecation churn (`mirrored/mirror` deprecated in 6.13) can affect downstream compatibility strategy.

**Study notes**
- Use this header as capability map; then map each method to implementation hotspots in `qimage.cpp` for behavior/perf/security details.


