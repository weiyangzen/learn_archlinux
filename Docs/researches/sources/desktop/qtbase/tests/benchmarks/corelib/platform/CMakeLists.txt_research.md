# Research: sources/desktop/qtbase/tests/benchmarks/corelib/platform/CMakeLists.txt

Source group: `group-016904-b2f11e0fc799`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/platform/CMakeLists.txt`

**Purpose**
- Defines platform-specific benchmark test inclusion for Qt CoreLib platform benchmarks.
- Currently only wires in Android-specific benchmark content.

**Important symbols / configuration**
- `if(ANDROID) ... endif()`: CMake platform gate; only active when configuring for Android toolchains.
- `add_subdirectory(androiditemmodel)`: Includes the `androiditemmodel` benchmark subproject when the gate is true.

**Dependencies**
- Relies on CMake’s `ANDROID` variable being correctly set by the build environment/toolchain.
- Depends on existence and validity of the `androiditemmodel` subdirectory (its own `CMakeLists.txt`, targets, sources).

**Integration role**
- Acts as a thin dispatcher in the benchmark tree: keeps non-Android builds from pulling Android-only benchmark code.
- Helps maintain platform isolation in `qtbase` benchmark configuration.

**Risks**
- If `ANDROID` is unexpectedly unset/misdetected, Android benchmarks will silently be skipped.
- If `androiditemmodel` is missing or broken, Android benchmark configuration fails at configure time.
- Minimal file means no fallback behavior or diagnostics for skipped platform content.

**Study notes**
- Trace upward CMake hierarchy to see where this directory is included and how benchmark targets are aggregated.
- Inspect `androiditemmodel/CMakeLists.txt` to understand actual benchmark targets, Qt module links, and test registration.
- Verify CI/build presets to confirm Android configurations exercise this path.

