# Research: sources/desktop/qtbase/tests/auto/cmake/test_add_resources_binary_generated/CMakeLists.txt

Source group: `group-014942-58ef03c1c12e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resources_binary_generated/CMakeLists.txt`

**Purpose**
- Defines a CMake auto-test that verifies `qt6_add_resources(... OPTIONS "--binary")` generates binary `.rcc` artifacts and expected helper targets.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`, `project(test_add_resources_binary_generated)`.
- Optional include: `FindPackageHints.cmake` (for test environment package resolution).
- `find_package(Qt6Core REQUIRED HINTS ${Qt6Tests_PREFIX_PATH})`.
- `qt6_add_executable(... main.cpp)`.
- Two resource declarations:
  - `resources1` -> default binary output path.
  - `resources2` -> custom `DESTINATION "${CMAKE_CURRENT_BINARY_DIR}/resources2_custom.rcc"`.
- Compile defs injected into C++:
  - `RESOURCE1_FULL_PATH=.../resources1.rcc`
  - `RESOURCE2_FULL_PATH=.../resources2_custom.rcc`
- Hard assertions on generated internal targets:
  - `binary_resource_resources1`
  - `binary_resource_resources2`

**Dependencies**
- CMake + Qt CMake API (`qt6_add_executable`, `qt6_add_resources`).
- Qt6 Core package availability in test setup.

**Integration role**
- Build-system regression test in Qt’s CMake test suite: validates both default and custom destination behavior for binary resource generation and target creation side effects.

**Risks**
- Assumes specific generated target names (`binary_resource_*`), which is brittle if Qt internals rename them.
- Assumes default output filename for `resources1` is `resources1.rcc`.
- Runtime path macros depend on build-dir correctness.

**Study notes**
- This file tests both API contract and implementation detail (internal target naming), not just runtime behavior.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resources_binary_generated/main.cpp`

**Purpose**
- Runtime validation that generated `.rcc` files can be registered and expose expected resource paths.

**Important symbols / configuration**
- `QResource::registerResource(...)` for both generated files.
- `QFile::exists(":/resource1.txt")` and `QFile::exists(":/resource2.txt")` to verify resource visibility.
- `QResource::unregisterResource(...)` cleanup for both resources.
- Uses compile-time macros `RESOURCE1_FULL_PATH` / `RESOURCE2_FULL_PATH` from CMake.

**Dependencies**
- QtCore classes: `QFile`, `QResource`.
- Correct compile definitions supplied by CMake script.

**Integration role**
- Acts as the executable’s pass/fail oracle (`0` success, `-1` failure) for the CMake test.

**Risks**
- Assumes resource logical paths exactly `:/resource1.txt` and `:/resource2.txt` (tied to `PREFIX "/"` and file names).
- Any mismatch between generated output paths and macro values causes false negatives.

**Study notes**
- Minimal but effective end-to-end check: build-time resource generation + runtime registration + lookup.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resources_binary_generated/resource1.txt`

**Purpose**
- Fixture payload compiled into binary resource `resources1.rcc`.

**Important symbols / configuration**
- Plain text content: `Test resource1`.

**Dependencies**
- Consumed by `qt6_add_resources(... FILES resource1.txt ...)`.

**Integration role**
- Provides concrete artifact so runtime lookup `:/resource1.txt` can be validated.

**Risks**
- Very low; content itself is not asserted, only existence/path is.

**Study notes**
- Functions as presence-only test data, not semantic content validation.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_add_resources_binary_generated/resource2.txt`

**Purpose**
- Fixture payload compiled into binary resource with custom destination output.

**Important symbols / configuration**
- Plain text content: `Test resource2`.

**Dependencies**
- Consumed by `qt6_add_resources(... FILES resource2.txt ... DESTINATION ...resources2_custom.rcc)`.

**Integration role**
- Complements `resource1.txt` by exercising non-default output path scenario.

**Risks**
- Very low; same as above, existence/path is what matters.

**Study notes**
- Paired fixture enables comparison of default vs explicit `.rcc` destination flow.

