# Research: sources/desktop/qtbase/src/gui/painting/qcompositionfunctions.cpp

Source group: `group-014367-553c3a47493b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/painting/qcolortransform.cpp`
- **Purpose:** Main implementation of `QColorTransform` and the high-throughput pixel conversion pipeline between color spaces.
- **Important symbols/config:** `QColorTransformPrivate::updateLutsIn/Out()` (lazy LUT generation with atomic + mutex), `map()`/`mapExtended()`, `apply()` block loop (`WorkBlockSize = 256`), `applyConvertIn/Out()`, `pcsAdapt()`, SIMD-specialized `load*`/`store*`/`applyMatrix`.
- **Dependencies:** `QColorSpacePrivate`, `QColorTrc`, `QColorTrcLut`, `QColorMatrix`, `QColorCLUT`, `QCmyk32`, plus SSE2/NEON intrinsics via `qsimd_p.h`.
- **Integration role:** Core execution engine behind `QColorSpace::transformationToColorSpace()` products; handles public scalar mapping and bulk pixel transforms across Gray/RGB/CMYK and premultiplied/unpremultiplied/opaque modes.
- **Risks:** Very branch-heavy SIMD/scalar matrix increases maintenance and behavioral drift risk; LUT index safety depends on range checks and clamping discipline; some premultiplied LUT helpers divide by alpha directly and rely on valid premultiplied inputs.
- **Study notes:** First trace the decision tree: `isThreeComponentMatrix()` vs element pipeline (`mAB`/`mBA`), then alpha flag flow (`InputPremultiplied`, `OutputPremultiplied`, `InputOpaque`), then PCS Lab/XYZ adaptation points.

## `sources/desktop/qtbase/src/gui/painting/qcolortransform.h`
- **Purpose:** Public value-type API for color-space transforms in QtGui.
- **Important symbols/config:** `map()` overloads for `QRgb`, `QRgba64`, `QRgbaFloat16/32`, `QColor`; `isIdentity()`; equality via private `compare`; implicitly shared private data pointer `QExplicitlySharedDataPointer<QColorTransformPrivate>`.
- **Dependencies:** QtGui pixel/color types, QtCore shared-data facilities, private specialization macro for d-pointer destruction.
- **Integration role:** User-facing façade; construction/authoring is done externally (not in this header), while execution delegates to private implementation.
- **Risks:** Identity semantics depend on null/private-state interpretation; correctness of `operator==` hinges on private `compare` logic.
- **Study notes:** Treat this class as a cheap-copy handle with explicit transform application methods, not as the algorithm container.

## `sources/desktop/qtbase/src/gui/painting/qcolortransform_p.h`
- **Purpose:** Private data model and internal API for transform preparation/application.
- **Important symbols/config:** `colorMatrix`, `colorSpaceIn`, `colorSpaceOut`; `TransformFlag` enum + `Q_DECLARE_FLAGS`; template `apply<D,S>()`; `prepare()`, `isIdentity()`, `map()/mapExtended()`.
- **Dependencies:** `qcolormatrix_p.h`, `qcolorspace_p.h`, shared-data base, float RGBA type.
- **Integration role:** Contract between public `QColorTransform` and the large implementation in `qcolortransform.cpp`.
- **Risks:** Templated `apply` matrix across many type combinations can hide compile-time/runtime mismatches if new pixel types are introduced without full instantiation coverage.
- **Study notes:** This header is the minimal map of all private responsibilities; use it to orient before diving into cpp specialization paths.

## `sources/desktop/qtbase/src/gui/painting/qcolortrc_p.h`
- **Purpose:** Represents tone reproduction curves (TRCs) in multiple forms.
- **Important symbols/config:** `QColorTrc::Type` (`ParameterizedFunction`, `GenericFunction`, `Table`, `Uninitialized`), `apply/applyExtended/applyInverse/applyInverseExtended`, equality helper `comparesEqual`.
- **Dependencies:** Transfer-function, transfer-generic-function, and transfer-table private types.
- **Integration role:** Unified TRC abstraction consumed by LUT generation and direct extended-path transforms.
- **Risks:** Uninitialized TRC quietly returns input unchanged; extended behavior differs by TRC type (notably sign-preserving behavior for parameterized functions).
- **Study notes:** Understand TRC type selection first; it determines whether execution is analytic, table-based, or generic HDR-style.

## `sources/desktop/qtbase/src/gui/painting/qcolortrclut.cpp`
- **Purpose:** Builds lookup tables from TRCs/gamma for faster forward/inverse transfer conversions.
- **Important symbols/config:** `fromGamma`, `fromTrc`, `setFromTransferFunction`, `setFromTransferGenericFunction`, `setFromTransferTable`, `m_unclampedToLinear` tracking.
- **Dependencies:** `QColorTrc` and transfer-function/table/generic implementations; `qPow`, `qRound`, `qBound`.
- **Integration role:** Precomputation backend used by `QColorTransformPrivate::updateLutsIn/Out()`.
- **Risks:** Precision/quantization tradeoffs (`ushort` table entries, 0..65280 scale); behavior depends on source curve bounds and monotonicity assumptions.
- **Study notes:** Compare table-building differences among function/table/generic paths; inverse generation strategy differs meaningfully (especially transfer table path).

## `sources/desktop/qtbase/src/gui/painting/qcolortrclut_p.h`
- **Purpose:** LUT container plus fast conversion helpers between encoded and linear domains (u8/u16/float and packed pixel formats).
- **Important symbols/config:** `ShiftUp=4`, `ShiftDown=4`, `Resolution=4080`; `m_toLinear`, `m_fromLinear`; `toLinear*`/`fromLinear*`; SIMD `convertWithTable` variants.
- **Dependencies:** SIMD intrinsics (`__SSE2__`/`__ARM_NEON__`), Qt RGB/RGBA types.
- **Integration role:** Performance-critical primitive reused throughout color conversion load/store paths.
- **Risks:** Float index helpers assume valid input range and can misindex if upstream clamping/range checks are bypassed; SIMD and scalar paths must remain numerically aligned.
- **Study notes:** Keep the 65280 scaling rationale in mind: it is chosen to make shift-based 8/16-bit conversions cheap and predictable.

## `sources/desktop/qtbase/src/gui/painting/qcompositionfunctions.cpp`
- **Purpose:** Implements QPainter composition and raster-op modes for ARGB32, RGBA64, and float RGBA backends.
- **Important symbols/config:** Per-format ops traits (`Argb32Operations`, `Rgba64Operations*`, `RgbaFPOperations*`), mode templates (`comp_func_*`), coverage helpers (`QFullCoverage`, `QPartialCoverage`), dispatch tables `qt_functionForMode*_C` with `static_assert` against `QPainter::NCompositionModes`.
- **Dependencies:** `qdrawhelper_p.h`, `qrgba64_p.h`, `qrgbafloat.h`, and compile-time feature gates `QT_CONFIG(raster_64bit)` / `QT_CONFIG(raster_fp)`.
- **Integration role:** Core blending backend used by raster paint engine via function-pointer tables selected by mode and pixel format.
- **Risks:** Large duplicated formula surface across 8/16/fp paths is error-prone; integer-vs-float formula differences can cause subtle cross-format visual mismatches; highly performance-tuned code is harder to refactor safely.
- **Study notes:** Start from the documented alpha math at file top, then verify each mode’s scalar formula and finally confirm table registration order matches `QPainter::CompositionMode`.

