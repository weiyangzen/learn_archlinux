# Research: sources/base-system/libarchive/build/cmake/LibarchiveCodeCoverage.cmake

Source group: `group-003601-21a3f8038da6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/build/cmake/CheckFileOffsetBits.c`
- **Purpose:** Compile-time probe to verify whether `off_t` arithmetic behaves as 64-bit file offsets.
- **Important symbols/config:** `KB/MB/GB/TB` macros cast to `off_t`; `t2[...]` uses a constant-expression identity that only resolves if large-offset math is correct.
- **Dependencies:** `<sys/types.h>` and compiler constant folding.
- **Integration role:** Used by CMake `TRY_COMPILE` in `CheckFileOffsetBits.cmake` to decide `_FILE_OFFSET_BITS`.
- **Risks/study notes:** Looks opaque; correctness depends on integer-width assumptions and could be fragile on exotic compilers/ABIs.

### `sources/base-system/libarchive/build/cmake/CheckFileOffsetBits.cmake`
- **Purpose:** Determines if `_FILE_OFFSET_BITS=64` must be defined for large-file support.
- **Important symbols/config:** Macro `CHECK_FILE_OFFSET_BITS`; cache variable `_FILE_OFFSET_BITS`; probes `__WITHOUT_FILE_OFFSET_BITS_64` and `__WITH_FILE_OFFSET_BITS_64`.
- **Dependencies:** `TRY_COMPILE`, `CMAKE_REQUIRED_DEFINITIONS`, probe source `CheckFileOffsetBits.c`.
- **Integration role:** Feeds generated `config.h` (`_FILE_OFFSET_BITS`) and platform behavior around `off_t`.
- **Risks/study notes:** Uses global cache state; stale cache can hide environment changes unless build dir is cleaned.

### `sources/base-system/libarchive/build/cmake/CheckFuncs.cmake`
- **Purpose:** Checks function availability while filtering out glibc stub implementations.
- **Important symbols/config:** Macro `CHECK_FUNCTION_EXISTS_GLIBC(_FUNC _FUNCVAR)`; stub macros `__stub_<func>` / `__stub___<func>`.
- **Dependencies:** `CheckFunctionExists`, `CONFIGURE_FILE`, template `CheckFuncs_stub.c.in`, `TRY_COMPILE`.
- **Integration role:** Produces accurate `HAVE_*` feature flags for conditional compilation.
- **Risks/study notes:** Relies on glibc-specific stub conventions; non-glibc platforms may not benefit from this extra guard.

### `sources/base-system/libarchive/build/cmake/CheckFuncs_stub.c.in`
- **Purpose:** Template source to detect whether a function symbol is a glibc stub macro.
- **Important symbols/config:** `CHECK_STUB_FUNC_1`, `CHECK_STUB_FUNC_2`; intentional invalid token `this system have stub` to force compile failure in non-stub case.
- **Dependencies:** C preprocessor substitution from CMake.
- **Integration role:** `CheckFuncs.cmake` compiles this generated file to classify stub vs real implementation.
- **Risks/study notes:** The deliberate syntax error is intentional but non-obvious; maintainers can mistake it for accidental breakage.

### `sources/base-system/libarchive/build/cmake/CheckHeaderDirent.cmake`
- **Purpose:** Finds a usable header that defines `DIR *`.
- **Important symbols/config:** Macro `CHECK_HEADER_DIRENT`; probes `dirent.h`, fallback chain `sys/ndir.h`, `ndir.h`, `sys/dir.h`.
- **Dependencies:** `CheckTypeExists` macro.
- **Integration role:** Sets `HAVE_DIRENT_H` / related fallback flags used for directory traversal portability.
- **Risks/study notes:** Legacy fallback headers mainly matter for older Unix variants; modern systems usually stop at `dirent.h`.

### `sources/base-system/libarchive/build/cmake/CheckTypeExists.cmake`
- **Purpose:** Generic compile-test for type existence in specified headers.
- **Important symbols/config:** Macro `CHECK_TYPE_EXISTS(TYPE HEADER RESULT)`; generated source instantiates `static TYPE tmp`.
- **Dependencies:** `CheckCSourceCompiles`.
- **Integration role:** Backbone for many type/header capability checks in configure step.
- **Risks/study notes:** Multi-header input is supported; failures can come from header ordering or required feature macros, not just missing type.

### `sources/base-system/libarchive/build/cmake/CreatePkgConfigFile.cmake`
- **Purpose:** Generates and installs `libarchive.pc` in CMake builds.
- **Important symbols/config:** Sets `prefix/exec_prefix/libdir/includedir`; aggregates `LIBS` from `ADDITIONAL_LIBS` and `PC_LIBXML_STATIC_LDFLAGS`.
- **Dependencies:** `CONFIGURE_FILE`, install rule gated by `ENABLE_INSTALL`.
- **Integration role:** Ensures downstream `pkg-config` consumers get link/include metadata.
- **Risks/study notes:** Comment already notes possible static link-order issues in `Libs.private`; can affect some toolchains.

### `sources/base-system/libarchive/build/cmake/FindLIBGCC.cmake`
- **Purpose:** Custom finder for `libgcc`.
- **Important symbols/config:** `LIBGCC_LIBRARY`, `LIBGCC_FOUND`, `LIBGCC_LIBRARIES`, `HAVE_LIBGCC`.
- **Dependencies:** `FIND_LIBRARY`, `FindPackageHandleStandardArgs`.
- **Integration role:** Enables optional linkage/path decisions where `libgcc` presence matters.
- **Risks/study notes:** Modern compilers may not require explicit `-lgcc`; module is conservative/compatibility-oriented.

### `sources/base-system/libarchive/build/cmake/FindMbedTLS.cmake`
- **Purpose:** Locates MbedTLS components (`mbedtls`, `mbedx509`, `mbedcrypto`).
- **Important symbols/config:** `MBEDTLS_INCLUDE_DIRS`, `MBEDTLS_LIBRARY`, `MBEDX509_LIBRARY`, `MBEDCRYPTO_LIBRARY`, `MBEDTLS_LIBRARIES`.
- **Dependencies:** `find_path`, `find_library`, `FindPackageHandleStandardArgs`.
- **Integration role:** Enables MbedTLS-backed crypto/hashing paths in libarchive.
- **Risks/study notes:** Requires all three libs for `MbedTLS_FOUND`; partial installs will fail detection.

### `sources/base-system/libarchive/build/cmake/FindNettle.cmake`
- **Purpose:** Finds Nettle headers/library.
- **Important symbols/config:** `NETTLE_INCLUDE_DIR`, `NETTLE_LIBRARY`, `NETTLE_FOUND`, `NETTLE_LIBRARIES`.
- **Dependencies:** `FIND_PATH`, `FIND_LIBRARY`, `FindPackageHandleStandardArgs`.
- **Integration role:** Supports Nettle as a crypto backend option.
- **Risks/study notes:** Header probe checks multiple digest headers, implying expectation of a fairly complete Nettle dev package.

### `sources/base-system/libarchive/build/cmake/FindPCRE2POSIX.cmake`
- **Purpose:** Finds both PCRE2 POSIX wrapper and core PCRE2-8 library.
- **Important symbols/config:** `PCRE2_INCLUDE_DIR`, `PCRE2POSIX_LIBRARY`, `PCRE2_LIBRARY`; outputs `HAVE_LIBPCRE2POSIX`, `HAVE_PCRE2POSIX_H`, `HAVE_LIBPCRE2`.
- **Dependencies:** `FIND_PATH`, `FIND_LIBRARY`, `FindPackageHandleStandardArgs`.
- **Integration role:** Enables regex functionality via PCRE2 POSIX API with separate core library flagging.
- **Risks/study notes:** `PCRE2POSIX_FOUND` and `PCRE2_FOUND` are independent; build logic must handle mixed availability correctly.

### `sources/base-system/libarchive/build/cmake/FindPCREPOSIX.cmake`
- **Purpose:** Finds legacy PCRE (`pcre`) and POSIX wrapper (`pcreposix`).
- **Important symbols/config:** `PCRE_INCLUDE_DIR`, `PCREPOSIX_LIBRARY`, `PCRE_LIBRARY`; outputs `HAVE_LIBPCREPOSIX`, `HAVE_PCREPOSIX_H`, `HAVE_LIBPCRE`.
- **Dependencies:** `FIND_PATH`, `FIND_LIBRARY`, `FindPackageHandleStandardArgs`.
- **Integration role:** Alternative regex backend for systems using PCRE1 instead of PCRE2.
- **Risks/study notes:** Coexistence with PCRE2 logic can complicate precedence/selection if both are installed.

### `sources/base-system/libarchive/build/cmake/LibarchiveCodeCoverage.cmake`
- **Purpose:** Adds a `coverage` target for GCC+Debug builds using `lcov`/`genhtml`.
- **Important symbols/config:** Validates `CMAKE_C_COMPILER_ID == GNU`, `CMAKE_BUILD_TYPE == Debug`; appends `--coverage`, `-O0`, `-g`, warning flags.
- **Dependencies:** External tools `lcov`, `genhtml`, `ctest`.
- **Integration role:** Developer/test instrumentation path; not runtime library behavior.
- **Risks/study notes:** Hard `FATAL_ERROR` checks make it strict; mutates global C flags, so including this file impacts whole build configuration.

### `sources/base-system/libarchive/build/cmake/config.h.in`
- **Purpose:** Master configure template producing platform feature/config header for libarchive and tools.
- **Important symbols/config:** Integer typedef fallback logic; massive `HAVE_*` capability flags; crypto backend toggles; ACL/xattr/platform toggles; version macros; large-file macros (`_FILE_OFFSET_BITS`, `_LARGEFILE_SOURCE`); Windows SDK version macros.
- **Dependencies:** CMake configure substitutions from numerous probes/find modules.
- **Integration role:** Central compile-time contract for portability and conditional codepaths across Unix/Windows variants.
- **Risks/study notes:** Very high coupling to configure checks; incorrect probe/cache contamination can silently misconfigure broad runtime behavior.

### `sources/base-system/libarchive/build/cmake/discover_tests.cmake.in`
- **Purpose:** Generates test list by scanning sources for `DEFINE_TEST(...)`.
- **Important symbols/config:** Inputs `@SOURCES@`, output `@OUTPUT@`; regex filters filenames `test_[^/]+\.c$` and lines starting `DEFINE_TEST`.
- **Dependencies:** CMake `file(STRINGS/WRITE/APPEND)` operations.
- **Integration role:** Automates test registration metadata (`list.h`) during configure/generate phase.
- **Risks/study notes:** Pattern-based extraction is simple but brittle if macro formatting or naming conventions change.

