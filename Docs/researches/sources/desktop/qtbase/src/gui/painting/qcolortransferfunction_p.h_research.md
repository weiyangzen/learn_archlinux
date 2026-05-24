# Research: sources/desktop/qtbase/src/gui/painting/qcolortransferfunction_p.h

Source group: `group-014366-1c3225f9f81f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/painting/qcolor.cpp`
- **Purpose:** Core `QColor` implementation: parsing (`#hex`, SVG names), value validation/clamping, model conversions (RGB/ExtendedRGB/HSV/HSL/CMYK), serialization/debug output, and utility tables.
- **Important symbols/configuration:** `hex2int`, `get_hex_rgb(...)`, `qt_get_hex_rgb`, SVG `rgbTbl`, `QColorRgbFValidity`, `QColorHueLimit`, range-check helpers, `castF16` for `ExtendedRgb` storage, `qt_inv_premul_factor[256]`. Compile guards: `QT_NO_COLORNAMES`, `QT_NO_DEBUG_STREAM`, `QT_NO_DATASTREAM`.
- **Dependencies:** `qcolor.h`, `qcolor_p.h`, `qfloat16`, `qdrawhelper_p.h`, Qt core/string utilities, `QDataStream`, `QVariant`, `QDebug`.
- **Integration role:** Runtime engine behind all `QColor` public API in `qcolor.h`; also supports private hex parsing used elsewhere via `qt_get_hex_rgb`.
- **Risks:** Invalid colors are intentionally tolerated in many paths (documented undefined usage); conversion precision/rounding (16-bit storage, float↔int); hue wrap/boundary behavior differs by caller (`Degrees` vs `None`); `reinterpret_cast`-based `qfloat16` view requires layout assumptions.
- **Study notes:** Internal canonical storage is mostly 16-bit channels; non-RGB specs convert through `toRgb()` for many getters; `ExtendedRgb` keeps out-of-range channels in `qfloat16` until clamped by `toRgb()`.

### `sources/desktop/qtbase/src/gui/painting/qcolor.h`
- **Purpose:** Public `QColor` API declaration plus constexpr predefined constants (`QColorConstants`, `QColorConstants::Svg`).
- **Important symbols/configuration:** `Spec`, `NameFormat`, full setter/getter surface, conversion factories, `fromString`, `isValidColorName`, deprecated APIs gated by `QT_DEPRECATED_SINCE(6, 6)`, `Q_DECLARE_TYPEINFO(Q_RELOCATABLE_TYPE)`.
- **Dependencies:** `qrgb.h`, `qrgba64.h`, Qt string/types, optional stream/debug operators.
- **Integration role:** Stable interface consumed across Qt GUI/painting and user code; maps to implementation in `qcolor.cpp`.
- **Risks:** Large constexpr color list must stay synchronized with parser table in `qcolor.cpp`; binary layout concerns noted for Qt7 packing optimization.
- **Study notes:** Inline string constructors all delegate to `fromString`; default ctor creates invalid color with opaque alpha sentinel (`USHRT_MAX` in union form).

### `sources/desktop/qtbase/src/gui/painting/qcolor_p.h`
- **Purpose:** Private helper declaration for hex RGB parsing.
- **Important symbols/configuration:** `std::optional<QRgb> qt_get_hex_rgb(const char *)`.
- **Dependencies:** private QtGui global header, `qrgb.h`, `<optional>`.
- **Integration role:** Internal/shared parsing entry point without exposing full `QColor` parser internals.
- **Risks:** Private header contract can change between Qt versions.
- **Study notes:** Very thin bridge; actual parsing logic lives in `qcolor.cpp`.

### `sources/desktop/qtbase/src/gui/painting/qcolorclut_p.h`
- **Purpose:** Private 3D/4D color lookup table (CLUT) with interpolation, compatible with ICC LUT-style transforms.
- **Important symbols/configuration:** `QColorCLUT` with `gridPointsX/Y/Z/W`, `table`, `apply(...)`; SSE2 fast path and scalar fallback; trilinear/tetra-like staged interpolation.
- **Dependencies:** `QList`, SIMD headers, `QColorVector` from `qcolormatrix_p.h`.
- **Integration role:** Used by color-space element-list processing (ICC profile pipelines).
- **Risks:** Index arithmetic correctness is critical; assumes table size exactly matches grid product; SIMD/scalar parity must hold.
- **Study notes:** Inputs are clamped to `[0,1]`; supports optional 4th dimension (`W`) for richer ICC element models.

### `sources/desktop/qtbase/src/gui/painting/qcolormatrix_p.h`
- **Purpose:** Private math primitives for color transforms: `QColorVector` and `QColorMatrix`.
- **Important symbols/configuration:** chromaticity conversion helpers, Lab↔XYZ conversion, matrix inversion/multiplication/map, Bradford chromatic adaptation, predefined RGB→XYZ matrices (sRGB/AdobeRGB/P3/ProPhoto/BT.2020).
- **Dependencies:** Qt point/global/simd private headers, `<cmath>`.
- **Integration role:** Numerical backbone for `QColorSpace` matrix-based transforms and profile interpretation.
- **Risks:** Numerical stability around determinant/inversion; approximation thresholds (`1/2048` equality tolerance, `fastCbrt` iterative approximation); SSE and scalar path consistency.
- **Study notes:** Matrix is stored transposed for performance/convenience in mapping code.

### `sources/desktop/qtbase/src/gui/painting/qcolorspace.cpp`
- **Purpose:** Main `QColorSpace` and `QColorSpacePrivate` implementation: construction, validation, identification of named spaces, ICC handling, transform creation, equality/serialization/debug.
- **Important symbols/configuration:** predefined singleton cache `s_predefinedColorspacePrivates`, `PrimaryPoints::fromPrimaries`, `identifyColorSpace`, `setToXyzMatrix`, transfer-function setup (`SRgb`, `Gamma`, `ProPhoto`, `Bt2020`, `St2084`, `Hlg`), `TransformModel` split (`ThreeComponentMatrix` vs `ElementListProcessing`).
- **Dependencies:** `qcolorspace_p.h`, `qcolorclut_p.h`, `qcolormatrix_p.h`, transfer function classes, ICC parser/serializer (`qicc_p.h`), `QColorTransform`.
- **Integration role:** Central color-management layer used by image/painter pipelines and color conversion APIs.
- **Risks:** Complex validity matrix (source-valid vs target-valid for element-list model); mutable shared-data lifecycle and atomic singleton caching; custom TRC table validation bugs would affect transforms globally.
- **Study notes:** Named spaces are lazily initialized and shared; modifying primaries/transfer on ICC element-list spaces resets them to matrix model via `clearElementListProcessingForEdit()`.

### `sources/desktop/qtbase/src/gui/painting/qcolorspace.h`
- **Purpose:** Public `QColorSpace` API.
- **Important symbols/configuration:** enums `NamedColorSpace`, `Primaries`, `TransferFunction`, `TransformModel`, `ColorModel`; `PrimaryPoints`; constructors for named/custom/ICC-driven spaces; mutation APIs (`setPrimaries`, `setTransferFunction`), transform API (`transformationToColorSpace`).
- **Dependencies:** `qcolortransform.h`, Qt shared-data/value-type infrastructure, QVariant.
- **Integration role:** User-facing color profile abstraction and conversion entry point.
- **Risks:** API allows invalid states (default/null), so callers must check `isValid()`/`isValidTarget()`.
- **Study notes:** Uses `QExplicitlySharedDataPointer` for copy-on-write semantics.

### `sources/desktop/qtbase/src/gui/painting/qcolorspace_p.h`
- **Purpose:** Private storage/logic contract for `QColorSpace`.
- **Important symbols/configuration:** `QColorSpacePrivate` fields (`primaries`, `transferFunction`, `transformModel`, `colorModel`, `trc[3]`, `toXyz`, `chad`, `mAB/mBA` element lists), `Element` variant (`TransferElement`, `QColorMatrix`, `QColorVector`, `QColorCLUT`), LUT cache with atomic `generated`.
- **Dependencies:** `qcolorspace.h`, private color math/TRC/CLUT headers, mutex/shareddata.
- **Integration role:** Internal representation for both matrix and ICC element-list models.
- **Risks:** Dual-model complexity; thread-safety relies on correct lock/atomic discipline around LUT generation.
- **Study notes:** Includes static `get()` helpers to access private state from public object.

### `sources/desktop/qtbase/src/gui/painting/qcolortransferfunction_p.h`
- **Purpose:** Private ICC parametric transfer curve (type-4-like) implementation.
- **Important symbols/configuration:** parameters `m_a..m_g`, `apply`, `inverted`, recognizers (`isGamma`, `isIdentity`, `isSRgb`), builders (`fromGamma`, `fromSRgb`, `fromProPhotoRgb`, `fromBt2020`), fuzzy parameter matching tolerance (`1/512`).
- **Dependencies:** Qt private global, `<cmath>`.
- **Integration role:** Core TRC primitive used by `QColorSpacePrivate` for matrix-model tone curves.
- **Risks:** Numerical edge cases in inverse/`pow`; hint-caching correctness affects classification and optimization.
- **Study notes:** Uses lazy hint calculation (`Calculated` flag) to avoid repeated structural checks.

### `sources/desktop/qtbase/src/gui/painting/qcolortransfergeneric_p.h`
- **Purpose:** Private generic transfer function wrapper for HDR curves not well-expressed as simple parametric TRCs.
- **Important symbols/configuration:** function pointers `m_toLinear`/`m_fromLinear`; factories `hlg()` and `pq()`; BT.2100 constants and formulas.
- **Dependencies:** Qt private global, `<cmath>`.
- **Integration role:** Enables HDR EOTF/OETF handling (`St2084`, `Hlg`) inside `QColorSpace` transfer setup.
- **Risks:** Hardcoded PQ scale factor (`m_pq_f = 64`) may need metadata-aware adaptation; strict clamping may hide out-of-range intent.
- **Study notes:** `apply` means encoded→linear, `applyInverse` means linear→encoded.

### `sources/desktop/qtbase/src/gui/painting/qcolortransfertable_p.h`
- **Purpose:** Private LUT-based transfer table abstraction (ICC `curve` / LUT8/LUT16 A/B tables).
- **Important symbols/configuration:** `Type { TwoWay, OneWay }`, `checkValidity`, `checkInvertibility`, `apply`, `applyInverse`, heuristic `asColorTransferFunction` recognition (linear/sRGB table signatures at specific sizes).
- **Dependencies:** `qcolortransferfunction_p.h`, `QList`, STL algorithms/math.
- **Integration role:** Bridges raw ICC table data and higher-level TRC representations.
- **Risks:** Two-way inverse assumes monotonic injective table; heuristic recognition can misclassify unusual vendor tables; inverse lookup depends on monotonicity guarantees.
- **Study notes:** Supports both 8-bit and 16-bit table storage; empty table behaves as identity.

