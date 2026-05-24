# Research: sources/base-system/zstd/build/cmake/programs/CMakeLists.txt

Source group: `group-009541-03c8d2c1424c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/build/cmake/programs/.gitignore`

- Purpose: Keeps build-generated CLI artifacts out of version control for the CMake `programs` build directory.
- Important symbols/configuration: Ignored names are `zstd`, `zstd-frugal`, `unzstd`, `zstdcat`; comment indicates these are “produced by make”.
- Dependencies: Implicitly tied to build outputs from Make/CMake workflows in this directory.
- Integration role: Prevents accidental commits of locally built binaries/symlink outputs while allowing source/manpage scripts to remain tracked.
- Risks: List appears Linux/Unix-centric and minimal; other generated names (for example `zstdmt` from CMake symlink target) are not listed here, so ignore coverage may be incomplete depending on workflow.
- Study notes: Compare with top-level and other build-dir `.gitignore` files to see if generated artifacts are intentionally split by build system.

## FILE: `sources/base-system/zstd/build/cmake/programs/CMakeLists.txt`

- Purpose: Defines how zstd command-line programs are built and installed via CMake, including optional format support and platform-specific behavior.
- Important symbols/configuration:
  - Paths/includes: `LIBRARY_DIR`, `PROGRAMS_DIR`, optional `PROGRAMS_LEGACY_DIR`; `include_directories(...)` wires program and library headers.
  - Link target switch: `ZSTD_PROGRAMS_LINK_SHARED` selects `libzstd_shared` vs `libzstd_static` via `PROGRAMS_ZSTD_LINK_TARGET`.
  - Source selection: `file(GLOB ZSTD_PROGRAM_SRCS "${PROGRAMS_DIR}/*.c")`; adds `pool.c`/`threading.c` for `MSVC` + shared-link case.
  - Main executable: `add_executable(zstd ...)`, installs to `${CMAKE_INSTALL_BINDIR}`.
  - Unix symlink/tooling targets: creates `zstdcat`, `unzstd`, optional `zstdmt` symlinks; installs helper scripts `zstdgrep`, `zstdless`.
  - Manpages: copies `zstd.1`, `zstdgrep.1`, `zstdless.1`; symlink manpages for `zstdcat.1`/`unzstd.1`; installs to `MAN_INSTALL_DIR` or `${CMAKE_INSTALL_MANDIR}/man1`.
  - Extra binary: `zstd-frugal` built on `UNIX` with compile defs `ZSTD_NOBENCH;ZSTD_NODICT;ZSTD_NOTRACE`.
  - Feature options: `ZSTD_MULTITHREAD_SUPPORT`, `ZSTD_ZLIB_SUPPORT`, `ZSTD_LZMA_SUPPORT`, `ZSTD_LZ4_SUPPORT`.
  - Feature compile defs:
    - MT: `ZSTD_MULTITHREAD`
    - zlib: `ZSTD_GZCOMPRESS;ZSTD_GZDECOMPRESS`
    - lzma: `ZSTD_LZMACOMPRESS;ZSTD_LZMADECOMPRESS`
    - lz4: `ZSTD_LZ4COMPRESS;ZSTD_LZ4DECOMPRESS`
- Dependencies:
  - Internal: `libzstd_static`/`libzstd_shared`, program sources under `programs/`, common library sources for MSVC case.
  - Platform/system: `rt` on Solaris/SunOS, `THREADS_LIBS` on Unix when multithread enabled.
  - External optional libs: `ZLIB`, `LibLZMA`, `LibLZ4` via `find_package(... REQUIRED)`.
- Integration role: This is the program-layer build entry for zstd CLI packaging; it bridges core library targets to user-facing executables, symlink aliases, scripts, and manpage install layout.
- Risks:
  - `file(GLOB ...)` can hide source-list changes from reviewers and may require reconfigure to pick up new files.
  - Custom symlink targets assume Unix semantics; portability depends on `cmake -E create_symlink` behavior and filesystem support.
  - `find_package(... REQUIRED)` plus extra `if (..._FOUND)` checks are redundant; failure behavior may vary by CMake module quality.
  - `THREADS_LIBS` assumes upstream thread discovery/definition is already correct; missing setup breaks MT link stage.
- Study notes:
  - Trace where `ZSTD_*_SUPPORT`, `THREADS_LIBS`, `ZSTD_SOURCE_DIR`, and library targets are defined upstream to understand full build matrix.
  - Compare this CMake flow with zstd’s Makefile/other build systems for feature parity (especially optional codecs and alias binaries).

