# Research: sources/desktop/qtbase/bin/qt-cmake-private-install.cmake.in

Source group: `group-013338-0c43cad773ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/bin/qmake-and-qtpaths-wrapper.bat.in`
- **Purpose**: Windows wrapper template that launches a host Qt tool (`qmake`/`qtpaths` variant via placeholders) with a forced `-qtconf` pointing to `target_qt.conf` next to the wrapper.
- **Important symbols/config**: `@host_qt_bindir@`, `@tool_name@`, `@tool_version@`; `%~dp0` for script directory; `%*` forwards all args.
- **Dependencies**: Target executable in host Qt bindir; `target_qt.conf` file in wrapper directory.
- **Integration role**: Keeps tool resolution/configuration deterministic in installed/relocated Qt layouts by injecting explicit qtconf.
- **Risks**: Unquoted executable path may break if `@host_qt_bindir@` contains spaces; relies on valid generated placeholders and conf presence.
- **Study notes**: Compare with `.in` shell version for quoting/arg-forwarding differences.

### `sources/desktop/qtbase/bin/qmake-and-qtpaths-wrapper.in`
- **Purpose**: POSIX equivalent wrapper for Qt host tools with explicit `-qtconf`.
- **Important symbols/config**: Computes absolute `script_dir_path` via `dirname` + subshell `cd/pwd`; placeholders `@host_qt_bindir@/@tool_name@@tool_version@`.
- **Dependencies**: Host Qt tool binary and `target_qt.conf` beside script.
- **Integration role**: Supports relocatable Qt tool invocation on Unix-like systems.
- **Risks**: Uses `$*` (word-splitting risk) instead of `"$@"`; backtick style command substitution is older/less robust than `$(...)`.
- **Study notes**: Arg handling behavior differs from many modern shell wrappers; worth checking if intentional for compatibility.

### `sources/desktop/qtbase/bin/qt-cmake-create.bat.in`
- **Purpose**: Windows helper to initialize a CMake project via Qt’s `QtInitProject.cmake`.
- **Important symbols/config**: `@CMAKE_COMMAND@` fallback to `cmake`; `PROJECT_DIR` from arg or `%cd%`; config script path via `@__GlobalConfig_relative_path_from_bin_dir_to_cmake_config_dir@`.
- **Dependencies**: CMake executable; `QtInitProject.cmake` reachable relative to `bin`.
- **Integration role**: User-facing bootstrap command in Qt toolchain.
- **Risks**: Strict arg count (`>1` shows help) may reject benign extra flags; depends on path correctness from generated placeholders.
- **Study notes**: `.bat` and shell variant align in behavior, useful for cross-platform consistency checks.

### `sources/desktop/qtbase/bin/qt-cmake-create.in`
- **Purpose**: POSIX counterpart of `qt-cmake-create` for running `QtInitProject.cmake`.
- **Important symbols/config**: `HELP_MESSAGE`; `@CMAKE_COMMAND@` with file-existence fallback to `cmake`; `PROJECT_DIR` from `$1` or `$PWD`.
- **Dependencies**: CMake; generated relative path to `QtInitProject.cmake`.
- **Integration role**: Standard Qt CLI entrypoint for project scaffolding/init.
- **Risks**: Accepts max one arg only; if caller needs extra CMake script vars, wrapper disallows them by design.
- **Study notes**: Uses `exec` to replace shell process; good for preserving exit status and avoiding wrapper residue.

### `sources/desktop/qtbase/bin/qt-cmake-private-install.cmake.in`
- **Purpose**: Internal CMake script to install all Qt build configurations (multi-config workaround).
- **Important symbols/config**: `@__qt_configured_configs@`, `@__qt_skip_strip_installed_artifacts@`, required `QT_BUILD_DIR`; optional `--strip`.
- **Dependencies**: `CMAKE_COMMAND`; functional `cmake --install`; build dir with install rules.
- **Integration role**: Bridges current CMake multi-config install limitations (explicitly references upstream issues).
- **Risks**: Fails hard on first bad config; `should_skip_strip` truthiness depends on substituted string semantics; no per-config retry.
- **Study notes**: Good example of Qt embedding temporary upstream toolchain workarounds in generated scripts.

### `sources/desktop/qtbase/bin/qt-cmake-standalone-test.in`
- **Purpose**: Template launcher for standalone test CMake flow.
- **Important symbols/config**: Entire behavior injected by placeholders: OS prelude, script relpaths, private wrapper path, `-DQT_BUILD_STANDALONE_TESTS=ON`, `-DQT_STANDALONE_TEST_PATH=...`.
- **Dependencies**: Generated helper scripts/paths and qt-cmake-private entrypoint.
- **Integration role**: Thin generated glue to route standalone test invocations through Qt’s private CMake machinery.
- **Risks**: Highly template-dependent; hard to reason without expanded output; argument escaping correctness hinges on generator.
- **Study notes**: Treat as composition stub rather than logic-bearing source.

### `sources/desktop/qtbase/bin/qt-cmake.bat.in`
- **Purpose**: Windows front-end for invoking CMake with Qt toolchain preconfigured.
- **Important symbols/config**: `CMAKE_TOOLCHAIN_FILE` set to generated `qt.toolchain.cmake`; `@CMAKE_COMMAND@` fallback; `@__qt_cmake_extra@` injection.
- **Dependencies**: CMake; generated toolchain file path under Qt config dir.
- **Integration role**: Primary user command to configure projects against a Qt installation.
- **Risks**: Global env var `CMAKE_TOOLCHAIN_FILE` set in process scope (safe under `setlocal`), but wrong path generation breaks all downstream config.
- **Study notes**: Mirrors Unix script semantics but with batch env mechanics.

### `sources/desktop/qtbase/bin/qt-cmake.in`
- **Purpose**: POSIX `qt-cmake` wrapper that exports Qt toolchain and executes CMake.
- **Important symbols/config**: `toolchain_path` from script dir + generated relative path; `@extra_qt_cmake_code@` extension hook; `@__qt_cmake_extra@`.
- **Dependencies**: CMake, `qt.toolchain.cmake`, optional injected extra code.
- **Integration role**: Canonical Unix entrypoint for Qt-aware CMake invocations.
- **Risks**: Any injected `@extra_qt_cmake_code@` can alter behavior significantly; fallback to bare `cmake` may pick incompatible version on PATH.
- **Study notes**: Uses `"$@"` correctly for arg preservation (contrast with wrapper using `$*`).

### `sources/desktop/qtbase/bin/qt-configure-module.bat.in`
- **Purpose**: Windows module configuration driver for Qt modules, including `-redo` flow and persisted argument files.
- **Important symbols/config**: `config.opt`, `config.opt.in`, `config.redo.in`, `config.redo.last`; sidecar template file `@side_car_file_name@`; CMake scripts `QtWriteArgsFile.cmake` and `QtProcessConfigureArgs.cmake`; `-DFRESH_REQUESTED=TRUE` on redo.
- **Dependencies**: `qt-cmake-private.bat`; generated CMake script dirs (`@__relative_path_to_cmake_scripts_dir@`, global config relpath); module source must contain `CMakeLists.txt`.
- **Integration role**: Converts CLI options into stable config files, then delegates normalized processing to CMake scripts/private wrapper.
- **Risks**: Complex batch parsing (`shift`, delayed expansion, quoting) is fragile; redo path depends on preexisting `config.opt`; argument escaping edge cases can corrupt opt files.
- **Study notes**: Comments document subtle Windows redirection pitfalls; this file is key for understanding Qt’s configure reproducibility on Windows.

### `sources/desktop/qtbase/bin/qt-configure-module.in`
- **Purpose**: POSIX equivalent of module configure driver with persistent opt/redo files.
- **Important symbols/config**: `set -eu`; `determineOptFilePath` parses `-redo|--redo`; files `config.opt`, `config.opt.in`, `config.redo.in`, `config.redo.last`; private tool path `../@INSTALL_LIBEXECDIR@/qt-cmake-private`.
- **Dependencies**: `qt-cmake-private`; CMake scripts `QtWriteArgsFile.cmake` and `QtProcessConfigureArgs.cmake`; valid module `CMakeLists.txt`.
- **Integration role**: Central Unix path for module configuration state management and reconfiguration replay.
- **Risks**: Uses backticks and `for arg in \`cat $optfile\`` (word-splitting/quoting fragility); custom `IFS` handling suggests sensitivity to whitespace; redo rewriting may still be brittle with complex args.
- **Study notes**: Shares architecture with `.bat` version but shell implementation has classic quoting hazards worth targeted testing.

