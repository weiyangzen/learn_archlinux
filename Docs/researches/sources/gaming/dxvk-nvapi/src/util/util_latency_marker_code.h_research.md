# Research: sources/gaming/dxvk-nvapi/src/util/util_latency_marker_code.h

Source group: `group-017781-697cbcedb659`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/src/util/com_pointer.h`
- **Purpose:** Minimal RAII smart pointer for COM interfaces (`AddRef`/`Release` lifecycle).
- **Important symbols/config:** `template<class T> class Com`, `operator->`, `operator&`, `ref()`, `ptr()`, free `dxvk::ref(T*)`.
- **Dependencies:** `nvapi_private.h`; requires `T` to implement COM-style `AddRef/Release`.
- **Integration role:** Shared ownership wrapper for DirectX/COM objects across NVAPI bridge code.
- **Risks / study notes:** `operator&` exposes raw storage without auto-release semantics (easy overwrite/leak pattern); no `attach/detach` helper; thread-safety is caller-managed.

### `sources/gaming/dxvk-nvapi/src/util/util_drs.cpp`
- **Purpose:** Parse DRS setting strings and map them to numeric NVAPI setting/value IDs.
- **Important symbols/config:** `parsedrssetting`, `parsedrsdwordvalue`, `parsedrsdwordsettings("k=v,...")`, `enrichwithenv(prefix)`.
- **Dependencies:** `util_drs.h` tables, `util_env.h`, `str::parsedword`, `str::split`.
- **Integration role:** Converts user/env textual overrides into `unordered_map<NvU32,NvU32>` consumed by profile/setting code.
- **Risks / study notes:** Invalid entries are silently skipped; last duplicate key wins; regex-based splitting is simple but potentially heavier than manual parsing.

### `sources/gaming/dxvk-nvapi/src/util/util_drs.h`
- **Purpose:** Defines canonical DRS setting/value dictionaries for NGX/DLSS-related options.
- **Important symbols/config:** `settings` map (name -> `*_ID`), `values` map (`settingID` -> named values), macro concatenation helpers (`CAT*`, `ENTRY*`).
- **Dependencies:** `NvApiDriverSettings.h`, `util_string.h` (`CaseInsensitiveCompare`), `nvapi_private.h`.
- **Integration role:** Authoritative lookup tables used by `util_drs.cpp` parsers and env overrides.
- **Risks / study notes:** Macro-heavy table generation is harder to audit; header-level `static const` tables instantiate per translation unit; update drift risk when NVIDIA adds constants.

### `sources/gaming/dxvk-nvapi/src/util/util_env.cpp`
- **Purpose:** Environment/process utilities plus title-specific and DLSS-version-specific compatibility workarounds.
- **Important symbols/config:** `getEnvVariable`, `getExecutableName`, `needs*` spoof/query helpers, `DXVK_NVAPI_D3D12_NV_SHADER_EXTN`, `DXVK_NVAPI_GPU_ARCH`.
- **Dependencies:** Win32 APIs (`GetEnvironmentVariableW`, `GetModuleFileName*`, version APIs), `util_string`, `util_log`.
- **Integration role:** Central policy gate for runtime behavior toggles, architecture spoofing, and per-game NVAPI quirks.
- **Risks / study notes:** Filename suffix checks use pointer arithmetic on path tail (verify bounds for short paths); `VerQueryValueA` results are not strongly validated before dereference; `localtime` is not thread-safe; many hardcoded executable name matches require ongoing maintenance.

### `sources/gaming/dxvk-nvapi/src/util/util_env.h`
- **Purpose:** Public declarations for env/runtime-policy helpers.
- **Important symbols/config:** `needsGpuArchitectureSpoofing`, `isD3d12NvShaderExtnEnabled`, and game-specific capability override queries.
- **Dependencies:** `nvapi_private.h`.
- **Integration role:** Stable interface consumed by logging, feature-gating, and GPU-identification paths.
- **Risks / study notes:** Header exposes policy decisions by function name only; behavior details are entirely in `.cpp`, so tests should target concrete executable/env combinations.

### `sources/gaming/dxvk-nvapi/src/util/util_error.h`
- **Purpose:** Convert `NvAPI_Status`-style numeric errors to symbolic string names.
- **Important symbols/config:** `fromErrorNr(int16_t)`, large `errors` map via `MAP_ENUM_VALUE(...)`.
- **Dependencies:** `nvapi_private.h` (enum constants/macros).
- **Integration role:** Human-readable diagnostics for logs and trace output.
- **Risks / study notes:** Unknown/new codes fall back to `"UNKNOWN_ERROR"`; ensure `int16_t` matches status width assumptions.

### `sources/gaming/dxvk-nvapi/src/util/util_latency_marker_code.h`
- **Purpose:** Stringify NVIDIA latency marker types.
- **Important symbols/config:** `fromLatencyMarkerType(uint32_t)`, map includes standard and out-of-band markers.
- **Dependencies:** `nvapi_private.h`, `util_string.h`.
- **Integration role:** Used by log-format helpers for latency-related API structs.
- **Risks / study notes:** Requires table updates when SDK adds markers; unknown marker values are still logged with numeric suffix.

### `sources/gaming/dxvk-nvapi/src/util/util_log.cpp`
- **Purpose:** Runtime logging backend (stderr/Wine debug output, optional file appending).
- **Important symbols/config:** `DXVK_NVAPI_LOG_LEVEL` (`info`/`trace`), `DXVK_NVAPI_LOG_PATH`, `write`, `initialize`, timestamp with `QueryPerformanceCounter`.
- **Dependencies:** `util_log.h`, `util_env.h`, `util_string.h`, Win32 process/thread/time APIs.
- **Integration role:** Global sink for all diagnostic/status helpers.
- **Risks / study notes:** Log-level env is captured statically (not runtime-refreshable); unknown level disables all logging; path normalization assumes `/`; no log rotation/size controls.

### `sources/gaming/dxvk-nvapi/src/util/util_log.h`
- **Purpose:** Logging front-end utilities: formatters, `info/trace`, variadic argument assembly.
- **Important symbols/config:** `log::fmt::*` for pointer/handle/struct formatting; `trace(name,args...)`.
- **Dependencies:** `util_latency_marker_code.h`, `util_string.h`, `nvapi_private.h` types.
- **Integration role:** Standardizes structured logging across API entrypoints and parameter dumps.
- **Risks / study notes:** Most formatters null-check pointers, but `ngx_dlss_override_*_params` do not; keep formatter behavior consistent when adding new structs.

### `sources/gaming/dxvk-nvapi/src/util/util_ngx_debug.h`
- **Purpose:** Apply NGX debug registry options from environment variable input.
- **Important symbols/config:** `SetNgxDebugOptions`, env `DXVK_NVAPI_SET_NGX_DEBUG_OPTIONS`, accepted aliases (`Logging`, `DLSSIndicator`, etc.).
- **Dependencies:** `util_log.h`, `util_env.h`, `str::parsekeydwords`, Win32 registry APIs.
- **Integration role:** Optional bootstrap hook to configure NGX diagnostics/indicators without external registry editing.
- **Risks / study notes:** Writes under `HKLM` with `KEY_ALL_ACCESS` (admin/security implications); no rollback/state restore; invalid tokens are mostly ignored except empty parse case.

### `sources/gaming/dxvk-nvapi/src/util/util_op_code.h`
- **Purpose:** Decode NV shader extension opcode integers to symbolic names.
- **Important symbols/config:** `fromCode(uint32_t)`, map spans shuffle/vote/atomic/RT/hit-object/micromap/sphere/LSS ops.
- **Dependencies:** `nvShaderExtnEnums.h`, `util_string.h`, `nvapi_private.h`.
- **Integration role:** Primarily trace/debug readability for extension-heavy shader workflows.
- **Risks / study notes:** Large static mapping must track NVIDIA enum evolution; unknown codes log as `UNKNOWN_EXTN_OP/<id>`.

### `sources/gaming/dxvk-nvapi/src/util/util_pso_extension.h`
- **Purpose:** Decode PSO extension slot/type codes.
- **Important symbols/config:** `fromPsoExtension(uint32_t)`, small fixed numeric map (`0..7,9`).
- **Dependencies:** `nvapi_private.h`.
- **Integration role:** Logging/diagnostic interpretation for pipeline extension requests.
- **Risks / study notes:** Sparse key set (missing `8`) may be intentional; verify against upstream spec revisions.

### `sources/gaming/dxvk-nvapi/src/util/util_raytracing_caps.h`
- **Purpose:** Decode NVAPI D3D12 raytracing capability type IDs.
- **Important symbols/config:** `fromRaytracingCaps(uint32_t)`, maps known caps plus invalid `-1`.
- **Dependencies:** `nvapi_private.h`.
- **Integration role:** Capability-query logging and readability.
- **Risks / study notes:** Function takes `uint32_t` but map key type is `int32_t`; behavior for out-of-range/sentinel-style values should be validated explicitly.

### `sources/gaming/dxvk-nvapi/src/util/util_statuscode.h`
- **Purpose:** Inline helpers returning NVAPI/NVOF status codes with standardized log messages.
- **Important symbols/config:** Families like `Ok/Error/NoImplementation/...` and `Success/InvalidParam/...`; overloads with one-time logging via `alreadyLogged`.
- **Dependencies:** `nvapi_private.h`, `nvOpticalFlowCommon.h`, `util_string.h`, `util_log.h`.
- **Integration role:** Reduces repetitive boilerplate in API implementations and keeps status logging consistent.
- **Risks / study notes:** Very large inline header increases compile footprint; check `ApiNotInitialized` return symbol spelling (`NVAPI_API_NOT_INTIALIZED`) against actual SDK define.

### `sources/gaming/dxvk-nvapi/src/util/util_string.cpp`
- **Purpose:** UTF conversion, NVAPI string adapters, and key/value parsing helpers.
- **Important symbols/config:** `fromws/tows`, `fromnvus/copynvus/tonvss`, `parsedword`, `parsedwords`, `parsekeydwords`.
- **Dependencies:** Win32 charset APIs, C++ `from_chars`, regex split templates from header.
- **Integration role:** Foundational utility layer reused by env, DRS, logging, and config parsing paths.
- **Risks / study notes:** `copynvus` may not null-terminate destination; `fromnvus` narrows wchar directly (non-ASCII fidelity risk); regex parsing may be overkill for hot paths.

### `sources/gaming/dxvk-nvapi/src/util/util_string.h`
- **Purpose:** Declarations plus generic string utility templates (format/split/implode/case-insensitive compare).
- **Important symbols/config:** `format(...)`, constrained `split<T>`, `CaseInsensitiveCompare`, `implode`.
- **Dependencies:** `nvapi_private.h` and STL algorithms/regex/concepts.
- **Integration role:** Shared header-only utility toolkit used across util and API code.
- **Risks / study notes:** `CaseInsensitiveCompare` uses `std::toupper` on element type (watch signed-char behavior/non-ASCII); template constraints can produce complex diagnostics when misused.

### `sources/gaming/dxvk-nvapi/src/util/util_version.h`
- **Purpose:** Pack/unpack NVIDIA-style Vulkan core version encoding.
- **Important symbols/config:** `nvMakeVersion`, `nvVersionMajor`, `nvVersionMinor`, `nvVersionPatch`; bit layout differs from standard Vulkan helper macros.
- **Dependencies:** `nvapi_private.h`.
- **Integration role:** Ensures NVAPI-facing code uses NVIDIA’s expected version bit packing.
- **Risks / study notes:** Easy to confuse with `VK_MAKE_API_VERSION` semantics; keep callsites explicit about which encoding they need.

