# Research: sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/feature/CMakeLists.txt

Source group: `group-016419-4890f19b5502`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/feature/CMakeLists.txt`

- **Purpose**
  - Defines a Qt 6 shared library test artifact that exists mainly to package a resource (`qtlogo.png`) into a dynamic-feature-side binary for Android test coverage.

- **Important symbols / configuration**
  - `cmake_minimum_required(VERSION 3.16)`: baseline CMake level for this test subproject.
  - `qt6_add_library(tst_android_dynamic_feature_resources SHARED)`: creates shared lib target with no explicit C++ sources (resource-generated code is the payload).
  - `qt6_add_resources(... "dynamic_resources" PREFIX "/dynamic_resources" FILES "qtlogo.png")`: embeds PNG under resource prefix.
  - `target_link_libraries(... PRIVATE Qt6::Core)`: minimal Qt dependency for resource infrastructure.

- **Dependencies**
  - Build-time: CMake + Qt6 CMake API (`qt6_add_library`, `qt6_add_resources`).
  - Link-time: `Qt6::Core`.
  - Asset dependency: local `qtlogo.png`.

- **Integration role**
  - This target is likely consumed by Android dynamic feature tests to validate that resources packaged in a feature module are discoverable/usable at runtime (resource path expected from prefix).

- **Risks / fragility**
  - No normal source files: relies on CMake/Qt resource codegen behavior.
  - Resource path contract (`/dynamic_resources/...`) must match test lookup logic exactly.
  - If Android packaging or Qt resource handling changes, this test fixture can fail silently until runtime tests execute.

- **Study notes**
  - Check sibling test code for exact lookup path convention (typically `:/dynamic_resources/qtlogo.png`).
  - Verify whether the test validates mere existence vs image decoding; that affects required runtime plugins and failure modes.

## `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/feature/qtlogo.png`

- **Purpose**
  - Binary image fixture bundled into the dynamic-feature resource library for runtime resource access tests.

- **Important symbols / configuration (from header/chunks shown)**
  - PNG signature present.
  - `IHDR` indicates approx `46x55` pixels, indexed-color (`color type 3`), with palette (`PLTE`) and transparency data (`tRNS`).
  - Includes `pHYs` metadata and compressed `IDAT` payload.

- **Dependencies**
  - Embedded by Qt resource system via CMake file above.
  - Runtime use depends on what test does:
    - If byte/resource existence only: no image decode dependency.
    - If image decode: depends on Qt image reading support for PNG in test runtime.

- **Integration role**
  - Acts as deterministic static content to prove resource packaging and retrieval from the Android dynamic feature module.

- **Risks / fragility**
  - Binary corruption is hard to review in diffs.
  - Asset replacement (different size/format/palette) can break tests that assume dimensions/metadata/content.
  - Line-ending/text-mode mishandling during edits/transfers can corrupt file.

- **Study notes**
  - Treat as binary-only; avoid manual edits.
  - If test failures appear, verify resource path mapping first, then validate file integrity (checksum) and expected dimensions.

