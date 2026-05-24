# Research: sources/gaming/mangohud/src/loaders/loader_nvctrl.cpp

Source group: `group-017905-68a53bdeae66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/mangohud/src/loaders/loader_dbus.cpp`
- **Purpose:** Runtime loader for `libdbus` symbols, supporting either `dlopen` or link-time (`DT_NEEDED`) modes via compile-time macros.
- **Important symbols/configuration:** `libdbus_loader::Load`, `CleanUp`, `loaded_`; macro guards `LIBRARY_LOADER_DBUS_H_DLOPEN` vs `..._DT_NEEDED`; extensive function-pointer binding with `dlsym`.
- **Dependencies:** `dlopen/dlsym/dlclose`, `<dbus/dbus.h>` types/symbol names, `spdlog` for error logging.
- **Integration role:** Decouples MangoHud DBus features from hard runtime dependency; caller can probe availability and degrade gracefully.
- **Risks:**
  - `connection_read_write_dispatch` is cast using `decltype(connection_read_write)` instead of its own type, likely signature mismatch risk.
  - `DT_NEEDED` path sets only a subset of declared DBus pointers; several declared members remain uninitialized if used.
  - `CleanUp` nulls only a subset of loaded pointers (e.g., misses `connection_add_filter`, `connection_read_write_dispatch`, `connection_remove_filter`, `message_get_*`), leaving stale values.
  - Constructor does not initialize pointer members; safety depends on always calling `Load` and checking `IsLoaded`.
- **Study notes:** Compare this file against actual call sites to confirm which DBus methods are truly used; likely generated/manual drift.

## FILE: `sources/gaming/mangohud/src/loaders/loader_dbus.h`
- **Purpose:** Declares DBus loader class and function-pointer surface.
- **Important symbols/configuration:** `#define LIBRARY_LOADER_DBUS_H_DLOPEN` hard-selects dynamic loading in this header; public pointer members mirror DBus C API.
- **Dependencies:** `<dbus/dbus.h>`, `<dlfcn.h>`, C++ string.
- **Integration role:** Shared ABI contract for DBus access without direct symbol calls.
- **Risks:** Public raw function pointers plus partial initialization/cleanup patterns can allow accidental use of indeterminate or stale pointers.
- **Study notes:** Header includes pointers for functions not fully handled in `DT_NEEDED`/cleanup paths; keep implementation/header in strict sync.

## FILE: `sources/gaming/mangohud/src/loaders/loader_glx.cpp`
- **Purpose:** Loads GLX entry points at runtime from `libGL.so.1` (or `glxtrace.so` in debug).
- **Important symbols/configuration:** Global `glx_loader glx`; uses `real_dlopen/real_dlsym` and `glXGetProcAddress` to resolve most functions.
- **Dependencies:** OpenGL GLX stack, custom `real_dlsym` layer, `spdlog`.
- **Integration role:** Central runtime GLX dispatch used by overlay/hook paths for context/swap interception.
- **Risks:**
  - `CleanUp(bool unload)` ignores `unload` and does not store/close library handle, so no real unloading.
  - Some optional function checks are commented out (`CreateContextAttribs*`, `SwapBuffersMscOML`), so feature availability varies silently.
  - Load path returns `true` when already loaded (different from some other loaders), so lifecycle semantics differ across loaders.
- **Study notes:** Verify call sites handle missing optional GLX symbols defensively.

## FILE: `sources/gaming/mangohud/src/loaders/loader_glx.h`
- **Purpose:** Declares GLX loader interface and symbol table.
- **Important symbols/configuration:** Function pointers for context management, swap, interval extensions; `Load()` with no library-name parameter.
- **Dependencies:** `gl/gl.h`, `<dlfcn.h>`.
- **Integration role:** Type-safe indirection layer for GLX API usage.
- **Risks:** No stored `void*` handle field in class, matching cpp behavior where unloading is effectively unsupported.
- **Study notes:** `CreateContextAttribs` is typed as `glXCreateContextAttribsARB`; validate intent for core vs ARB symbol usage.

## FILE: `sources/gaming/mangohud/src/loaders/loader_nvctrl.cpp`
- **Purpose:** Runtime loader for NVIDIA XNVCtrl API (`libXNVCtrl.so.0`) plus singleton accessor.
- **Important symbols/configuration:** `get_libnvctrl_loader()` static shared instance; `RTLD_NODELETE`; macro dual-path (`DLOPEN`/`DT_NEEDED`).
- **Dependencies:** `dl*`, XNVCtrl symbols, `spdlog` (debug on failure).
- **Integration role:** Optional NVIDIA control-plane metrics/features without hard dependency.
- **Risks:**
  - `CleanUp` resets only `XNVCTRLQueryVersion` and `XNVCTRLQueryAttribute`, not all loaded pointers.
  - `DT_NEEDED` path assigns only two symbols; others declared in header may remain unset.
  - Constructor initializes only `loaded_`; pointer initialization relies on successful `Load`.
- **Study notes:** This appears partially maintained; check whether only two functions are currently consumed.

## FILE: `sources/gaming/mangohud/src/loaders/loader_nvctrl.h`
- **Purpose:** Declares NVCTRL loader API and singleton accessor.
- **Important symbols/configuration:** `#define LIBRARY_LOADER_NVCTRL_H_DLOPEN`; pointer members for six XNVCtrl calls.
- **Dependencies:** `<X11/Xlib.h>`, `"NVCtrl/NVCtrlLib.h"`, `<memory>`, `<dlfcn.h>`.
- **Integration role:** Encapsulates optional vendor-specific control/telemetry entry points.
- **Risks:** Public pointer members and partial cleanup/assignment in cpp can expose invalid state to callers.
- **Study notes:** Header/cpp mismatch suggests either incomplete generation or legacy symbol set drift.

## FILE: `sources/gaming/mangohud/src/loaders/loader_nvml.cpp`
- **Purpose:** Generated runtime loader for NVIDIA NVML (`libnvidia-ml.so.1`) with singleton accessor.
- **Important symbols/configuration:** Marked generated; resolves many NVML telemetry/power/process APIs; `RTLD_NODELETE`; `DLOPEN`/`DT_NEEDED` compile switches.
- **Dependencies:** NVML headers/types, `dl*`, `spdlog`.
- **Integration role:** Primary NVIDIA GPU metrics backend for MangoHud when NVML is available.
- **Risks:**
  - Likely bug: after loading `nvmlDeviceGetCurrentClocksThrottleReasons`, check is `if (!nvmlErrorString)` instead of checking the newly loaded symbol.
  - `CleanUp` nulls only part of the loaded function set (omits `nvmlDeviceGetMemoryInfo`, `nvmlDeviceGetClockInfo`, `nvmlErrorString`, `nvmlDeviceGetPowerUsage`, `nvmlDeviceGetPowerManagementLimit`, etc.).
  - As generated code, fixes should be made in generator, not only here, to avoid regeneration loss.
- **Study notes:** Audit generator (`generate_library_loader.py`) for systemic validation/cleanup template defects.

## FILE: `sources/gaming/mangohud/src/loaders/loader_nvml.h`
- **Purpose:** Generated declaration for NVML loader class and singleton accessor.
- **Important symbols/configuration:** `USE_SYSTEM_NVML` toggle between system/local header; aliases `nvmlProcessInfo_v1_t`; `LIBRARY_LOADER_NVML_H_DLOPEN`.
- **Dependencies:** NVML API headers, `<memory>`, `<dlfcn.h>`.
- **Integration role:** Defines function-pointer contract used by NVML metrics codepaths.
- **Risks:** Large public pointer surface increases impact of partial initialization/cleanup bugs in cpp.
- **Study notes:** Because file is generated, consistency checks should happen at generator/template level.

## FILE: `sources/gaming/mangohud/src/loaders/loader_x11.cpp`
- **Purpose:** Runtime loader for core X11 functions with singleton accessor `get_libx11()`.
- **Important symbols/configuration:** Loads `libX11.so.6` with `RTLD_NODELETE`; resolves display/input/geometry/extension helpers.
- **Dependencies:** X11 ABI, `dl*`, `spdlog`.
- **Integration role:** Optional X11 interaction layer (keyboard shortcuts, display queries, extension checks) without link-time hard bind.
- **Risks:**
  - `CleanUp` does not null `XDefaultScreen` though it is loaded.
  - Parameterized constructor calls `Load` directly and does not explicitly initialize `loaded_`/members first (relies on in-class initializers in header; currently present).
- **Study notes:** Lower complexity than other loaders; good candidate to use as reference style if cleanup completeness is fixed.

## FILE: `sources/gaming/mangohud/src/loaders/loader_x11.h`
- **Purpose:** Declares X11 loader class and singleton getter.
- **Important symbols/configuration:** In-class initializers (`library_ = nullptr`, `loaded_ = false`) reduce uninitialized-state risk compared to other loaders.
- **Dependencies:** `<X11/Xlib.h>`, `<memory>`, `<dlfcn.h>`.
- **Integration role:** Shared typed wrapper for runtime X11 symbol calls.
- **Risks:** Public pointers still require strict `IsLoaded()` discipline by callers.
- **Study notes:** This header is comparatively safer due to default member initialization; similar pattern could be propagated to other loader headers.

