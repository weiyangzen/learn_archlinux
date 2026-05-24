# Research: sources/desktop/qtbase/cmake/platforms/Platform/Integrity.cmake

Source group: `group-013359-32c65513af5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/cmake/platforms/Platform/Integrity.cmake`

### Purpose
Provides a temporary custom CMake platform module for **INTEGRITY** so Qt’s build logic sees the target as UNIX-like during configuration.

### Important symbols / configuration
- `set(UNIX 1)`
  - Forces CMake variable `UNIX` to true.
  - Comment explains this is required because `UNIX` gets cleared after toolchain loading in this path.
- File comments indicate this is a compatibility shim intended for removal once upstream CMake includes proper INTEGRITY platform support in Qt’s minimum supported CMake version.

### Dependencies
- Implicit dependency on CMake platform-module loading behavior (`Platform/<name>.cmake` mechanics).
- Tied to Qt’s toolchain/platform detection flow in `qtbase` CMake setup.
- Depends on build using the `Integrity` platform identifier so this file is selected.

### Integration role
- Early platform normalization point: ensures downstream Qt/CMake checks guarded by `if(UNIX)` behave correctly on INTEGRITY.
- Prevents misclassification of platform capabilities/features that rely on `UNIX` in later modules.

### Risks
- Global `UNIX` override may mask edge cases where INTEGRITY differs from standard UNIX expectations.
- As a local workaround, it can drift from upstream CMake behavior over time.
- Removal timing risk: deleting too early (before minimum CMake has native support) can break platform detection.

### Study notes
- Verify where Qt consumes `UNIX` in `qtbase` to understand exact behavioral impact.
- Track Qt’s minimum required CMake version and upstream CMake INTEGRITY platform support to know deprecation point.
- Confirm whether any INTEGRITY-specific non-UNIX quirks require additional guards beyond this boolean.

