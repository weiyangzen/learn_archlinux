# Research: sources/security/openssl/exporters/cmake/OpenSSLConfigVersion.cmake.in

Source group: `group-027009-fd17604c5271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/exporters/cmake/OpenSSLConfig.cmake.in`

**Purpose**
- Template for generated `OpenSSLConfig.cmake` used by CMake `find_package(OpenSSL CONFIG ...)`.
- Exports imported targets (`OpenSSL::Crypto`, `OpenSSL::SSL`, optionally `OpenSSL::applink`) plus compatibility variables expected by `FindOpenSSL.cmake`.

**Important symbols / configuration**
- Perl-templated preamble computes library filename metadata (`%lib_info`) for static/shared/import libs from OpenSSL platform config.
- Duplicate-target guard:
- `_ossl_expected_targets`, `_ossl_defined_targets`, `_ossl_undefined_targets`.
- Returns early if all targets already exist; hard-fails on partial predefinition mismatch.
- Prefix/path resolution:
- `_ossl_prefix` derived from `CMAKE_CURRENT_LIST_FILE`, then walked upward relative to install layout.
- `unixify(...)` helper normalizes path style for CMake.
- Static/shared selection:
- `_ossl_use_static_libs` default depends on build (`$disabled{shared}`), override via `OPENSSL_USE_STATIC_LIBS`.
- If caller requires shared but package only has static, file returns without defining targets.
- Exported compatibility variables:
- `OPENSSL_VERSION*`, `OPENSSL_FOUND`.
- `OPENSSL_LIBRARY_DIR`, `OPENSSL_INCLUDE_DIR`, `OPENSSL_MODULES_DIR`, `OPENSSL_RUNTIME_DIR`, `OPENSSL_PROGRAM`.
- `OPENSSL_CRYPTO_LIBRARY`, `OPENSSL_SSL_LIBRARY`, `OPENSSL_LIBRARIES`, etc.
- Target wiring:
- `add_library(... IMPORTED)` for crypto/ssl with `IMPORTED_LOCATION` and optional `IMPORTED_IMPLIB`.
- `INTERFACE_LINK_LIBRARIES` set from generated dependency lists.
- `INTERFACE_INCLUDE_DIRECTORIES` set for both core targets.
- Optional `OpenSSL::applink` INTERFACE target with `INTERFACE_SOURCES`.

**Dependencies**
- Build-time template inputs from OpenSSL perl config (`platform`, `%config`, `%disabled`, `%unified_info`, install-data vars).
- Runtime dependency on CMake target/import semantics and caller variable `OPENSSL_USE_STATIC_LIBS`.
- Link dependency propagation uses generated `LDLIBS`/`@LDLIBS`.

**Integration role**
- Core bridge between OpenSSL install artifacts and downstream CMake consumers.
- Preserves modern target-based consumption while also backfilling legacy `FindOpenSSL` variables for compatibility.

**Risks / edge cases**
- Mixed preexisting target state triggers `FATAL_ERROR` (integration conflict with other OpenSSL discovery paths).
- Static/shared mismatch can silently `return()` and defer to another package config, which may confuse debugging.
- Correctness depends heavily on generated install layout and platform-specific library naming.
- Shared-library dependency assumptions differ by branch (`shared_import` present vs absent), potentially affecting transitive linking on some platforms.

**Study notes**
- This file is dual-layered: Perl-generation logic + emitted CMake logic; both layers must be read to reason about behavior.
- The compatibility variable set mirrors expectations from CMake’s `FindOpenSSL`, useful when auditing downstream build scripts.

---

### `sources/security/openssl/exporters/cmake/OpenSSLConfigVersion.cmake.in`

**Purpose**
- Template for generated CMake package version check file used during `find_package(OpenSSL <version>)`.

**Important symbols / configuration**
- `PACKAGE_VERSION` set to OpenSSL build version.
- Decision variables set per CMake package version protocol:
- `PACKAGE_VERSION_COMPATIBLE`
- `PACKAGE_VERSION_UNSUITABLE`
- `PACKAGE_VERSION_EXACT`
- Logic:
- No requested version => compatible.
- Requested major lower than package major, or requested version greater than package version => unsuitable.
- Otherwise compatible; mark exact only on equality.

**Dependencies**
- Uses CMake’s standard `PACKAGE_FIND_VERSION*` variables.
- Build-time templating inserts OpenSSL version literals from `%config`.

**Integration role**
- Enables CMake’s version-gated package resolution for exported OpenSSL config package.

**Risks / edge cases**
- Compatibility policy is intentionally simple and tied to major/version comparisons in this script; consumers expecting stricter ABI-policy checks won’t get them here.
- Behavior is entirely version-string/template driven; incorrect configured version propagates directly into package resolution decisions.

**Study notes**
- Keep aligned with any project-wide versioning/ABI guarantees; this file is where CMake package acceptance policy is concretely enforced.

