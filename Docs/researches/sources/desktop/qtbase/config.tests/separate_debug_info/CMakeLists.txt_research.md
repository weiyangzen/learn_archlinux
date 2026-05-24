# Research: sources/desktop/qtbase/config.tests/separate_debug_info/CMakeLists.txt

Source group: `group-013380-99d1a0cd1263`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/config.tests/separate_debug_info/CMakeLists.txt`

**Purpose**
- Defines a small CMake test project (`objcopytest`) to verify split debug-info workflow using `objcopy`.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`: requires modern generator-expression support and command behavior.
- `project(objcopytest LANGUAGES CXX)`: C++ test project.
- `add_executable(objcopytest main.cpp)`: builds a trivial binary.
- `add_custom_command(TARGET ... POST_BUILD ...)`: runs 3 `objcopy` steps after linking:
  1. `--only-keep-debug` to extract symbols into `objcopytest.debug`
  2. `--strip-debug` to remove debug sections from the main binary
  3. `--add-gnu-debuglink=objcopytest.debug` to attach external debug file reference
- Uses `${CMAKE_OBJCOPY}`: toolchain-provided objcopy path.
- `VERBATIM`: preserves argument escaping.

**Dependencies**
- CMake toolchain must define a working `CMAKE_OBJCOPY`.
- Build environment needs GNU-compatible `objcopy` semantics (especially `--add-gnu-debuglink`).

**Integration role**
- Part of `qtbase/config.tests`; likely used as a capability/probe test for platform/toolchain support of separate debug info handling.

**Risks / edge cases**
- Fails on toolchains without GNU-like `objcopy` options.
- Output filename `objcopytest.debug` is relative to build dir; parallel/config-specific builds may need care if reused.
- Assumes target file format supports GNU debug link notes.

**Study notes**
- This is a procedural capability test, not application logic.
- Key signal is whether post-build commands succeed, indicating split-debug support in the current build toolchain.

---

### `sources/desktop/qtbase/config.tests/separate_debug_info/main.cpp`

**Purpose**
- Minimal compile target to produce a binary for the post-build `objcopy` operations.

**Important symbols / configuration**
- `int main() {}` only; no Qt usage, no runtime behavior under test.

**Dependencies**
- Only a C++ compiler/linker; no external libraries.

**Integration role**
- Serves as test payload for `CMakeLists.txt`’s debug-info extraction/stripping/debuglink sequence.

**Risks / edge cases**
- No functional risks in source itself; all meaningful failures come from toolchain/post-build steps.

**Study notes**
- Keep intentionally trivial so test outcome isolates debug-info tooling support rather than program complexity.

