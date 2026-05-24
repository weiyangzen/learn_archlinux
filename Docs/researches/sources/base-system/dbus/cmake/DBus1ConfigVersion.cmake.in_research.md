# Research: sources/base-system/dbus/cmake/DBus1ConfigVersion.cmake.in

Source group: `group-001416-1aad2d8b330c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/cmake/ConfigureChecks.cmake`
- **Purpose:** Central CMake feature-detection script; probes headers, symbols, struct members, type sizes, compiler capabilities, and tool presence, then sets compile-time config variables.
- **Important symbols/config:** `HAVE_*` header/symbol flags, `DBUS_HAVE_LINUX_EPOLL`, `DBUS_USE_SYNC`, `_FILE_OFFSET_BITS`, `_TIME_BITS`, `DBUS_INT{16,32,64}_TYPE`, `DBUS_INT64_MODIFIER`, `DBUS_SIZEOF_VOID_P`, `DOXYGEN`, `XMLTO`.
- **Dependencies:** CMake modules (`CheckIncludeFile(s)`, `CheckSymbolExists`, `CheckTypeSize`, etc.), libc/kernel headers, `Backtrace` package, platform toolchains.
- **Integration role:** Feeds generated `config.h` and build conditionals across dbus core (`dbus-sysdeps*`, tests, platform backends). Also enforces ABI-safe large-file/time behavior for 32-bit glibc.
- **Risks:** Drift with Meson checks (explicit “keep in sync” comments), duplicate/variant checks (e.g., `setrlimit` checked twice with different include sets), platform false positives/negatives in cross builds, fragile assumptions around `_TIME_BITS`/`_FILE_OFFSET_BITS`.
- **Study notes:** Map each `HAVE_*` to its consumer source file comments in this script; verify generated values in target environments (Linux, BSD, MinGW).

### `sources/base-system/dbus/cmake/DBus1Config.cmake.in`
- **Purpose:** Installed `find_package(DBus1)` config template for CMake consumers using exported targets.
- **Important symbols/config:** `DBus1_INSTALL_DIR`, `DBus1_DEFINITIONS`, `DBus1_INCLUDE_DIRS`, `DBus1_LIBRARY`; includes `DBus1Targets.cmake`; applies policy `CMP0003`.
- **Dependencies:** Exported target file `DBus1Targets.cmake`; target `dbus-1`.
- **Integration role:** Preferred consumer path when full CMake export artifacts are installed.
- **Risks:** Hard failure if targets file missing/incomplete; compatibility variables depend on target properties being correctly exported.
- **Study notes:** Compare with pkg-config fallback config (`DBus1Config.pkgconfig.in`) to understand dual packaging modes.

### `sources/base-system/dbus/cmake/DBus1Config.pkgconfig.in`
- **Purpose:** Alternative `DBus1Config.cmake` implementation that discovers dbus via pkg-config and creates an imported CMake target.
- **Important symbols/config:** Temporarily overrides `PKG_CONFIG_{DIR,PATH,LIBDIR}`; `pkg_check_modules(PC_DBUS1)`; resolves `DBus1_INCLUDE_DIR`, `DBus1_ARCH_INCLUDE_DIR`, `DBus1_LIBRARY`; defines imported `dbus-1`.
- **Dependencies:** `find_package(PkgConfig)`, `pkg-config` metadata, installed headers/libs.
- **Integration role:** Bridges pkg-config-based install layouts to CMake consumers where exported targets may not exist.
- **Risks:** Environment-variable mutation can be brittle; first/second `find_path` behavior depends on local layout; imported target is always `SHARED`, which may mismatch static-only installs.
- **Study notes:** Validate restore/unset logic for env vars and confirm behavior in hermetic build systems.

### `sources/base-system/dbus/cmake/DBus1ConfigVersion.cmake.in`
- **Purpose:** Version compatibility gate for CMake package discovery.
- **Important symbols/config:** `PACKAGE_VERSION`, `PACKAGE_VERSION_COMPATIBLE`, `PACKAGE_VERSION_EXACT`.
- **Dependencies:** CMake’s package version comparison semantics.
- **Integration role:** Ensures `find_package(DBus1 <ver>)` reports compatible/exact matches correctly.
- **Risks:** None obvious; standard pattern.
- **Study notes:** Confirm how project encodes prerelease/suffix versions if used.

### `sources/base-system/dbus/cmake/bus-test.bat.cmake`
- **Purpose:** Windows batch wrapper for running `bus-test.exe` with test environment defaults.
- **Important symbols/config:** Sets `DBUS_STARTER_BUS`; optionally sets `DATADIR`.
- **Dependencies:** Windows cmd, `bin\bus-test.exe`, test data tree.
- **Integration role:** Test harness helper for Windows-oriented runs.
- **Risks:** `DATADIR` argument is accepted but command still hardcodes `test\data`; likely ignores caller-provided path.
- **Study notes:** Check whether this is legacy/unused or should pass `%DATADIR%` to executable.

### `sources/base-system/dbus/cmake/config.h.cmake`
- **Purpose:** Master config header template populated by CMake checks/options; controls platform feature gates and build behavior.
- **Important symbols/config:** Paths (`DBUS_*DIR`, config files), feature toggles (`DBUS_ENABLE_*`, assert/check flags), platform macros (`DBUS_WIN`, `DBUS_UNIX`), capability macros (`HAVE_*`, `DBUS_HAVE_LINUX_EPOLL`, `DBUS_USE_SYNC`), ABI/format macros (`_FILE_OFFSET_BITS`, `_TIME_BITS`, `DBUS_INT64_MODIFIER`), Windows compatibility (`__USE_MINGW_ANSI_STDIO`, `_WIN32_WINNT`).
- **Dependencies:** Output of `ConfigureChecks.cmake` and cache/config options from top-level build.
- **Integration role:** Included throughout dbus sources to normalize portability behavior across Unix/Windows and libc variants.
- **Risks:** Typo risk in template comments/macros (e.g., “pip2” comment near `HAVE_PIPE2`, `HAVE_SYS_EVENTS_H` naming inconsistency vs `HAVE_SYS_EVENT_H` check); macro ordering is critical for headers and ABI-affecting definitions.
- **Study notes:** Cross-check every `#cmakedefine` against producers in CMake scripts to catch stale or mismatched names.

### `sources/base-system/dbus/cmake/dbus-env.bat.cmake`
- **Purpose:** Windows batch template to set dbus session/system bus address environment variables.
- **Important symbols/config:** `DBUS_SESSION_BUS_ADDRESS`, `DBUS_SYSTEM_BUS_DEFAULT_ADDRESS`.
- **Dependencies:** CMake substitution values `@DBUS_SESSION_BUS_CONNECT_ADDRESS@`, `@DBUS_SYSTEM_BUS_DEFAULT_ADDRESS@`.
- **Integration role:** Convenience bootstrap for client runtime environment on Windows.
- **Risks:** Static addresses may not match runtime daemon config if packaging/customization diverges.
- **Study notes:** Confirm generated values against installed daemon/bus configuration.

### `sources/base-system/dbus/cmake/i686-w64-mingw32.cmake`
- **Purpose:** CMake toolchain file for 32-bit MinGW cross-compilation.
- **Important symbols/config:** `GNU_HOST=i686-w64-mingw32`, `CMAKE_SYSTEM_NAME=Windows`, compilers (`gcc/g++/windres`), find-root modes (`PROGRAM NEVER`, `LIBRARY/INCLUDE ONLY`).
- **Dependencies:** Debian/Ubuntu-style MinGW toolchain binaries in `PATH`.
- **Integration role:** Enables reproducible cross builds targeting 32-bit Windows from non-Windows hosts.
- **Risks:** Hardcoded triplet/prefix assumptions; may fail on differently named toolchain packages.
- **Study notes:** Pair with 64-bit variant and ensure CI uses matching sysroot/tool names.

### `sources/base-system/dbus/cmake/meson.build`
- **Purpose:** Meson-side generator for CMake package files (`DBus1Config.cmake`, `DBus1ConfigVersion.cmake`) and installation rules.
- **Important symbols/config:** `cmake_config` values (`DBUS_PREFIX`, `DBUS_RELOCATABLE`, `DBUS_VERSION`, install dirs), `configure_file(...)`, `install_data(...)`.
- **Dependencies:** Meson options (`prefix`, `includedir`, `libdir`), relocation/version variables from broader Meson project context.
- **Integration role:** Keeps CMake consumer support available even when dbus itself is built/packaged via Meson.
- **Risks:** Partial variable coverage between Meson and CMake templates can cause config mismatches; depends on `DBus1Config.pkgconfig.in` semantics.
- **Study notes:** Verify generated output parity with CMake-native install path.

### `sources/base-system/dbus/cmake/x86_64-w64-mingw32.cmake`
- **Purpose:** CMake toolchain file for 64-bit MinGW cross-compilation.
- **Important symbols/config:** `GNU_HOST=x86_64-w64-mingw32`, `CMAKE_SYSTEM_PROCESSOR=x86_64`, same compiler and root-path mode pattern as 32-bit file.
- **Dependencies:** 64-bit MinGW cross toolchain binaries.
- **Integration role:** Standard cross-build entrypoint for Windows x64 artifacts.
- **Risks:** Same portability assumptions as i686 variant; host distro/toolchain naming differences can break discovery.
- **Study notes:** Compare outputs/defines against native Windows builds for ABI and feature-check consistency.

