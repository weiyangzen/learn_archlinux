# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/relocatable_change.cpp

Source group: `group-015301-92d400c9705f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/.gitignore)
- **Purpose:** Ignores the generated test binary `tst_qvariant` in this test directory.
- **Integration role:** Keeps local/build artifacts out of source control for this specific autotest target.
- **Risk:** Minimal; if binary naming changes, stale artifacts may stop being ignored.
- **Study note:** Confirms this directory is intended to build an in-tree executable named exactly `tst_qvariant`.

## FILE: [sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/CMakeLists.txt)
- **Purpose:** Defines and configures the `tst_qvariant` Qt autotest target.
- **Important symbols/config:** `qt_internal_add_test(tst_qvariant ...)`, `qvariant_resource_files` (`stream/qt4.9/`, `stream/qt5.0/`), MSVC `/bigobj`, `QT_NO_DOUBLECONVERSION` define gate, optional plugin module `tst_qvariant_relocatabilitychange`.
- **Dependencies:** Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::TestPrivate`; includes shared test helpers via `../../../other/qvariant_common`.
- **Integration role:** Wires test data resources and platform/feature-specific compile options needed by `tst_qvariant.cpp`, including dynamic plugin setup for relocatability-change testing.
- **Risk:** Private Qt libs and feature gates make this sensitive to internal API/config changes; plugin test only exists for shared-library builds with `QT_FEATURE_library`.
- **Study note:** The conditional standalone-test bootstrap path (`Qt6BuildInternals` + `STANDALONE_TEST`) is key for running this test outside full Qt superbuild context.

## FILE: [sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/relocatable_change.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/relocatable_change.cpp)
- **Purpose:** Builds plugin-side variant factory used to simulate relocatability metadata differences across module boundaries.
- **Important symbols/config:** `WHICH_TYPE_IS_RELOCATABLE` set to `RelocatableInPluginType`; `Q_DECLARE_TYPEINFO(..., Q_RELOCATABLE_TYPE)`; exported C symbol `pluginCreateVariant(bool)`.
- **Dependencies:** `relocatable_change.h`, `QVariant`, Qt export/namespace macros.
- **Integration role:** Loaded by `tst_QVariant::relocatabilityChange_*` via `QLibrary::resolve("pluginCreateVariant")`.
- **Risk:** Behavior depends on symbol visibility and plugin loading semantics; test assumptions are platform/build-mode sensitive.
- **Study note:** `extern "C"` avoids C++ name mangling so runtime symbol resolution is deterministic.

## FILE: [sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/relocatable_change.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/relocatable_change.h)
- **Purpose:** Shared template/type scaffold for creating `QVariant` payloads whose relocatability is compile-time controlled.
- **Important symbols/config:** `WHICH_TYPE_IS_RELOCATABLE` (required macro), `MaybeRelocatableTypeTemplate<I>`, concrete `RelocatableInAppType` / `RelocatableInPluginType`, `relocatabilityChange_create<Type>()`.
- **Dependencies:** `<qvariant.h>`, `<QtTest/QTest>`, `<type_traits>`, `QTypeInfo`, `QVariant::Private::*` internals.
- **Integration role:** Used in both app test TU and plugin TU with opposite relocatability definitions to verify runtime meta-type interface divergence.
- **Risk:** Heavy reliance on private/internal QVariant invariants (`FitsInInternalSize`, `CanUseInternalSpace`) can break with internal refactors.
- **Study note:** Static assertions intentionally enforce “non-trivial but small” type characteristics so storage-mode differences are observable.

## FILE: [sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/tst_qvariant.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/tst_qvariant.cpp)
- **Purpose:** Comprehensive regression/behavior test suite for `QVariant` construction, conversion, comparison, serialization, container views/iterables, pointer/reference APIs, and meta-type integration.
- **Important symbols/config:** `tst_QVariant` (QObject test class with extensive `private slots`), compile-time API checks for `get_if/get`, `Q_DECLARE_METATYPE` coverage for many custom and STL-backed types, relocatability plugin test path (`pluginCreateVariant` + `relocatabilityChange`), data-driven helpers (`addNumberConversions`, `checkNumberConversions`, iterable test templates), deprecated/compatibility gates (`QT_DEPRECATED_SINCE`, Qt4/Qt5 stream fixtures).
- **Dependencies:** Broad QtCore/QtGui/QtTest surface plus private headers (`qmetatype_p.h`, `qcomparisontesthelper_p.h`, `qlocale_p.h`), STL (`variant`, containers, algorithms), dynamic loading (`QLibrary` in shared builds), and resource testdata (`:/stream/qt4.9`, `:/stream/qt5.0`).
- **Integration role:** Acts as contract test for QVariant semantics across API layers: user-facing conversions, meta-type registry behavior, data stream ABI compatibility, and internal storage/relocatability edge cases.
- **Risks:** High maintenance fragility from warning-string matching, platform-conditional skip/fail logic, global/static registration side effects (`calledOnce` guards), and direct checks against private internals/visibility assumptions.
- **Study notes:** Read in slices: (1) compile-time API assertions, (2) numeric/string/date conversion matrices, (3) meta-type/custom-type registration and stream tests, (4) iterable/meta-container adapters, (5) relocatability plugin cross-module case. This file is intentionally monolithic and doubles as a behavioral spec for many historical edge cases.

