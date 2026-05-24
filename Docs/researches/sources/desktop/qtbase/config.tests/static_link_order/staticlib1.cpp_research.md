# Research: sources/desktop/qtbase/config.tests/static_link_order/staticlib1.cpp

Source group: `group-013381-c606bc733fe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/config.tests/static_link_order/CMakeLists.txt`
- **Purpose**: Defines a Qt config test that reproduces a static link ordering failure with `ld`-like linkers when using older CMake link line generation.
- **Important symbols/config**:
  - `cmake_minimum_required(VERSION 3.16)`
  - `add_library(objLib OBJECT objlib.cpp)`
  - `add_library(staticLib STATIC staticlib1.cpp staticlib2.cpp)`
  - `target_link_libraries(staticLib INTERFACE objLib "$<TARGET_OBJECTS:objLib>")`
  - `add_executable(static_link_order_test main.cpp)` + link to `staticLib`
- **Dependencies**: CMake generator behavior; linker behavior (`ld` vs `lld`); object library + static archive interaction.
- **Integration role**: Part of Qt’s configure-time capability/bug detection matrix; validates whether produced link command order can resolve transitive symbols across object/static components.
- **Risks**:
  - Behavior is toolchain-version-sensitive (CMake and linker).
  - INTERFACE/object usage is subtle and can mask ordering bugs on some linkers (`lld` won’t reproduce).
- **Study notes**: Core issue is one-pass static archive resolution order; unresolved symbol chain is intentionally split across `main -> staticlib1 -> objlib -> staticlib2`.

### `sources/desktop/qtbase/config.tests/static_link_order/main.cpp`
- **Purpose**: Minimal entry point to trigger the dependency chain by calling `staticLibFunc1()`.
- **Important symbols/config**: `void staticLibFunc1();`, `main()`.
- **Dependencies**: Requires `staticLibFunc1` from `staticlib1.cpp`.
- **Integration role**: Seed reference that pulls in first archive member but not directly `staticLibFunc2`, enabling the ordering test condition.
- **Risks**: If additional direct references are added, test may stop reproducing the intended linker edge case.
- **Study notes**: Intentionally sparse to keep symbol pull-in behavior deterministic.

### `sources/desktop/qtbase/config.tests/static_link_order/objlib.cpp`
- **Purpose**: Object-library translation unit that introduces a second-level dependency on `staticLibFunc2()`.
- **Important symbols/config**: `objLibFunc()`, forward decl `void staticLibFunc2();`.
- **Dependencies**: Needs `staticLibFunc2` from `staticlib2.cpp`.
- **Integration role**: Critical bridge in the failing chain; linked as object content via generator expression from `CMakeLists.txt`.
- **Risks**: If this file is archived/linked differently, the ordering failure profile changes.
- **Study notes**: Demonstrates unresolved symbol emerging only after object file inclusion, which is the crux of the order problem.

### `sources/desktop/qtbase/config.tests/static_link_order/staticlib1.cpp`
- **Purpose**: First static-library symbol reachable from `main`, then delegates to `objLibFunc()`.
- **Important symbols/config**: `staticLibFunc1()`, forward decl `void objLibFunc();`.
- **Dependencies**: Requires `objLibFunc` from `objlib.cpp`.
- **Integration role**: Creates transitive pull: executable references this unit, which then requires object-library symbol.
- **Risks**: Any direct call to `staticLibFunc2` here would alter archive extraction behavior and weaken the test.
- **Study notes**: Designed to force multi-step resolution rather than direct resolution.

### `sources/desktop/qtbase/config.tests/static_link_order/staticlib2.cpp`
- **Purpose**: Defines the terminal symbol `staticLibFunc2()` needed by `objlib.cpp`.
- **Important symbols/config**: `void staticLibFunc2() {}`.
- **Dependencies**: None internal; provides dependency target for others.
- **Integration role**: The symbol that may be missed when archive/object ordering is wrong.
- **Risks**: Over-simplification is intentional; adding extra refs could accidentally change link extraction.
- **Study notes**: Empty body keeps semantics irrelevant; only symbol availability/order matters.

