# Research: sources/input/librime/src/rime_api_deprecated.h

Source group: `group-022705-902fa16a88d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `src/CMakeLists.txt`
- **Purpose:** Defines how `librime` is built/linked across static/shared and monolithic/separate-module layouts.
- **Important symbols/configuration:**
  - Source grouping via `aux_source_directory()` into core/dict/gears/levers/plugins buckets.
  - Build switches: `BUILD_SHARED_LIBS`, `BUILD_SEPARATE_LIBS`, `ENABLE_EXTERNAL_PLUGINS`, `rime_plugins_library`.
  - Target outputs/properties: `VERSION`, `SOVERSION`, output dirs, `DEFINE_SYMBOL=RIME_EXPORTS`.
  - Optional compile definition on `rime/setup.cc`: `RIME_EXTRA_MODULES`.
- **Dependencies:**
  - Core: Boost, glog, yaml-cpp, threads, optional gflags/`dl`.
  - Dict: LevelDB, marisa.
  - Gears: iconv, ICU, OpenCC.
  - Platform-specific: `dbghelp` (Win+glog), `wsock32 ws2_32 bcrypt` (MinGW workaround).
- **Integration role:** Build-time composition point that decides whether APIs are delivered as one `rime` library or split (`rime`, `rime-dict`, `rime-gears`, `rime-levers`, optional `rime-plugins`), affecting downstream linking/packaging.
- **Risks:**
  - `aux_source_directory()` is broad and can silently pull unintended files.
  - Dependency matrix is branchy; mis-set flags can produce missing symbol/link errors.
  - Windows/macOS install-name behavior differs; packaging regressions possible.
- **Study notes:** Track which CMake options your client build sets; API behavior (especially static module dependency forcing) depends on this layout choice.

## `src/rime.rc`
- **Purpose:** Windows VERSIONINFO resource template for librime binaries.
- **Important symbols/configuration:**
  - Version placeholders: `@rime_version_comma_separated@`, `@rime_version@`, `@tag_suffix@`, `@original_filename@`.
  - `LOCALIZE_VERSION_INFO` enables UTF-8 code page and Chinese locale blocks.
  - English metadata block always present.
- **Dependencies:** Consumed by Windows resource compiler; values injected by CMake/configure step.
- **Integration role:** Provides binary metadata shown in Windows file properties and helps distribution branding/localization.
- **Risks:**
  - Encoding/code-page mismatch can corrupt localized strings.
  - Placeholder substitution failure yields incorrect version metadata.
- **Study notes:** Check which build path defines `LOCALIZE_VERSION_INFO`; verify generated `.rc`/resource in CI artifacts.

## `src/rime_api.cc`
- **Purpose:** Small C API bridge file for module registration and secure directory/version accessors.
- **Important symbols/configuration:**
  - `RimeSetupLogging()` deprecated wrapper.
  - `rime_declare_module_dependencies()` differs for shared vs static builds; static explicitly calls `rime_require_module_*`.
  - `RimeRegisterModule`, `RimeFindModule`, `RimeGetVersion`.
  - `_Secure` path getters copy deployer paths into caller buffer.
- **Dependencies:** `ModuleManager`, `Service::instance().deployer()`, `SetupLogging`, compile-time `RIME_BUILD_SHARED_LIBS`.
- **Integration role:** Ensures static builds keep default modules linked; exposes core runtime metadata helpers used by API table.
- **Risks:**
  - `strncpy` does not guarantee null-termination if buffer is too small.
  - Static-link dependency declaration must match real module set.
- **Study notes:** Compare with `rime_api_impl.h` API table wiring to see which function pointers consume these helpers.

## `src/rime_api.h`
- **Purpose:** Main public C ABI for librime, including versioned structs, function-pointer API table, module registration macros, and compatibility helpers.
- **Important symbols/configuration:**
  - Export/import macros: `RIME_API`, `RIME_DLL`, `RIME_EXPORTS`, `RIME_IMPORTS`.
  - ABI/versioning macros: `RIME_STRUCT_INIT`, `RIME_STRUCT_HAS_MEMBER`, `RIME_API_AVAILABLE`.
  - Central types: `RimeTraits`, `RimeContext`, `RimeStatus`, `RimeConfig`, `RimeModule`, `RimeApi`.
  - Extensibility hooks: `RIME_FLAVORED`, module initializer/register macros, module-group macro.
- **Dependencies:** C std headers, plus runtime implementation behind `rime_get_api()` in C++ sources.
- **Integration role:** Contract between engine and client apps/plugins; supports forward/backward compatibility through `data_size` probing.
- **Risks:**
  - Caller must initialize/clear/version-check structs correctly; otherwise UB/memory misuse.
  - Macro-based module auto-registration is compiler/toolchain sensitive.
  - API table growth means clients must gate newer members with `RIME_API_AVAILABLE`.
- **Study notes:** Treat this as the ABI authority; any change here must be compatibility-reviewed and reflected in flavored/deprecated variants.

## `src/rime_api_deprecated.h`
- **Purpose:** Declares legacy direct-entry APIs retained for compatibility with older clients.
- **Important symbols/configuration:**
  - Functions mirror large parts of `RimeApi` table (`RimeInitialize`, session/config/candidate/runtime ops).
  - Deprecated constants like `RIME_MAX_NUM_CANDIDATES`.
- **Dependencies:** Includes `rime_api.h`; actual implementation in `rime_api_impl.h`.
- **Integration role:** Migration layer for pre-v1 style consumers while new clients use `rime_get_api()`.
- **Risks:**
  - Encourages old call patterns and may hide newer safer APIs.
  - Long surface area increases maintenance burden and regression risk.
- **Study notes:** For new integrations, prefer `RimeApi` function table and `_s` directory getters.

## `src/rime_api_impl.h`
- **Purpose:** Core implementation body for both normal and flavored APIs; populates `RimeApi` table and implements deprecated wrappers.
- **Important symbols/configuration:**
  - Lifecycle/deployment/session/input/output/configuration implementations.
  - `rime_get_api()` static singleton fills function pointers once (`data_size` guard).
  - Candidate/context/status marshaling between C++ objects and C structs.
  - Pagination/selection helpers (`RimeChangePage`, highlight/select/delete helpers).
- **Dependencies:**
  - Heavy internal engine types: `Service`, `Session`, `Context`, `Schema`, `Config`, `Deployer`, `ModuleManager`, `Registry`, `Switches`.
  - Uses C++ allocation (`new[]/delete[]`), STL, logging macros.
- **Integration role:** Main ABI adapter layer from C API to C++ engine internals; central point for memory ownership semantics visible to clients.
- **Risks:**
  - Many `strncpy` calls may leave non-null-terminated buffers.
  - Returning `const char*` from temporaries/internal strings can cause lifetime pitfalls (`RimeConfigGetCString` especially suspicious if underlying object lifetime changes).
  - Manual memory management across get/free pairs is error-prone for clients.
  - Some functions assume schema/context presence; sequencing errors can produce false returns.
- **Study notes:** Map each `RimeApi` member to implementation here when auditing behavior changes; prioritize ownership and lifetime checks in tests.

## `src/rime_api_stdbool.cc`
- **Purpose:** Compiles a bool-flavored API variant by including `rime_api_impl.h` under altered macros.
- **Important symbols/configuration:** Includes `rime_api_stdbool.h` first to redefine `Bool/True/False`, then reuses shared implementation.
- **Dependencies:** Depends entirely on macro-based multi-include design of `rime_api_impl.h`.
- **Integration role:** Produces parallel ABI symbols (`*_stdbool`) for consumers wanting C99 `bool`.
- **Risks:** Macro-order/include-order mistakes would silently alter ABI surface.
- **Study notes:** This pattern is intentional codegen-by-preprocessor; inspect symbol names in built library when debugging binding mismatches.

## `src/rime_api_stdbool.h`
- **Purpose:** Macro flavor header to produce stdbool-based API variant.
- **Important symbols/configuration:**
  - `RIME_FLAVORED(name) -> name##_stdbool`.
  - `RIME_DEPRECATED` redefined to `static` (hides old 0.9 API in this variant).
  - `Bool/False/True` remapped to `bool/false/true`.
- **Dependencies:** Requires inclusion before `rime_api_impl.h`.
- **Integration role:** Build-time ABI customization without duplicating implementation logic.
- **Risks:** If included in wrong compilation contexts, macro leakage could affect unrelated headers.
- **Study notes:** Keep this isolated to dedicated translation units (as done by `rime_api_stdbool.cc`).

## `src/rime_levers_api.h`
- **Purpose:** Public C API definition for “levers” features (settings customization, schema switching, user dictionary operations).
- **Important symbols/configuration:**
  - `RimeLeversApi` function table with init/load/save/customize settings methods.
  - Schema switcher and hotkey management.
  - User dictionary iterator/backup/restore/import/export.
  - Placeholder opaque structs (`RimeCustomSettings`, `RimeSwitcherSettings`, `RimeSchemaInfo`) and `RimeUserDictIterator`.
- **Dependencies:** Builds on core `rime_api.h` types (`Bool`, `RimeConfig`, `RimeSchemaList`, flavoring macros).
- **Integration role:** Extension API likely exposed by levers module/plugin; complements core input/session API with tooling/config workflows.
- **Risks:**
  - Opaque placeholder structs imply strict ownership rules must be respected by implementation docs.
  - Import/export and backup/restore are high-impact operations; error handling expectations should be explicit.
- **Study notes:** Locate corresponding implementation and module registration to confirm how clients acquire this API (likely through custom module `get_api`).

