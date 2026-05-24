# Research: sources/desktop/sddm/cmake/Findutmps.cmake

Source group: `group-017511-29c95f3e394f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/cmake/FindPAM.cmake`
- **Purpose**: Custom CMake find-module for PAM; discovers headers/libs and exposes build-time capability flags.
- **Important symbols/config**:
  - Outputs: `PAM_FOUND`, `PAM_INCLUDE_DIR`, `PAM_LIBRARY`, `PAM_LIBRARIES`.
  - Extra probes: `DL_LIBRARY` (adds `libdl` when present), `HAVE_PAM_FAILLOCK` (path to `pam_faillock.so` if found), `HAVE_PAM_PAM_APPL_H` (header layout variant), `PAM_MESSAGE_CONST` (ABI signature compatibility).
  - Uses cache + quiet mode if already resolved.
- **Dependencies**:
  - CMake built-ins: `find_path`, `find_library`, cache/advanced vars.
  - `CheckCXXSourceCompiles` for probing `pam_conv` callback signature.
- **Integration role**: Governs whether SDDM can compile PAM auth paths and with which exact callback type/headers; also controls hard failure when caller uses `find_package(... REQUIRED)`.
- **Risks**:
  - Compile probe uses **C++** test (`check_cxx_source_compiles`), so CXX language must be enabled.
  - `HAVE_PAM_FAILLOCK` name reads like boolean but actually stores a library path.
  - Legacy `if()/endif()` style and hand-rolled detection increase maintenance burden versus modern imported targets.
- **Study notes**: Key detail is the `PAM_MESSAGE_CONST` probe; PAM ABI differs across platforms, and this value likely affects function signatures in auth code.

### `sources/desktop/sddm/cmake/FindXCB.cmake`
- **Purpose**: Finds `libxcb` include/lib paths and compile flags on non-Windows.
- **Important symbols/config**:
  - Outputs: `LIBXCB_INCLUDE_DIR`, `LIBXCB_LIBRARIES`, `LIBXCB_DEFINITIONS`.
  - Uses `pkg-config` (`PKG_CHECK_MODULES(PKG_XCB xcb)`) as hint source.
  - Calls `FIND_PACKAGE_HANDLE_STANDARD_ARGS(XCB ...)`.
- **Dependencies**:
  - `PkgConfig` module + system `xcb.pc`.
  - `FindPackageHandleStandardArgs`.
- **Integration role**: Supplies X11/XCB linkage and cflags to components that need raw XCB access.
- **Risks**:
  - Comment claims `LIBXCB_FOUND`, but `FIND_PACKAGE_HANDLE_STANDARD_ARGS(XCB...)` typically defines `XCB_FOUND`; naming mismatch can break consumers if they check the wrong variable.
  - `XCBPROC_EXECUTABLE` is marked advanced but never set here (likely leftover copy/paste).
- **Study notes**: Verify how parent `CMakeLists.txt` checks success (`XCB_FOUND` vs `LIBXCB_FOUND`).

### `sources/desktop/sddm/cmake/FindXKB.cmake`
- **Purpose**: Finds `xcb-xkb` extension library/headers for XKB over XCB.
- **Important symbols/config**:
  - Outputs: `LIBXKB_INCLUDE_DIR`, `LIBXKB_LIBRARIES`, `LIBXKB_DEFINITIONS`.
  - Uses `pkg-config` module `xcb-xkb`.
  - Calls `FIND_PACKAGE_HANDLE_STANDARD_ARGS(XKB ...)`.
- **Dependencies**:
  - `PkgConfig` + `xcb-xkb.pc`.
  - `FindPackageHandleStandardArgs`.
- **Integration role**: Enables build-time linkage for keyboard-layout/keymap features via XCB XKB extension.
- **Risks**:
  - Same found-variable mismatch pattern as XCB module (`XKB_FOUND` likely set, while header comments mention `LIBXKB_FOUND`).
  - Header comments are partially stale (“Try to find libxcb”), indicating copy-forward maintenance.
- **Study notes**: Check downstream checks for `XKB_FOUND` naming consistency before refactoring.

### `sources/desktop/sddm/cmake/Findutmps.cmake`
- **Purpose**: Minimal detector for `utmps` header/library.
- **Important symbols/config**:
  - Outputs: `UTMPS_INCLUDE_DIR`, `UTMPS_LIBRARIES`, `UTMPS_FOUND` (set only when both found).
- **Dependencies**:
  - Only `find_path`/`find_library`; no helper modules.
- **Integration role**: Feature gate for utmp session accounting support in builds that use `utmps`.
- **Risks**:
  - No `REQUIRED`/quiet/error handling (`FindPackageHandleStandardArgs` not used), so behavior is less standardized than other find-modules.
  - Comment says “and its dependencies,” but code only finds `libutmps` + header; transitive deps are not explicitly handled.
- **Study notes**: Good candidate to normalize with FPHSA and explicit imported target semantics if modernization is planned.

