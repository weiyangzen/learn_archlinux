# Research: sources/desktop/qtbase/tests/auto/corelib/global/qnumeric/tst_qnumeric.cpp

Source group: `group-015088-1350650a2ea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/global/qnumeric/.gitignore`
**Purpose**
- Ignores the built test binary `tst_qnumeric` in this test directory.

**Important symbols/configuration**
- Single entry: `tst_qnumeric`.

**Dependencies**
- None (Git behavior only).

**Integration role**
- Keeps local/build artifacts out of source control for this specific auto test.

**Risks**
- If binary naming changes, stale artifacts may stop being ignored.

**Study notes**
- Minimal file; mainly confirms expected test executable name.


## `sources/desktop/qtbase/tests/auto/corelib/global/qnumeric/CMakeLists.txt`
**Purpose**
- Declares and wires the `tst_qnumeric` Qt auto-test target.

**Important symbols/configuration**
- Standalone test bootstrap when not building inside full Qt tree:
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qnumeric ...)`
  - Source: `tst_qnumeric.cpp`
  - Link: `Qt::CorePrivate`

**Dependencies**
- CMake >= 3.16 in standalone mode.
- Qt internal build infrastructure (`Qt6BuildInternals`, `Qt::CorePrivate`).

**Integration role**
- Connects this test to Qt’s internal test harness and ensures private Core numeric APIs are reachable.

**Risks**
- Uses private Qt internals; API or build-system shifts can break test linkage in future refactors.

**Study notes**
- `Qt::CorePrivate` linkage indicates this test validates internal numeric helpers, not only public APIs.


## `sources/desktop/qtbase/tests/auto/corelib/global/qnumeric/tst_qnumeric.cpp`
**Purpose**
- Comprehensive validation suite for Qt numeric utilities: floating-point classification/comparison, NaN/Inf behavior, overflow-safe integer math, wide multiplication, saturating casts, and unsigned absolute conversion.

**Important symbols/configuration**
- Floating-point coverage:
  - `qFuzzyCompare`, `qFuzzyIsNull`, `qFpClassify`, `qIsNaN`, `qIsInf`, `qIsFinite`, `qInf`, `qQNaN`, `qSNaN`, `qFloatDistance`.
  - Template helpers by float type (`float`/`double`), with `Fuzzy<float/double>::scale`.
- Integer overflow coverage:
  - `qAddOverflow`, `qSubOverflow`, `qMulOverflow`.
  - Runtime template test matrices plus compile-time `static_assert` blocks (`namespace OverflowTest`).
- Internal/private helper validation:
  - `QtPrivate::qMulOverflowWideMultiplication`.
  - `QtPrivate::qUnsignedAbs`.
- Qt 6.26 numeric API check:
  - `q26::saturating_cast` static asserts.
- Platform/compiler guards:
  - `QT_HAS_128_BIT_MULTIPLICATION` derived from pointer size/intrinsics.
  - `QT_CONFIG(signaling_nan)`, `Q_OS_WASM`, MSVC/GCC/GHS conditionals.
  - `#pragma GCC optimize "no-fast-math"` and fast-math skips/xfails.

**Dependencies**
- Qt test framework: `QTest`, `QTEST_APPLESS_MAIN`.
- Qt global/private numeric headers: `<QtGlobal>`, `"private/qnumeric_p.h"`, `<QtCore/q26numeric.h>`.
- C/C++ numeric libs: `<math.h>`, `<float.h>`, `<limits.h>`, `std::numeric_limits`.

**Integration role**
- Acts as regression/portability safety net for core numeric semantics across compilers/architectures.
- Verifies both runtime behavior and constexpr evaluability for overflow math APIs.

**Risks**
- Highly platform-sensitive expectations (NaN payload/signaling behavior, denormals, overflow intrinsics, fast-math mode).
- Conditional skips/xfails can mask regressions on specific toolchains.
- Uses private headers; internal implementation churn may require synchronized test updates.

**Study notes**
- Read by test families:
  1. Floating-point behavior (`fuzzy*`, `rawNaN`, `generalNaN`, `infinity`, `classifyfp`, `distance`).
  2. Integer overflow runtime templates (`addOverflow_template`, `mulOverflow_template`, `signedOverflow`).
  3. Compile-time guarantees (`OverflowTest`, `SaturateCastTest`, `UnsignedAbsTest`).
- Pay attention to architecture gates around 64-bit signed multiply and wide-multiplication fallback logic.

