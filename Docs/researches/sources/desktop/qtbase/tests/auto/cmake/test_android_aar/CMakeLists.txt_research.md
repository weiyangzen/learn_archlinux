# Research: sources/desktop/qtbase/tests/auto/cmake/test_android_aar/CMakeLists.txt

Source group: `group-014944-43d8cb996fd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/test_android_aar/CMakeLists.txt`

### Purpose
Defines a Qt/CMake auto-test project that builds an Android AAR from a minimal executable, then validates required AAR contents (ABI-specific `.so` files plus key ABI-independent artifacts).

### Important symbols and configuration
- `project(test_android_aar)`, `cmake_minimum_required(VERSION 3.16)`: basic project setup.
- `find_package(Qt6 COMPONENTS Core Gui REQUIRED)`: hard requirement on Qt Core/Gui.
- `qt6_add_executable(test_aar main.cpp)`: creates target to package.
- `QT_ANDROID_BUILD_DIR` target property:
  - Retrieved with `get_target_property(...)`.
  - Fatal error if unset, ensuring Android packaging path exists.
- `QT_ANDROID_ABIS`:
  - Iterated to construct expected per-ABI file list:
    - `libQt6Core_${abi}.so`
    - `libQt6Gui_${abi}.so`
    - `libplugins_platforms_qtforandroid_${abi}.so`
    - `libtest_aar_${abi}.so`
- ABI-independent expected files:
  - `libs/Qt6Android.jar`
  - `res/xml/qtprovider_paths.xml`
  - `AndroidManifest.xml`
- Verification pattern/count:
  - `list(JOIN ... "|" grep_pattern)`
  - `list(LENGTH ... expected_file_count)`

### Dependencies
- Build-time: CMake, Qt6 Core/Gui, Qt Android CMake machinery (`qt6_add_executable`, `aar` target).
- Verification-time external tools: `bash`, `zipinfo`, `grep` (with `-Ecx`, `-xq`).

### Integration role
Acts as a packaging regression check in Qt’s CMake Android test suite:
- Ensures produced `test_aar.aar` contains expected native libs for all configured ABIs.
- Confirms presence of core Android/Qt packaging assets.
- Hooked via `verify_aar` custom target with `add_dependencies(verify_aar aar)` to force package creation first.

### Risks / fragility
- Environment/tool availability risk: assumes `zipinfo`, `bash`, and GNU-compatible `grep` are present.
- Regex sensitivity: `grep_pattern` is an alternation string; unexpected special chars in paths could affect matching logic.
- Strict count-based validation can fail if packaging layout changes (even valid additions/removals).
- Depends on `QT_ANDROID_ABIS` correctness; empty/misconfigured ABI list weakens coverage.
- Assumes target name/output path conventions (`${target_build_dir}/test_aar.aar`).

### Study notes
- This test validates **presence of specific files**, not runtime behavior or file contents.
- Good example of combining CMake list processing with shell-based artifact introspection.
- `verify_aar` is intentionally separate from compile/link steps, focusing on post-package structure validation.

---

## `sources/desktop/qtbase/tests/auto/cmake/test_android_aar/main.cpp`

### Purpose
Minimal entry point so the target can be built/packaged into an Android AAR for structural verification.

### Important symbols and configuration
- `int main(int, char *[]) { return 0; }`: no Qt API usage, no side effects.

### Dependencies
- Source itself has no includes/dependencies.
- Target-level linkage is defined in CMake (`Qt::Core`, `Qt::Gui`), which drives expected packaged libs.

### Integration role
Provides the smallest possible executable payload for the packaging test; enables verification of Qt Android AAR assembly rather than app logic.

### Risks / fragility
- Very low code-level risk.
- Test value relies almost entirely on CMake packaging/verification logic, not this source file.

### Study notes
- Deliberately trivial to isolate packaging mechanics from application behavior.
- Helps ensure failures point to AAR generation/content, not runtime/source complexity.

