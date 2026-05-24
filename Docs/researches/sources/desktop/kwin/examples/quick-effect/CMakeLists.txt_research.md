# Research: sources/desktop/kwin/examples/quick-effect/CMakeLists.txt

Source group: `group-010939-43ab28d04e78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/examples/quick-effect/.gitignore`

- **Purpose**: Keeps local build artifacts out of version control.
- **Important symbols/config**: Single ignore entry: `build` (likely the out-of-source CMake build dir).
- **Dependencies**: None directly; convention depends on developers using a `build/` directory.
- **Integration role**: Supports clean example packaging/workflow by preventing accidental commits of generated files.
- **Risks**:
  - Only ignores `build`; other artifact directories (`cmake-build-*`, IDE temp dirs) are not covered.
- **Study notes**:
  - Minimal and intentional for an example project.
  - If build conventions vary, ignore patterns may need expansion.

### `sources/desktop/kwin/examples/quick-effect/CMakeLists.txt`

- **Purpose**: Defines build/install metadata for the `quick-effect` KWin example and installs its KPackage.
- **Important symbols/configuration**:
  - `cmake_minimum_required(VERSION 3.20)`
  - `project(quick-effect)`
  - `set(KF6_MIN_VERSION "6.0.0")`
  - `find_package(ECM ... REQUIRED NO_MODULE)` and `set(CMAKE_MODULE_PATH ${ECM_MODULE_PATH})`
  - `find_package(KF6 ... COMPONENTS Package)`
  - `kpackage_install_package(package quick-effect effects kwin)`
- **Dependencies**:
  - **ECM** (Extra CMake Modules) at KF6 min version.
  - **KF6::Package** component.
  - KPackage CMake helper function `kpackage_install_package`.
- **Integration role**:
  - Installs the `package/` directory as a KWin effect package named `quick-effect` into the `effects/kwin` package namespace.
  - This is install-oriented; no compiled target is defined here.
- **Risks**:
  - Hard requirement on KF6/ECM; build fails if environment lacks matching KDE Frameworks tooling.
  - Assumes expected `package/` directory structure exists; install step will fail or produce broken package if layout is wrong.
- **Study notes**:
  - Example is primarily a packaging/integration template for QML/scripted effect distribution.
  - Good reference for how KWin effects are deployed via KPackage rather than traditional binary targets.

