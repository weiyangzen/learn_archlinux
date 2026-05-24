# Research: sources/desktop/qtbase/tests/auto/corelib/global/qxp/is_detected/tst_is_detected.cpp

Source group: `group-015094-924ad017d925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qxp/is_detected/CMakeLists.txt`

**Purpose**
- Defines the auto-test target `tst_qxp_is_detected` for Qt Core’s `qxp::is_detected` trait utilities.

**Important symbols / configuration**
- Conditional top-level setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qxp_is_detected ...)`
  - `EXCEPTIONS` enabled.
  - Source: `tst_is_detected.cpp`
  - Link dependency: `Qt::Core`.

**Dependencies**
- CMake + Qt internal build macros (`qt_internal_add_test`).
- `Qt6BuildInternals` when building standalone.
- Qt Core library for type-trait headers and QtTest plumbing.

**Integration role**
- Build-system glue that makes this compile-time trait test run within Qt’s auto-test infrastructure and also supports standalone test builds.

**Risks**
- Uses Qt internal CMake API; portability outside Qt’s build ecosystem is limited.
- Standalone path depends on `Qt6BuildInternals` availability.

**Study notes**
- This file is minimal by design; all behavioral coverage is in `tst_is_detected.cpp`.
- `EXCEPTIONS` likely aligns test compile flags with expected Qt test defaults for this area.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qxp/is_detected/tst_is_detected.cpp`

**Purpose**
- Verifies `qxp` detection idiom helpers at compile time:
  - `qxp::is_detected_v`
  - `qxp::detected_t`
  - `qxp::detected_or_t`
  - `qxp::nonesuch`.

**Important symbols / test structure**
- Includes:
  - `<QtCore/qxptype_traits.h>` (feature under test)
  - `<QTest>` (test harness macro).
- Test class: `tst_qxp_is_detected : QObject` with `Q_OBJECT`, but no runtime test slots.
- Namespaces organize trait scenarios:
  - `InnerTypedefTest`: probes detection of inner typedef `T::Foo`.
  - `ReflectionTest`: probes detection of callable `const T&.foo()`.
  - `InnerTypedefTestFriend`: friend-access edge cases with helper template alias.
- Macro `FAIL(Type)` is used in two namespaces to enforce three expectations for failing cases:
  - `!is_detected_v`
  - `detected_or_t` yields fallback type
  - `detected_t` yields `qxp::nonesuch`.
- Entrypoint:
  - `QTEST_APPLESS_MAIN(tst_qxp_is_detected);`
  - includes generated MOC file.

**Dependencies**
- Qt Core type traits implementation (`qxptype_traits.h`).
- Standard type-traits/utilities used indirectly (`std::is_same_v`, `std::declval`).
- QtTest build/runtime harness macros, though assertions are compile-time.

**Integration role**
- Acts as a regression/contract test for Qt’s detection idiom behavior across varied member forms (typedef, member function qualifiers, overload/default args, data members, accessibility/friendship).
- Since checks are `static_assert`, failures surface at compile time in CI rather than runtime test execution.

**Risks**
- Accessibility/SFINAE compiler bugs are explicitly acknowledged; some assertions are commented out (`C`, `H`, `I`, friend-related inaccessible cases), reducing coverage for access-control semantics.
- Heavy compile-time assertion style can be sensitive to compiler differences and language-mode behavior.
- No runtime test methods means harness exists mainly to satisfy test framework conventions.

**Study notes**
- Good reference for expected semantics of `detected_t` vs `detected_or_t`.
- `ReflectionTest::E` confirms default arguments still satisfy zero-arg call expression.
- `ReflectionTest::F` demonstrates ref-qualifier mismatch (`const&&`) is intentionally rejected for `const T&`.
- Friend-access section suggests intended future coverage once compiler SFINAE/access issues are reliably handled.

