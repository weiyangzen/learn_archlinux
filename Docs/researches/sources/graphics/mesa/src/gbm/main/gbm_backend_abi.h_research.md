# Research: sources/graphics/mesa/src/gbm/main/gbm_backend_abi.h

Source group: `group-021383-4e5160de9dbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gbm/main/backend.c`
- **Purpose:** Runtime GBM backend loader and device factory. Selects a backend (`GBM_BACKEND`, DRM driver name, fallback `dri`), `dlopen`s it, negotiates ABI version, creates `gbm_device`, and manages backend library lifetime.
- **Important symbols/config:**
  - `struct gbm_backend_desc { name, backend, lib }` tracks loaded module metadata.
  - `BACKEND_LIB_SUFFIX` = `"_gbm"` and `backend_search_path_vars` (`GBM_BACKENDS_PATH`) drive library lookup.
  - `load_backend_by_name()` loads symbol `GBM_GET_BACKEND_PROC_NAME`, calls backend entrypoint with `gbm_core`.
  - `backend_create_device()` clamps ABI with `MIN2(GBM_BACKEND_ABI_VERSION, backend->v0.backend_version)` and rejects mismatch if returned device reports a different `backend_version`.
  - `_gbm_create_device()` backend selection order: env override -> DRM `drmGetVersion(fd)->name` -> `"dri"`.
  - `_gbm_device_destroy()` calls backend destroy callback, then unloads module.
- **Dependencies:** `loader_open_driver_lib` (Mesa loader), `dlfcn` (`dlsym/dlclose`), libdrm (`drmGetVersion`), `os_get_option`, backend ABI types from `gbm_backend_abi.h`.
- **Integration role:** Bridge between public API (`gbm_create_device` in `gbm.c`) and pluggable vendor backends; central point for ABI handshake and backend module ownership.
- **Risks/edge cases:** Backend unload after device destroy assumes no remaining code/data references into unloaded `.so`; version mismatch handling is strict (good safety, but can fail for buggy backends); fallback behavior may hide why preferred backend failed unless warnings enabled.
- **Study notes:** Focus on loader lifecycle: symbol resolution, ABI clamping, ownership (`backend_desc` stored on device), and failure-path cleanup symmetry.

## `sources/graphics/mesa/src/gbm/main/backend.h`
- **Purpose:** Internal header exposing backend-facing device lifecycle helpers.
- **Important symbols/config:** `_gbm_create_device(int fd)`, `_gbm_device_destroy(struct gbm_device*)`.
- **Dependencies:** Includes `gbmint.h` for internal struct definitions.
- **Integration role:** Separates public API layer (`gbm.c`) from backend loading implementation (`backend.c`).
- **Risks/edge cases:** Minimal; internal-only API naming with leading underscore must remain consistent across translation units.
- **Study notes:** Treat as the internal seam between stable public entrypoints and dynamic backend subsystem.

## `sources/graphics/mesa/src/gbm/main/gbm.c`
- **Purpose:** Main exported GBM API implementation. Mostly thin wrappers around backend vtable methods plus validation, compatibility behavior, and utility formatting helpers.
- **Important symbols/config:**
  - Device API: `gbm_create_device`, `gbm_device_destroy`, capability queries, fd/backend-name accessors.
  - BO API: create/import/map/unmap/getters/destroy/user-data.
  - Surface API: create/with_modifiers/lock/release/destroy.
  - `gbm_bo_get_bpp()` hardcoded format→bpp mapping for selected RGB-like formats.
  - Compatibility logic in `*_create_with_modifiers()`/`*_with_modifiers2()` preserving ABI v0/v1 semantics (scanout implication and flags/modifiers validation).
  - `format_canonicalize()` normalizes legacy `GBM_BO_FORMAT_*` aliases.
  - Global `struct gbm_core gbm_core` exports loader callbacks/version to backends.
- **Dependencies:** Public types from `gbm.h`, internal ABI structs (`gbmint.h`), backend lifecycle (`backend.h`), POSIX file checks (`fstat`, `S_ISCHR`, `errno`).
- **Integration role:** User-facing ABI surface for applications; delegates hardware/vendor behavior to backend function pointers.
- **Risks/edge cases:** Limited parameter validation in some wrappers (many trust backend); `gbm_bo_get_bpp()` returns `0` for unsupported/planar formats by design; correct behavior depends on backend honoring `backend_version` contract.
- **Study notes:** Read this as “policy and guardrails” over backend vtable calls; identify where behavior is enforced centrally vs delegated.

## `sources/graphics/mesa/src/gbm/main/gbm.h`
- **Purpose:** Public GBM API/header: opaque handles, pixel formats, usage flags, import structs, transfer flags, and function declarations.
- **Important symbols/config:**
  - Opaque objects: `gbm_device`, `gbm_bo`, `gbm_surface`.
  - Format namespace (`GBM_FORMAT_*`) mirrors DRM fourcc codes; `__gbm_fourcc_code` macro.
  - Usage flags `enum gbm_bo_flags` include scanout/rendering/linear/protected/front-rendering and fixed compression bitfield (`GBM_BO_FIXED_COMPRESSION_*`, mask).
  - Import APIs/types: `GBM_BO_IMPORT_*`, `gbm_import_fd_data`, `gbm_import_fd_modifier_data`, `GBM_MAX_PLANES`.
  - API surface for device/bo/surface lifecycle and metadata queries.
- **Dependencies:** Standard integer/size types; semantic coupling to kernel/DRM fourcc conventions.
- **Integration role:** Contract consumed by applications and implemented in `gbm.c`; also indirectly shapes backend expectations through shared object layout/semantics.
- **Risks/edge cases:** Flag combinations can be backend-specific; format list is extensive and easy to misuse without capability checks; fixed compression bitfield must be masked correctly by callers/backends.
- **Study notes:** Distinguish this stable app-facing API from backend ABI in `gbm_backend_abi.h`; same domain, different compatibility constraints.

## `sources/graphics/mesa/src/gbm/main/gbm_abi_check.c`
- **Purpose:** Compile/runtime ABI regression checker ensuring current backend ABI structs remain layout/type-compatible with historical definitions.
- **Important symbols/config:**
  - Frozen `_abi0` struct copies for device/bo/surface/backend/core and function-pointer typedef.
  - Validation macros for member offset, member size, type compatibility, struct size, and ABI version checks (`CHECK_MEMBER*`, `CHECK_SIZE*`, `CHECK_PROC*`).
  - `main()` executes full compatibility matrix against current definitions.
- **Dependencies:** Includes current `gbm_backend_abi.h`; uses `offsetof`, `sizeof`, minimal stdio for diagnostics.
- **Integration role:** Safety net for maintainers changing ABI headers; catches accidental breaking changes during build/test workflows.
- **Risks/edge cases:** Coverage is only as good as maintained `_abiN` snapshots and checks; typo in diagnostics (“Backards”) is cosmetic but persistent; if not run in CI, protections degrade.
- **Study notes:** Useful template for C ABI governance: append-only struct evolution plus explicit layout checks.

## `sources/graphics/mesa/src/gbm/main/gbm_backend_abi.h`
- **Purpose:** Defines the loader-backend ABI contract, shared object layouts, function pointer tables, versioning rules, and backend entrypoint naming.
- **Important symbols/config:**
  - `GBM_BACKEND_ABI_VERSION 1`.
  - Core structs: `gbm_device(_v0)`, `gbm_bo(_v0)`, `gbm_surface(_v0)`, `gbm_backend(_v0)`, `gbm_core(_v0)`.
  - Backends export `GBM_GET_BACKEND_PROC` (`gbmint_get_backend`) symbol, stringized via `GBM_GET_BACKEND_PROC_NAME`.
  - Strong append-only ABI guidance in comments (“DO NOT MODIFY”, add new versioned structs and append).
  - Version semantics: effective object ABI is min(loader core version, backend version).
- **Dependencies:** Includes public `gbm.h` for shared primitive/public types.
- **Integration role:** Central binary compatibility boundary enabling external backend modules to interoperate with loader at runtime.
- **Risks/edge cases:** Any non-append change breaks out-of-tree/backlevel backends; backend implementations must correctly set/obey `backend_version` and fill vtables consistently.
- **Study notes:** Treat comments as normative ABI policy; they are as important as field definitions.

## `sources/graphics/mesa/src/gbm/main/gbmint.h`
- **Purpose:** Internal GBM header exposing implementation-only pieces.
- **Important symbols/config:**
  - Includes `gbm_backend_abi.h` so internals share exact ABI struct definitions.
  - `GBM_EXPORT` visibility macro (`__attribute__((visibility("default")))` on GCC).
  - Declares global `extern struct gbm_core gbm_core`.
- **Dependencies:** Compiler visibility support, backend ABI definitions.
- **Integration role:** Used by core sources to export symbols and share the `gbm_core` instance passed to backends.
- **Risks/edge cases:** Visibility macro correctness affects symbol export behavior across toolchains.
- **Study notes:** Small but critical glue: links internal implementation to exported ABI-facing symbols.

