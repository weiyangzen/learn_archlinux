# Research: sources/base-system/zstd/build/cmake/lib/cmake_uninstall.cmake.in

Source group: `group-009540-2ec4e4872043`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/build/cmake/lib/.gitignore`
- **Purpose**: Keeps generated pkg-config output (`libzstd.pc`) out of version control for this CMake lib build directory.
- **Important symbols/config**: Single ignored artifact: `libzstd.pc`.
- **Dependencies**: Tied to `configure_file(... libzstd.pc ...)` in this directory’s `CMakeLists.txt`.
- **Integration role**: Prevents build-time metadata from polluting git diffs/commits.
- **Risks**: If more generated files appear and are not ignored, repository noise can grow.
- **Study notes**: Confirms this directory expects in-tree generation of pkg-config metadata.

### `sources/base-system/zstd/build/cmake/lib/CMakeLists.txt`
- **Purpose**: Defines how `libzstd` is built, configured, named, linked, installed, and optionally uninstalled across static/shared targets and platform variants.
- **Important symbols/configuration**:
  - Build toggles: `ZSTD_BUILD_STATIC`, `ZSTD_BUILD_SHARED`, `ZSTD_BUILD_COMPRESSION`, `ZSTD_BUILD_DECOMPRESSION`, `ZSTD_BUILD_DICTBUILDER`, `ZSTD_BUILD_DEPRECATED`.
  - Visibility/export knobs (cache vars): `ZSTDLIB_VISIBLE`, `ZSTDERRORLIB_VISIBLE`, `ZDICTLIB_VISIBLE`, `ZSTDLIB_STATIC_API`, `ZDICTLIB_STATIC_API`.
  - Source selection via `file(GLOB ...)` for modules and headers; optional legacy sources under `ZSTD_LEGACY_SUPPORT`.
  - ASM path: enables `huf_decompress_amd64.S` only on matching x86_64-like processors with `ZSTD_HAS_NOEXECSTACK`; otherwise defines `ZSTD_DISABLE_ASM`.
  - Target structure: concrete libs `libzstd_shared` / `libzstd_static`; interface alias target `libzstd` selected via `BUILD_SHARED_LIBS` fallback when both enabled.
  - Threading path: `ZSTD_MULTITHREAD_SUPPORT` adds `ZSTD_MULTITHREAD` and links `${THREADS_LIBS}` on UNIX.
  - Platform details: MSVC resource file (`libzstd-dll.rc`), MSVC compile defs, static name conflict avoidance (`zstd_static`).
  - Packaging/install: generates and installs `libzstd.pc`; installs headers, libs, frameworks; exports per-target suffix; creates `uninstall` target from template.
- **Dependencies**:
  - External/parent variables: `LIBRARY_DIR`, `ZSTD_SOURCE_DIR`, `ZSTD_FULL_VERSION`, `ZSTD_SHORT_VERSION`, `zstd_VERSION`, `zstd_VERSION_MAJOR`, `THREADS_LIBS`, `ZSTD_HAS_NOEXECSTACK`, `ZSTD_MULTITHREAD_SUPPORT`, `ZSTD_FRAMEWORK`.
  - CMake module: `JoinPaths`.
  - Toolchain/platform features: C/ASM compilers, MSVC/UNIX/macOS framework behavior.
- **Integration role**: Core build orchestration for zstd library artifacts consumed by downstream CMake projects and system package managers.
- **Risks**:
  - `file(GLOB ...)` can miss regeneration when files are added/removed unless CMake reconfigure is triggered.
  - Heavy reliance on externally-defined vars can cause silent misconfiguration if parent scope is incomplete.
  - ASM enablement conditions are narrow; wrong detection can degrade performance or break builds.
  - `BUILD_SHARED_LIBS` vs `ZSTD_BUILD_*` precedence warnings may confuse packagers.
- **Study notes**:
  - `libzstd` is an `INTERFACE` indirection target, not the compiled library itself.
  - Visibility attributes are injected through macro-generated compile definitions using GCC-style `__attribute__((visibility(...)))`.
  - Install/export loops over `_shared`, `_static`, and unsuffixed targets to support multiple packaging modes.

### `sources/base-system/zstd/build/cmake/lib/cmake_uninstall.cmake.in`
- **Purpose**: Template script used by CMake to uninstall files listed in `install_manifest.txt`.
- **Important symbols/configuration**:
  - Requires `@CMAKE_BINARY_DIR@/install_manifest.txt`.
  - Reads manifest, converts newline list to `;`, iterates each installed path.
  - Removes via `@CMAKE_COMMAND@ -E remove` (through `exec_program`), respecting `$ENV{DESTDIR}` prefix.
  - Fails hard on missing manifest or failed removal.
- **Dependencies**:
  - Generated from `configure_file` in `CMakeLists.txt`.
  - Depends on successful prior `install` step generating `install_manifest.txt`.
  - Uses legacy `exec_program` CMake command behavior.
- **Integration role**: Backs the custom `uninstall` target declared in `CMakeLists.txt`.
- **Risks**:
  - If manifest is stale/incomplete, uninstall will be partial or inaccurate.
  - Legacy `exec_program` usage is older style and may be less preferred than modern process commands.
  - Deletes exact manifest paths; unexpected `DESTDIR` usage can target unintended locations if environment is wrong.
- **Study notes**:
  - This is purely install-manifest-driven; it does not perform dependency-aware cleanup beyond listed files.

