# Research: sources/base-system/util-linux/libuuid/Makemodule.am

Source group: `group-009271-536bc31f39c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/libuuid/COPYING`

- **Purpose**: Declares `libuuid` licensing terms.
- **Important symbols/configuration**: States Modified BSD License and points to canonical text at `../Documentation/licenses/COPYING.BSD-3-Clause`.
- **Dependencies**: Documentation tree must include the referenced BSD-3-Clause license file.
- **Integration role**: Included in source distribution (`EXTRA_DIST` in Automake) to satisfy license distribution/compliance.
- **Risks**: If the referenced license file path changes or is missing in release artifacts, compliance evidence becomes weaker.
- **Study notes**: This file is a pointer, not full legal text; compliance checks should verify both this file and the target license file are shipped.

### FILE: `sources/base-system/util-linux/libuuid/Makemodule.am`

- **Purpose**: Automake module glue for building/installing `libuuid` components when enabled.
- **Important symbols/configuration**:
  - Guard: `if BUILD_LIBUUID`
  - Includes submodules: `libuuid/man/Makemodule.am`, `libuuid/src/Makemodule.am`
  - Install/distribution entries: `pkgconfig_DATA += libuuid/uuid.pc`, `PATHFILES += libuuid/uuid.pc`, `EXTRA_DIST += libuuid/COPYING`
- **Dependencies**: Requires `BUILD_LIBUUID` configure-time flag and referenced submodule make fragments/files.
- **Integration role**: Connects manpages, source build rules, pkg-config metadata, and license file into the top-level Automake build/distribution flow.
- **Risks**: Divergence from Meson configuration can cause mismatched install artifacts between build systems.
- **Study notes**: Compare outputs with `meson.build` to ensure parity (headers, `.pc`, manpages, license distribution).

### FILE: `sources/base-system/util-linux/libuuid/meson.build`

- **Purpose**: Meson build definition for the `uuid` shared library, headers, pkg-config metadata, and dependency exposure.
- **Important symbols/configuration**:
  - Source grouping: `lib_uuid_sources` includes core UUID ops (`gen_uuid.c`, `parse.c`, `uuid_time.c`, etc.).
  - Include dirs: `dir_libuuid = include_directories('src')`.
  - Symbol versioning: `libuuid_sym = 'src/libuuid.sym'` + conditional linker flag `-Wl,--version-script=...`.
  - Library target: `lib_uuid = library('uuid', ..., randutils_c, md5_c, sha1_c, ...)`.
  - Build toggle: controlled by `build_libuuid`; install and dependency behavior gated on it.
  - Dependency export: `uuid_dep = declare_dependency(...)`; `meson.override_dependency('uuid', uuid_dep)` for Meson >= 0.54.
  - Packaging: `pkgconfig.generate(...)`, `install_headers('src/uuid.h', subdir: 'uuid')`.
  - Test-related set: `test_uuid_time_sources` reuses UUID generation/time-related implementation pieces.
- **Dependencies**:
  - Internal shared sources/vars from parent build (`list_h`, `randutils_c`, `md5_c`, `sha1_c`, `dir_include`, `socket_libs`, `thread_libs`, `libuuid_version`, `pc_version`).
  - Toolchain capability check via `cc.has_link_argument(...)`.
- **Integration role**: Primary Meson integration point exposing `libuuid` both as installable system library and as Meson dependency (`dependency('uuid')` override path).
- **Risks**:
  - Conditional version-script support can alter exported ABI surface across toolchains.
  - Hidden coupling to externally defined variables/macros may break if top-level Meson refactors.
  - Automake/Meson drift risk if file lists or install behavior are changed in only one build system.
- **Study notes**: Track ABI/export rules in `src/libuuid.sym`; verify consistent behavior across Linux distros/linkers and ensure pkg-config/header install paths match legacy consumers.

### FILE: `sources/base-system/util-linux/libuuid/uuid.pc.in`

- **Purpose**: Template for generating `uuid.pc` pkg-config metadata.
- **Important symbols/configuration**:
  - Path vars: `prefix`, `exec_prefix`, `libdir`, `includedir`.
  - Public compile flag: `Cflags: -I${includedir}/uuid`
  - Link interface: `Libs: -L${libdir} -luuid`
  - Private link deps: `Libs.private: @SOCKET_LIBS@ @PTHREAD_LIBS@`
  - Version token: `@LIBUUID_VERSION@`
- **Dependencies**: Substitution variables supplied by build system/configure step.
- **Integration role**: Standard discovery interface for downstream builds using pkg-config; communicates include path, linker flags, and static-link extras.
- **Risks**:
  - Incorrect `libdir` substitution (`@usrlib_execdir@`) can break nonstandard install layouts.
  - Missing/incorrect private libs can cause static link failures even when shared linking works.
- **Study notes**: Validate generated `.pc` in staged install (`pkg-config --cflags --libs uuid`) for both shared and static linking scenarios.

