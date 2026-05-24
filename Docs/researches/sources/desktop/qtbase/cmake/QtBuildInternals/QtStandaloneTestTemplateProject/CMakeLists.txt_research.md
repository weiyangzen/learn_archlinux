# Research: sources/desktop/qtbase/cmake/QtBuildInternals/QtStandaloneTestTemplateProject/CMakeLists.txt

Source group: `group-013354-6abd52af5f6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/cmake/QtBuildInternals/QtStandaloneTestTemplateProject/CMakeLists.txt`

### Purpose
Entry-point CMake template for running a Qt standalone test project by resolving a target test path, bootstrapping Qt BuildInternals, and then building the target test as a subdirectory.

### Important Symbols / Configuration
- `QT_STANDALONE_TEST_PATH`: input path to the standalone test project (directory or `CMakeLists.txt` path).
- `PWD`: optional caller-provided working directory used to resolve `QT_STANDALONE_TEST_PATH` deterministically.
- `absolute_project_path`: normalized real path used as the actual test source dir.
- `project_name`: inferred from final directory name.
- `project(${project_name} VERSION 6.0.0 LANGUAGES C CXX)`: creates a wrapper project context.
- `find_package(Qt6 REQUIRED COMPONENTS BuildInternals Core)`: ensures required Qt infrastructure.
- `include(.../Main.cmake NO_POLICY_SCOPE)`: imports shared standalone-test setup logic.
- `add_subdirectory("${absolute_project_path}" "build_dir")`: integrates target test project into this wrapper build.

### Dependencies
- CMake `>=3.16`.
- Qt6 packages: `BuildInternals`, `Core`.
- Local companion file: `Main.cmake`.

### Integration Role
Acts as a stable launcher/wrapper around arbitrary standalone test sources, sanitizing path input and ensuring private Qt build setup is loaded before delegating to the real test project.

### Risks
- Heavy reliance on externally provided `QT_STANDALONE_TEST_PATH`; bad input fails late at `add_subdirectory`.
- Path normalization behavior can vary across platforms/symlink layouts.
- `project_name` derived from directory name could collide or be non-ideal in aggregated builds.

### Study Notes
- The `REALPATH` pass appears intended to normalize/complete path details (including Windows drive handling comment).
- Logic explicitly supports passing either a directory or a direct `CMakeLists.txt` path.

---

## FILE: `sources/desktop/qtbase/cmake/QtBuildInternals/QtStandaloneTestTemplateProject/Main.cmake`

### Purpose
Shared setup script for standalone Qt tests: enables internal/private Qt CMake APIs, discovers required standalone test package configs, sets language standards, and isolates install prefix to avoid polluting the Qt installation.

### Important Symbols / Configuration
- `QT_INTERNAL_IS_STANDALONE_TEST=TRUE`: marks this build mode.
- `QT_FIND_PRIVATE_MODULES=TRUE`: makes `find_package(Qt6 COMPONENTS Foo)` also pull private module counterparts.
- `qt_internal_project_setup()`: policy/version/internal project initialization.
- `find_package(Qt6 REQUIRED)`: required before private API setup (notably for cross-compile host path readiness per comment).
- `qt_build_internals_set_up_private_api()`: enables Qt private build internals.
- `qt_get_standalone_parts_config_files_path(standalone_parts_config_path)`: discovers config directory.
- `file(GLOB ...)` + `include(...)`: loads all standalone-part config files.
- `qt_set_language_standards()`: applies language standard settings after feature availability.
- `qt_internal_set_up_fake_standalone_parts_install_prefix()`: redirects local install prefix away from real Qt install tree.

### Dependencies
- Qt6 CMake functions/macros provided by BuildInternals/Qt setup modules.
- Discovered `StandaloneTestsConfig`-style files in the standalone parts config path.

### Integration Role
Central orchestration layer that prepares a consistent private-API-capable environment for any standalone test project added by the wrapper `CMakeLists.txt`.

### Risks
- `file(GLOB)` can over-include configs not needed for a specific test; may increase configure complexity or introduce accidental coupling.
- Inclusion order from globbed files may matter if configs have implicit ordering assumptions.
- Use of private Qt CMake APIs can be brittle across Qt internal changes.

### Study Notes
- Comments reveal cross-compilation sensitivity (`QT_HOST_PATH` initialization timing).
- The fake install-prefix step is a safety mechanism to prevent test installs from contaminating Qt’s actual install prefix.

