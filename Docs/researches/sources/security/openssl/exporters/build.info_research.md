# Research: sources/security/openssl/exporters/build.info

Source group: `group-027008-bfebc28943b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/exporters/build.info`

### Purpose
Defines OpenSSL build-generation rules for export/install metadata artifacts, specifically:
- CMake package config files (`OpenSSLConfig.cmake`, `OpenSSLConfigVersion.cmake`)
- pkg-config files (`libcrypto.pc`, `libssl.pc`, `openssl.pc`)
- Shared install-variable source (`../installdata.pm`)

This is build-system metadata, not runtime code.

### Important symbols / configuration
- `GENERATE[...]` entries map output files to template inputs and exporter types:
  - `{exporter=cmake}` for CMake config templates.
  - `{exporter=pkg-config}` for `.pc` templates.
- `DEPEND[...]` entries express generation ordering and invalidation dependencies.
- `DEPEND[""]=...` appears to register top-level/default targets that must be built.
- `GENERATE[../installdata.pm]=../util/mkinstallvars.pl ...` invokes install-variable generation with key install/build vars:
  - `PREFIX=$(INSTALLTOP)`, `LIBDIR=$(LIBDIR)`, `libdir=$(libdir)`, `INCLUDEDIR=include`
  - `MODULESDIR`, `PKGCONFIGDIR`, `CMAKECONFIGDIR`
  - `LDLIBS=$(LIB_EX_LIBS)`, `VERSION=$(VERSION)`

### Dependencies
- Direct template dependencies:
  - `cmake/OpenSSLConfig.cmake.in`
  - `cmake/OpenSSLConfigVersion.cmake.in`
  - `pkg-config/libcrypto.pc.in`
  - `pkg-config/libssl.pc.in`
  - `pkg-config/openssl.pc.in`
- Shared config dependency:
  - `../installdata.pm` is required by all generated install/export files.
- Chained deps:
  - `OpenSSLConfigVersion.cmake` depends on `OpenSSLConfig.cmake`.
  - `openssl.pc` depends on `libcrypto.pc` and `libssl.pc`.

### Integration role
Acts as the bridge between OpenSSL’s internal build variables and downstream consumer tooling:
- CMake consumers via `find_package(OpenSSL)` config files.
- pkg-config consumers via `.pc` metadata.
- Ensures generated metadata reflects current install prefix, library paths, module dirs, and version.

### Risks
- Mis-set path variables (`INSTALLTOP`, `LIBDIR`, `libdir`, `PKGCONFIGDIR`, `CMAKECONFIGDIR`) can produce broken downstream discovery/linking.
- Divergence between templates and actual install layout can cause subtle integration failures.
- Ordering errors would affect correctness (e.g., version/config or umbrella `openssl.pc` generation), though explicit `DEPEND` lines mitigate this.

### Study notes
- To understand final exported metadata behavior, inspect the `.in` templates referenced here.
- `../util/mkinstallvars.pl` is central: it defines what values propagate into both CMake and pkg-config outputs.
- Useful focal point when debugging “OpenSSL not found” issues in downstream builds.

