# Research: sources/desktop/qtbase/src/gui/math3d/qgenericmatrix.cpp

Source group: `group-014358-cdc0fa1efce7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/math3d/qgenericmatrix.cpp`
- **Purpose:** Documentation/instantiation unit for `QGenericMatrix`; almost all behavior is template-defined in the header.
- **Important symbols/config:** `QT_IMPL_METATYPE_EXTERN(...)` for `QMatrix2x2` through `QMatrix4x3`; datastream docs are gated by `#ifndef QT_NO_DATASTREAM`.
- **Dependencies:** Includes `qgenericmatrix.h`; relies on Qt metatype system macros.
- **Integration role:** Ensures common fixed-size matrix typedefs are wired into Qt’s type/meta system and docs.
- **Risks:** No runtime logic here; behavior drift risk is mostly doc-vs-header mismatch.
- **Study notes:** Treat this file as API surface documentation plus metatype registration glue.

## `sources/desktop/qtbase/src/gui/math3d/qgenericmatrix.h`
- **Purpose:** Defines `QGenericMatrix<N, M, T>` template and nearly all arithmetic/storage behavior.
- **Important symbols/config:** Column-major storage `T m[N][M]`; row-major constructor/copy semantics; friend operators (`+,-,*,/`); typedefs `QMatrix2x2`...`QMatrix4x3`; `QT_NO_DEBUG_STREAM`/`QT_NO_DATASTREAM` gates.
- **Dependencies:** `qtguiglobal.h`, `qmetatype.h`, `qdebug.h`, `qdatastream.h`.
- **Integration role:** Generic matrix foundation used by higher-level math types (`QMatrix4x4`, quaternion rotation-matrix conversions).
- **Risks:** Exact float comparisons (`operator==`, `isIdentity`), division has no zero guard, bounds checks are `Q_ASSERT` only (debug builds), row/column convention confusion is easy.
- **Study notes:** Internal layout is OpenGL-friendly (column-major), but user-facing constructors/accessors are row-major-oriented.

## `sources/desktop/qtbase/src/gui/math3d/qmatrix4x4.cpp`
- **Purpose:** Implements 4x4 transform math: determinant/inversion, mapping, projection/view transforms, rotations/scales/translations, serialization/debug.
- **Important symbols/config:** `flagBits`-driven fast paths (`Identity`, `Translation`, `Scale`, `Rotation2D`, `Rotation`, `Perspective`, `General`); `orthonormalInverse()`, `optimize()`, `projectedRotate()`, `toTransform(distanceToPlane)`.
- **Dependencies:** `qmatrix4x4.h`, `qmath.h`, `qvariant.h`, `qquaternion.h`, `qtransform.h`, `<cmath>`.
- **Integration role:** Core 3D transform engine for QtGui math; heavily consumed by vector mapping, camera/projection code, and 2D/3D interop.
- **Risks:** Correctness depends on maintaining `flagBits`; many exact float comparisons and direct equality checks; singular inversions return identity (unless caller checks `invertible`); row-major API vs column-major storage is a persistent pitfall.
- **Study notes:** Fast paths are a major performance design point; inspect any direct element mutation paths because they can force `General` and lose optimization.

## `sources/desktop/qtbase/src/gui/math3d/qmatrix4x4.h`
- **Purpose:** Public API + many inline implementations for `QMatrix4x4`.
- **Important symbols/config:** In-class `float m[4][4]` (column-major), `Flags` enum ordering is semantically important, inline `operator*=` and free `operator*` include optimized branches, `data()`/non-const `operator()` force `General`.
- **Dependencies:** `qvector3d.h`, `qvector4d.h`, `qgenericmatrix.h`, `qrect.h`; optional quaternion/vector code via feature macros.
- **Integration role:** Front-door type for affine/projective transforms across Qt GUI and math classes.
- **Risks:** Division by zero is not broadly guarded at API level; exact comparison operators can surprise users; deprecated overloads remain for compatibility and can hide preferred APIs (`map()`).
- **Study notes:** Header contains substantial executable logic; not just declarations.

## `sources/desktop/qtbase/src/gui/math3d/qquaternion.cpp`
- **Purpose:** Implements non-constexpr quaternion operations: normalization, axis/angle, Euler conversions, matrix conversions, interpolation, direction/rotation utilities, serialization/debug.
- **Important symbols/config:** Newer types `Axis`, `Axes`, `EulerAngles<T>` docs and implementations (`since 6.11`); `slerp`, `nlerp`, `fromDirection`, `rotationTo`.
- **Dependencies:** `qdatastream.h`, `qmath.h`, `qvariant.h`, `qdebug.h`, `<cmath>`.
- **Integration role:** Rotation primitive that bridges vectors and matrices (`QMatrix3x3`, `QMatrix4x4` paths).
- **Risks:** Some functions assume normalized inputs (or normalize internally with thresholds); Euler conversion has explicit gimbal-lock fallback; exact/fuzzy threshold choices affect edge behavior.
- **Study notes:** Pay attention to documented rotation order for Euler methods to avoid semantic mismatch.

## `sources/desktop/qtbase/src/gui/math3d/qquaternion.h`
- **Purpose:** Declares quaternion API with extensive constexpr arithmetic and conversions.
- **Important symbols/config:** `QT7_ONLY`/`QT_GUI_INLINE_SINCE` gating for ABI/API evolution; `Axis` intentionally disables equality/hash to prevent premature semantics; `Axes` and `EulerAngles<T>` structured APIs.
- **Dependencies:** `qgenericmatrix.h`, `qvector3d.h`, `qvector4d.h`.
- **Integration role:** Lightweight inline math layer; runtime-heavy pieces are in `qquaternion.cpp`.
- **Risks:** Component-wise operators use exact float semantics; division operators do not comprehensively guard zero in all paths; API mix of old/new Euler/axes helpers can confuse usage.
- **Study notes:** Useful example of Qt’s incremental modernization strategy (constexpr expansion + compatibility shims).

## `sources/desktop/qtbase/src/gui/math3d/qvector2d.h`
- **Purpose:** Compatibility forwarding header for `QVector2D`.
- **Important symbols/config:** Just includes `qvectornd.h`; contains `#pragma qt_sync_stop_processing` marker block.
- **Dependencies:** `QtGui/qvectornd.h`.
- **Integration role:** Keeps stable include path while implementation lives in unified vector header.
- **Risks:** None functionally in this file; real behavior is elsewhere.
- **Study notes:** Use this as an alias include, not a source of implementation logic.

## `sources/desktop/qtbase/src/gui/math3d/qvector3d.h`
- **Purpose:** Compatibility forwarding header for `QVector3D`.
- **Important symbols/config:** Include-only wrapper around `qvectornd.h`.
- **Dependencies:** `QtGui/qvectornd.h`.
- **Integration role:** Preserves legacy include ergonomics.
- **Risks:** No local logic.
- **Study notes:** Implementation is centralized in `qvectornd.h/.cpp`.

## `sources/desktop/qtbase/src/gui/math3d/qvector4d.h`
- **Purpose:** Compatibility forwarding header for `QVector4D`.
- **Important symbols/config:** Include-only wrapper around `qvectornd.h`.
- **Dependencies:** `QtGui/qvectornd.h`.
- **Integration role:** Stable include path compatibility.
- **Risks:** No local logic.
- **Study notes:** Consult `qvectornd.h/.cpp` for actual behavior.

## `sources/desktop/qtbase/src/gui/math3d/qvectornd.cpp`
- **Purpose:** Out-of-line pieces for `QVector2D/3D/4D`: fuzzy compare, QVariant/debug/datastream ops, and 3D project/unproject.
- **Important symbols/config:** `QVector3D::project()`/`unproject()` use `QMatrix4x4`; feature-gated blocks for each vector dimension and stream/debug support.
- **Dependencies:** `qvectornd.h`, `qdatastream.h`, `qdebug.h`, `qvariant.h`, `qmatrix4x4.h`.
- **Integration role:** Runtime companion to heavily-inline vector header.
- **Risks:** `unproject()` uses `inverted()` without checking invertibility flag; if matrix is singular, behavior falls back through `QMatrix4x4`’s identity return path; homogeneous `w` fallback (`w=1`) can mask invalid transforms.
- **Study notes:** Key place to understand Qt/OpenGL viewport-space conversion conventions.

## `sources/desktop/qtbase/src/gui/math3d/qvectornd.h`
- **Purpose:** Unified definitions for `QVector2D`, `QVector3D`, `QVector4D` with constexpr-heavy operators/utilities.
- **Important symbols/config:** `QVECTORND_IS_HASHABLE`; friend `qHash`; tuple protocol (`std::tuple_size`, `tuple_element`, `get` friends); compile-time feature gates (`QT_NO_VECTOR*`).
- **Dependencies:** Qt core math/hash/point/rect utilities; forward refs to matrix/variant.
- **Integration role:** Foundational vector math used by matrix/quaternion APIs and general QtGui geometry code.
- **Risks:** Many safety checks are `Q_ASSERT` only (index/division), exact `==/!=` float semantics, affine conversion methods can silently return zero vectors when `w==0`.
- **Study notes:** Large amount of inline logic means performance is header-driven; ODR/ABI behavior depends on macro configuration.

