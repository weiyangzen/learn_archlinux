# Research: sources/desktop/plasma-workspace/appiumtests/CMakeLists.txt

Source group: `group-012408-84486f8e3bb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/appiumtests/CMakeLists.txt`

**Purpose**
- Gates and wires Plasma Workspace Appium/Selenium GUI test subprojects.
- Ensures these tests are only configured in valid environments (Linux + testing enabled + required AT-SPI Selenium server available, with CI exception behavior).

**Important symbols / configuration**
- `if(NOT BUILD_TESTING OR NOT CMAKE_SYSTEM_NAME MATCHES "Linux") return()`
  - Hard stop unless test builds are enabled and target OS is Linux.
- `find_package(SeleniumWebDriverATSPI)`
  - Looks up the accessibility-backed Selenium server dependency.
- `set_package_properties(SeleniumWebDriverATSPI ...)`
  - Metadata for feature reporting:
  - `DESCRIPTION`: AT-SPI server component for Selenium tests.
  - `PURPOSE`: required for GUI tests.
  - `URL`: upstream project location.
  - `TYPE OPTIONAL`: dependency is declared optional at packaging/reporting level.
- `if(NOT SeleniumWebDriverATSPI_FOUND AND NOT DEFINED ENV{KDECI_BUILD}) return()`
  - Local/dev builds silently skip these tests if dependency missing.
  - CI (`KDECI_BUILD` set) does **not** skip here, allowing CI to catch missing dependency/misconfiguration explicitly.
- `add_subdirectory(...)`
  - Enables test suites under: `applets`, `kcms`, `krunner`, `wallpapers`.

**Dependencies**
- Build-system conditions: `BUILD_TESTING`, `CMAKE_SYSTEM_NAME`.
- External package: `SeleniumWebDriverATSPI`.
- Environment flag: `KDECI_BUILD`.

**Integration role**
- Acts as the top-level dispatcher for Appium test modules in Plasma Workspace.
- Provides a controlled “opt-in by environment capability” entry point before loading suite-specific CMake in child directories.

**Risks / edge cases**
- `TYPE OPTIONAL` plus early `return()` can hide missing test coverage on developer machines.
- Behavior divergence between local and CI due to `KDECI_BUILD` exception can cause “works locally, fails in CI” surprises.
- Linux-only guard prevents accidental non-Linux test setup but also means no cross-platform fallback path is present.

**Study notes**
- This file is policy-heavy, logic-light: it defines *when* tests exist in the build graph, not how they run.
- To understand concrete test execution and required runtime stack, inspect child dirs (`applets/`, `kcms/`, `krunner/`, `wallpapers/`) next.


