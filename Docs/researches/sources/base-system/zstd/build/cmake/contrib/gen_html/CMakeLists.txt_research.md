# Research: sources/base-system/zstd/build/cmake/contrib/gen_html/CMakeLists.txt

Source group: `group-009538-e929112989b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/build/cmake/contrib/gen_html/CMakeLists.txt`

### Purpose
Defines a small CMake subproject (`gen_html`) that builds a helper executable and uses it to generate `zstd_manual.html` from `lib/zstd.h` during the build, then installs the generated HTML into the docs install directory.

### Important symbols / configuration
- `project(gen_html)`: creates an isolated CMake project scope for this tool.
- `include(GetZstdLibraryVersion)`: imports macro/function used to parse zstd version from headers.
- Path variables:
  - `LIBRARY_DIR = ${ZSTD_SOURCE_DIR}/lib`
  - `PROGRAMS_DIR = ${ZSTD_SOURCE_DIR}/programs`
  - `GENHTML_DIR = ${ZSTD_SOURCE_DIR}/contrib/gen_html`
  - `GENHTML_BINARY = ${PROJECT_BINARY_DIR}/gen_html${CMAKE_EXECUTABLE_SUFFIX}`
- `include_directories(...)`: adds include paths required by `gen_html.cpp`.
- `add_executable(gen_html ...)`: builds generator binary.
- `GetZstdLibraryVersion(${LIBRARY_DIR}/zstd.h VMAJOR VMINOR VRELEASE)`: extracts version triplet.
- `set(LIBVERSION "...")`: passes version string into generation command.
- `add_custom_target(zstd_manual.html ALL ...)`:
  - Always participates in default build (`ALL`).
  - Runs generator with args: version, source header path, output HTML path.
  - `DEPENDS gen_html` ensures binary is built first.
- `install(FILES ... DESTINATION "${CMAKE_INSTALL_DOCDIR}")`: installs generated manual.

### Dependencies
- Internal CMake module: `GetZstdLibraryVersion`.
- Source inputs: `contrib/gen_html/gen_html.cpp`, `lib/zstd.h`.
- Build variables expected from parent context: `ZSTD_SOURCE_DIR`, `CMAKE_INSTALL_DOCDIR`.
- Toolchain dependency: C++ compiler for building `gen_html`.

### Integration role
Acts as documentation-generation glue in zstd’s CMake build:
- Converts API/header metadata into distributable HTML manual.
- Keeps manual aligned with current header version via parsed `LIBVERSION`.
- Hooks doc artifact into both `build` (via `ALL`) and `install`.

### Risks / caveats
- Uses `add_custom_target` (no explicit `OUTPUT`), so incremental rebuild behavior may be less precise than `add_custom_command(OUTPUT ...)`.
- Assumes `ZSTD_SOURCE_DIR` is correctly defined by parent build; misconfiguration breaks path resolution.
- Manual generation depends on behavior of `gen_html.cpp`; failures surface at build time, potentially affecting all-default builds due to `ALL`.
- Global `include_directories(...)` may increase coupling/noise versus target-scoped include dirs.

### Study notes
- Compare with other zstd build systems (e.g., Makefile/Ninja paths) to see if manual generation is consistent across toolchains.
- Inspect `GetZstdLibraryVersion.cmake` and `gen_html.cpp` for exact version parsing and HTML emission logic.
- If refactoring, consider target-based includes and `add_custom_command` with declared outputs for cleaner dependency tracking.

