# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/tst_qmetatype_common.h

Source group: `group-015288-cab76c14c087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qmetatype`.
- **Important symbols/config:** Single entry `tst_qmetatype`.
- **Dependencies:** Build artifact naming from Qt test build system.
- **Integration role:** Keeps repo clean when this auto-test is built locally.
- **Risks:** If target name changes, ignore rule can go stale.
- **Study notes:** Confirms expected test binary name used by CMake target.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/CMakeLists.txt`
- **Purpose:** Defines the `tst_qmetatype` test and two helper shared libs used for cross-library metatype interface checks.
- **Important symbols/config:** `qt_internal_add_cmake_library(qmetatype_lib1/lib2)`, `qt_internal_add_test(tst_qmetatype)`, `TESTDATA ./typeFlags.bin`, hidden symbol visibility, OHOS `BUILD_RPATH_USE_ORIGIN`, MSVC `/bigobj`.
- **Dependencies:** `Qt::CorePrivate`, `Qt::TestPrivate`, `Qt::Gui`, helper libs, include path to `qvariant_common`.
- **Integration role:** Wiring point for all test sources (`tst_qmetatype*.cpp`) and runtime data (`typeFlags.bin`).
- **Risks:** Private Qt modules and platform-specific behavior (OHOS rpath, MSVC object size) can break portability.
- **Study notes:** Helper libs are intentionally separate DSOs to test metatype equality/identity across module boundaries.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/lib1.cpp`
- **Purpose:** Builds namespace-scoped exported metatype factory functions for library 1.
- **Important symbols/config:** `#define LIB_NAMESPACE Lib1`, includes `lib_common.cpp`.
- **Dependencies:** `lib_common.cpp` macro expansion and `FOR_EACH_METATYPE_LIBS`.
- **Integration role:** One half of cross-library comparison tests (`operatorEqAcrossLibs`).
- **Risks:** Include-based code generation can hide compile issues until macro contracts change.
- **Study notes:** Namespace split is the key test mechanism, not behavior differences.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/lib2.cpp`
- **Purpose:** Same as `lib1.cpp`, but under namespace `Lib2`.
- **Important symbols/config:** `#define LIB_NAMESPACE Lib2`, includes `lib_common.cpp`.
- **Dependencies:** Same shared macro machinery as `lib1.cpp`.
- **Integration role:** Second DSO for validating metatype identity consistency across independently built libraries.
- **Risks:** Same macro/include fragility as `lib1.cpp`.
- **Study notes:** Symmetry with `lib1` is intentional to isolate runtime/interface identity effects.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/lib_common.cpp`
- **Purpose:** Macro-generated exported functions returning `QMetaType::fromType<T>()` for a curated set of types.
- **Important symbols/config:** `DECLARE_FUNCTION(TYPE, ID)`, `FOR_EACH_METATYPE_LIBS`.
- **Dependencies:** `<qcollator.h>`, `tst_qmetatype_libs.h`, `Q_DECL_EXPORT`, `LIB_NAMESPACE` macro.
- **Integration role:** Shared implementation for both helper DSOs used by runtime metatype equality tests.
- **Risks:** Depends on consistent type availability/headers; changing `FOR_EACH_METATYPE_LIBS` affects ABI surface of helper libs.
- **Study notes:** `ID` parameter in macro list is metadata for tests; function implementation itself uses `fromType<T>()`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/tst_qmetatype.cpp`
- **Purpose:** Main, large functional/regression test body for `QMetaType` behavior, flags, construction, conversion, comparison, registration, streaming, and metaobject/gadget interactions.
- **Important symbols/config:** `QTEST_MAIN(tst_QMetaType)`, many `Q_DECLARE_METATYPE`, compile-time `static_assert` trait checks, dynamic gadget registration via `QMetaObjectBuilder` and custom `QtPrivate::QMetaTypeInterface`, thread stress class `MetaTypeTorturer`, BC check using `typeFlags.bin`.
- **Dependencies:** `tst_qmetatype.h`, QtCore private API (`qmetaobjectbuilder_p.h`), QtTest, QtGui, optional threading/deprecated API blocks, helper factories/macros from common headers.
- **Integration role:** Core executable test logic; consumes helper libs and test data; coordinates with declarations in `tst_qmetatype.h` and extra tests in `tst_qmetatype2.cpp`/`3.cpp`.
- **Risks:**  
  - Heavy use of private internals (`QtPrivate::QMetaTypeInterface`) can break on internal refactors.  
  - Global static mutable state (`s_metaTypeInterfaces`, `s_managedTypes`, one-shot guards) makes order/one-run assumptions explicit.  
  - Platform/compiler conditional behavior (MSVC known bug paths, non-Windows iface pointer assumptions).  
  - Runtime registration side effects can leak across tests if sequencing changes.
- **Study notes:** Key high-value areas are dynamic type interface construction, cross-thread registration stress, and ABI/flag compatibility checks that defend long-term Qt behavior.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/tst_qmetatype.h`
- **Purpose:** Test fixture declaration plus shared test-only types/macros used across split source files.
- **Important symbols/config:** `class tst_QMetaType` slots list, `GadgetPropertyType`, custom helper types (`CustomConvertibleType`, `CustomMovable`, gadget structs), container/type-name macros (`CREATE_AND_VERIFY_CONTAINER`, `FOR_EACH_STATIC_PRIMITIVE_TYPE`, etc.).
- **Dependencies:** `QTest`, `tst_qmetatype_common.h`, `tst_qvariant_common.h`.
- **Integration role:** Contract surface for all `tst_qmetatype*.cpp` compilation units; centralizes reusable test meta-types and macro utilities.
- **Risks:** Large macro surface and many declared metatypes increase coupling and potential subtle ODR/normalization issues.
- **Study notes:** This header is both API and data model for test scenarios; many runtime expectations are encoded here (especially conversion/comparability assumptions).

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/tst_qmetatype2.cpp`
- **Purpose:** Supplementary test implementation focused on converters, equality semantics, type normalization, deprecated API bridging, and cross-library metatype equality.
- **Important symbols/config:** `registerCustomTypeConversions()`, converter functors (including `std::optional`-returning converters), `operatorEqAcrossLibs`, debug stream message assertions, normalization macro checks.
- **Dependencies:** `tst_qmetatype.h`, `tst_qmetatype_libs.h`, private headers (`qmetaobjectbuilder_p.h`, `qcomparisontesthelper_p.h`), helper DSOs (`Lib1`, `Lib2` imports).
- **Integration role:** Completes coverage omitted from main file; validates nuanced conversion registration behavior and ABI/interface identity assumptions.
- **Risks:**  
  - One-shot guards (`calledOnce`) indicate global mutable registration state; reruns in-process are intentionally limited.  
  - Interface-pointer equality checks are platform-gated and could still be fragile with loader/linker variations.
- **Study notes:** Especially useful for understanding `QMetaType::registerConverter` semantics and optional-conversion success behavior.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/tst_qmetatype3.cpp`
- **Purpose:** Minimal extra TU to run second half of automatic template registration coverage.
- **Important symbols/config:** `automaticTemplateRegistration_2()` invoking `FOR_EACH_STATIC_PRIMITIVE_TYPE(PRINT_2ARG_TEMPLATE)`.
- **Dependencies:** `tst_qmetatype.h`, `qmetaobjectbuilder_p.h` include (unused here but consistent with suite context).
- **Integration role:** Keeps compilation/test logic split manageable and exercises macro-generated 2-arg container registrations.
- **Risks:** Macro-driven test generation can hide missing cases if macro lists drift.
- **Study notes:** Companion to `automaticTemplateRegistration_1()` in main file.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/tst_qmetatype_common.h`
- **Purpose:** Shared metatype test utilities/factories used by `tst_qmetatype` (and noted as also used by `tst_qsettings`).
- **Important symbols/config:** Core metatype iteration macros (`FOR_EACH_CORE_METATYPE`), `MetaEnumToType` mapping, `DefaultValueFactory`, extensive `TestValueFactory<MetaTypeId>` specializations.
- **Dependencies:** `<QtCore>`, C float limits/macros, Qt metatype macro lists (`QT_FOR_EACH_STATIC_*`).
- **Integration role:** Provides deterministic construction/test values for generic create/construct/copy tests across many built-in metatypes.
- **Risks:**  
  - Time-dependent factories (`QDate::currentDate()`, `QTime::currentTime()`) may reduce strict determinism.  
  - Feature-gated branches (regex support) change expected behavior by build config.
- **Study notes:** Central reference for how generic tests map integer metatype IDs back to concrete C++ types.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/tst_qmetatype_libs.h`
- **Purpose:** Declares the cross-library type list used to generate/export/import metatype accessor functions.
- **Important symbols/config:** `FOR_EACH_METATYPE_LIBS(F)` with `void`, `int`, `QString`, `QCollator`, `div_t`, expected built-in IDs metadata comments.
- **Dependencies:** `<qmetatype.h>`, `<stdlib.h>` for `div_t`.
- **Integration role:** Shared macro contract between helper libs and `operatorEqAcrossLibs` test code.
- **Risks:** Type set mixes built-in/non-built-in/exported/non-exported intentionally; behavior expectations depend on that taxonomy.
- **Study notes:** Good map of the exact cases being validated for interface/type-id stability across DSOs.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetatype/typeFlags.bin`
- **Purpose:** Binary snapshot of historical metatype flag values used for backward-compatibility checks (`flagsBinaryCompatibility6_0`).
- **Important symbols/config:** Loaded via `QDataStream` as `(typeId, flags)` pairs.
- **Dependencies:** CMake `TESTDATA`, test loader in `tst_qmetatype.cpp`.
- **Integration role:** Guards against illegal ABI-visible trait changes in built-in metatypes.
- **Risks:**  
  - Opaque binary format without inline schema/version marker in file itself.  
  - Requires careful regeneration policy when intentional compatibility boundaries evolve.
- **Study notes:** Data artifact, not source logic; interpretation is defined entirely in test code comments/loader logic.

