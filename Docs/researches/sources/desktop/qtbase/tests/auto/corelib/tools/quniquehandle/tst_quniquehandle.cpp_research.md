# Research: sources/desktop/qtbase/tests/auto/corelib/tools/quniquehandle/tst_quniquehandle.cpp

Source group: `group-016083-8f86f65a0e7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/tools/quniquehandle/CMakeLists.txt`

**Purpose**
Defines the `tst_quniquehandle` auto-test target for Qt CoreLib tools, with support for both in-tree Qt builds and standalone test builds.

**Important symbols / configuration**
- Conditional bootstrap:
  - If not building as part of Qt (`NOT QT_BUILDING_QT`) and not standalone-tests mode, it sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_quniquehandle LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_quniquehandle ...)`
  - Sources: `tst_quniquehandle.cpp`
  - Link: `Qt::CorePrivate` (test covers private API)

**Dependencies**
- CMake 3.16+
- Qt internal CMake API (`qt_internal_add_test`)
- `Qt6BuildInternals` for standalone setup
- `Qt::CorePrivate` for `quniquehandle_p.h`

**Integration role**
Acts as wiring between Qt’s test infrastructure and this unit test; ensures the same test can run in different build contexts.

**Risks**
- Reliance on `Qt::CorePrivate` and private headers means internal API changes can break build/tests.
- Uses Qt internal CMake macros, so less portable outside Qt build ecosystem.

**Study notes**
- This file is infrastructure-only; behavior validation is entirely in `tst_quniquehandle.cpp`.


### `sources/desktop/qtbase/tests/auto/corelib/tools/quniquehandle/tst_quniquehandle.cpp`

**Purpose**
Comprehensive unit test for RAII/move-only semantics of `QUniqueHandle` (private Qt utility), including ownership transfer, release/reset/swap behavior, comparison operators, sorting, and address-of interop.

**Important symbols / configuration**
- Includes private header: `#include <private/quniquehandle_p.h>`
- Test resource simulator:
  - `namespace GlobalResource`
  - `std::array<bool, 3> s_resources`
  - `handle = size_t`, `s_invalidHandle = size_t(-1)`
  - `open()/open(handle*)`, `close(handle)`, `isOpen`, `reset`, `isReset`
- Traits for `QUniqueHandle`:
  - `struct TestTraits { using Type = GlobalResource::handle; close(); invalidValue(); }`
  - `using Handle = QUniqueHandle<TestTraits>;`
- Qt test class:
  - `class tst_QUniqueHandle : public QObject`
  - `QTEST_MAIN(tst_QUniqueHandle)`

**Dependencies**
- Qt Test framework (`QTest`, `QVERIFY`, `QCOMPARE_*`, `QFETCH`, `_data()` patterns)
- C++ STL (`array`, `vector`, `sort`, `find_if`, move semantics)
- Qt warning control macros for self-move test (`QT_WARNING_*`)

**Integration role**
Validates contract of internal `QUniqueHandle` used in Qt internals:
- move-only ownership model (copy deleted)
- destructor-driven resource cleanup
- explicit ownership APIs (`reset`, `release`, `swap`)
- total ordering/equality semantics for value-like handles (int and pointer traits)
- API compatibility for “out-parameter” style acquisition via `operator&` / address-of support (`GlobalResource::open(&h)`)

**Risks**
- `GlobalResource::isOpen(h)` does not bounds-check; tests only safe if all handles are valid.
- `addressOf_returnsAddressOfHandle` depends on a non-obvious API behavior (`open(&h)` with `Handle*`), so regressions in address-of/out-param support may be subtle.
- Resource pool size is fixed at 3; test assumptions around allocation order (`resource1 > resource0`) are explicit preconditions and could fail if allocator behavior changes.
- Private API test: future internal refactors may require synchronized updates.

**Study notes**
- `init()` resets pool; `cleanup()` asserts full reset, so each test must leave no leaked ownership.
- Comparison behavior is tested with dedicated trait types (`int`, `int*`) to ensure operators mirror underlying handle type ordering.
- `release()` test confirms intentional ownership escape (destructor must not close released handle).

