# Research: sources/desktop/kwin/examples/quick-script/CMakeLists.txt

Source group: `group-010943-ea149a924ae2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/examples/quick-script/.gitignore`

### Purpose
Keeps local build artifacts out of version control for this example by ignoring the `build` directory.

### Important symbols / configuration
- `build`: single ignore rule, likely matching the out-of-source CMake build dir commonly created in this folder.

### Dependencies
- No code/runtime dependency.
- Operationally depends on developers using `build/` as their local build output path.

### Integration role
- Supports clean repository hygiene for the `quick-script` example subtree.
- Prevents accidental commits of generated files from local compilation/testing.

### Risks
- Narrow scope: only `build` is ignored; other generated artifacts (if created elsewhere) are not covered.
- If someone uses a different build directory name, this file will not ignore it.

### Study notes
- This suggests the example is intended to be built locally with CMake in a conventional `build/` folder.

---

## FILE: `sources/desktop/kwin/examples/quick-script/CMakeLists.txt`

### Purpose
Defines a minimal CMake project that installs a KWin “quick script” example as a KPackage.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.20)`: baseline CMake requirement.
- `project(quick-script)`: declares project identity.
- `set(KF6_MIN_VERSION "6.0.0")`: pins minimum KDE Frameworks major version.
- `find_package(ECM ... REQUIRED NO_MODULE)`: requires Extra CMake Modules.
- `set(CMAKE_MODULE_PATH ${ECM_MODULE_PATH})`: enables ECM-provided CMake modules/macros.
- `find_package(KF6 ... COMPONENTS Package)`: requires `KF6::Package` tooling.
- `kpackage_install_package(package quick-script scripts kwin)`: installs `package/` as a KPackage of type `kwin` into the `scripts` namespace, with package id/name `quick-script`.

### Dependencies
- Build-time:
  - CMake >= 3.20
  - ECM >= 6.0.0
  - KF6 `Package` component >= 6.0.0
- Source layout dependency:
  - Expects a `package/` directory with valid KPackage metadata/content.

### Integration role
- Bridges this example into KDE’s packaging/install flow so KWin can discover/install the script package.
- Acts as an install recipe rather than a compile-heavy build target.

### Risks
- Hard requirement on KF6/ECM versions may block builds on older KDE dev environments.
- If `package/` metadata/content is invalid or incomplete, install may succeed/fail unpredictably at runtime in KWin.
- Minimal checks in this file; validation is delegated to KPackage/KWin tooling.

### Study notes
- This is a packaging-centric example: key behavior is in package content, while CMake just wires installation.
- To understand runtime behavior, the next files to inspect are likely under `package/` (especially metadata and script entry points).

