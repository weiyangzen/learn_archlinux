# Research: sources/desktop/qtbase/tests/auto/cmake/test_private_includes/CMakeLists.txt

Source group: `group-014976-35f75dd6ce44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_private_includes/CMakeLists.txt`

**Purpose**
Minimal CMake test project validating that Qt private GUI headers/libs are discoverable and linkable in an out-of-tree consumer build.

**Important symbols/configuration**
- `cmake_minimum_required(VERSION 3.16)`: pins baseline CMake features.
- `project(test_private_includes)`: isolated test project.
- `find_package(Qt6GuiPrivate REQUIRED)`: key assertion; requires private Qt GUI package metadata to be exported.
- `add_executable(testapp main.cpp)`
- `target_link_libraries(testapp PRIVATE Qt::GuiPrivate)`: links against private GUI target.

**Dependencies**
- CMake ≥ 3.16.
- Qt package config providing `Qt6GuiPrivate` and target `Qt::GuiPrivate`.

**Integration role**
Part of Qt’s CMake auto-tests, specifically checking private include/module consumption workflow rather than public API usage.

**Risks**
- Private package naming/target export changes will break this test quickly.
- Environment/package layout issues can fail `find_package` even if code is valid.
- Using private module in consumer code is inherently unstable across Qt versions.

**Study notes**
- This file is intentionally tiny: almost all test value is in `find_package(Qt6GuiPrivate)` and linking `Qt::GuiPrivate`.
- Useful as a reference for reproducing private-module discovery issues in CMake.

---

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_private_includes/main.cpp`

**Purpose**
Compile-time/use-site smoke test that includes and touches Qt private QPA types from `GuiPrivate`.

**Important symbols/configuration**
- Public headers: `QGuiApplication`, `QScreen`.
- Private headers:
  - `<qpa/qplatformscreen.h>`
  - `<QtGui/qpa/qplatformpixmap.h>`
- Private classes used:
  - `QPlatformScreen` via `app.screens().first()->handle()`
  - `QPlatformPixmap` via `QPixmap::handle()`
- Calls `geometry()` and `width()` to force symbol/type usability.

**Dependencies**
- `Qt::GuiPrivate` (for private headers/types).
- Runtime GUI app setup (`QGuiApplication`) and screen list access.

**Integration role**
Executable body ensures private include paths and private class declarations are actually consumable after linking `Qt::GuiPrivate`.

**Risks**
- `app.screens().first()` assumes at least one screen; runtime may fail in headless setups.
- QPA/private APIs are not source/binary stable; breakage expected across Qt internals changes.
- `QPixmap::handle()` exposes internal platform object assumptions.

**Study notes**
- This is a “touch internal API” test, not behavior validation.
- No assertions/test framework; success criterion is essentially build/link/run without crashing early.

