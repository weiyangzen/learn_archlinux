# Research: sources/gaming/wine/dlls/win32u/sysparams.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/win32u/sysparams.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/win32u/sysparams.c/chunk-e9399002c383-00001-of-00002_research.md` |
| 2 | 262144-301856 | `Docs/researches/chunks/sources/gaming/wine/dlls/win32u/sysparams.c/chunk-e9399002c383-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e9399002c383-00001-of-00002`

## `sources/gaming/wine/dlls/win32u/sysparams.c` (chunk `0-262144`, partial file)

### Purpose
Implements a large part of Wine `win32u` system-parameter and display-configuration behavior:
- Display device discovery/cache (GPU/source/monitor), registry projection, and monitor topology sync with wineserver.
- Mode enumeration/change (`EnumDisplaySettings`, `ChangeDisplaySettings`, `QueryDisplayConfig` family).
- DPI awareness context handling and coordinate mapping across logical/system/raw DPI spaces.
- SystemParametersInfo (SPI) registry-backed settings (mouse/keyboard/UI effects/fonts/colors/accessibility/etc).

### Important symbols and configuration
- Global display state:
  - `gpus`, `sources`, `monitors`, `display_lock`, `monitor_update_serial`, `last_query_display_time`.
  - Device model structs: `struct gpu`, `struct source`, `struct monitor`, `struct edid_monitor_info`.
- Registry roots/paths:
  - `devicemap_video_keyA`, `enum_keyA`, `control_keyA`, `config_keyA`, `directx_keyA`.
  - Many device property keys (`devpropkey_*`, `devpkey_*`) used to emulate Windows device metadata.
- Display init/update pipeline:
  - `lock_display_devices()` -> `update_display_cache_from_registry()` or driver path (`update_display_devices()`).
  - `device_manager` callbacks: `add_gpu`, `add_source`, `add_monitor`, `add_modes`.
  - Fallback path: `default_update_display_devices()`.
- DPI/mapping core:
  - `get_thread_dpi_awareness_context()`, `set_thread_dpi_awareness_context()`, `get_system_dpi()`.
  - `map_dpi_rect/region/point`, `map_rect_raw_to_virt`, `map_rect_virt_to_raw`.
  - Monitor helpers: `monitor_get_dpi`, `monitor_get_rect`, `monitor_get_info`.
- Mode handling:
  - `find_display_mode()`, `source_get_full_mode()`, `apply_display_settings()`.
  - Virtual/physical mode handling: `WINE_ENUM_PHYSICAL_SETTINGS`, `get_virtual_modes()`, `emulate_modeset`.
- SPI storage framework:
  - Generic entry union `sysparam_all_entry` + typed handlers (`get_*_entry`, `set_*_entry`, `init_*_entry`).
  - Entry macros (`UINT_ENTRY`, `BOOL_ENTRY`, `TWIPS_ENTRY`, `FONT_ENTRY`, etc).
  - Large static entry table for defaults and `NtUserSystemParametersInfo()` action dispatch.

### Dependencies
- Internal Wine subsystems:
  - `ntuser_private.h`, `ntgdi_private.h`, wineserver request macros, `user_driver` callbacks.
  - Registry wrappers (`reg_*`, `query_reg_*`, `set_reg_*`) and NT APIs (`NtCreateMutant`, `NtQueryKey`, etc).
- Graphics/display APIs:
  - GDI (`NtGdi*`), D3DKMT bridge calls (`NtGdiDdDDIOpenAdapterFromLuid`), display config structs.
- Threading:
  - `pthread_mutex` + interlocked refcounting for shared caches and object lifetime.
- External probe inputs:
  - Vulkan/OpenGL GPU info lists (`get_vulkan_gpus`, `get_opengl_gpus`) merged into device inventory.

### Integration role
- Acts as the central bridge between:
  - Host/user-driver display enumeration,
  - Windows-compatible registry/device model,
  - wineserver monitor state,
  - user32/win32 app-facing APIs (DPI, monitor APIs, SPI, display mode APIs).
- Ensures a process sees stable Windows-like device identities (GUID/LUID/path mapping) and persisted settings.

### Risks / fragile areas
- Concurrency complexity:
  - Multiple locks (`display_lock`, `display_dc_lock`, `user_mutex`) and mutable global lists; ordering mistakes could deadlock/race.
- Registry schema coupling:
  - Behavior depends on exact key/value formats; mismatches can break monitor/source reconstruction.
- Partial/stub semantics:
  - Several APIs are semi-stubbed or approximate (e.g., `QueryDisplayConfig` limited behavior, fixed defaults, synthetic timing data).
- Mode/DPI correctness:
  - Many coordinate transforms and virtual/physical mode interactions; regressions likely in mixed-DPI/multi-monitor/fullscreen edge cases.
- Large switch-based SPI handling:
  - Easy to introduce inconsistencies between get/set/init, mirror keys, and Win32 expectations.

### Study notes
- Follow lifecycle first: `sysparams_init()` -> `lock_display_devices()` -> cache build -> API readers (`EnumDisplay*`, monitor APIs, SPI).
- For display bugs, inspect:
  - `source->current` vs `source->physical`,
  - `is_detached_mode()`,
  - `monitor_get_dpi()` and `map_monitor_rect()`.
- For setting persistence bugs, inspect:
  - `save_entry()` (`SPIF_UPDATEINIFILE` vs volatile branch),
  - mirror-key writes,
  - per-type conversions (twips, fonts, yes/no).
- This chunk ends mid-function (`get_system_metrics`), so full metric/SPI behavior is incomplete without chunk 2.

### Chunk 2: `chunk-e9399002c383-00002-of-00002`

## `sources/gaming/wine/dlls/win32u/sysparams.c` (CHUNK `chunk-e9399002c383-00002-of-00002`)

**Purpose (in this chunk)**  
Implements core Win32U system-parameter behaviors: system metrics resolution (including DPI-aware variants), system color object caching, process/thread DPI context helpers, thread detach cleanup, generic `NtUserCall*Param` dispatchers, display-config query handling, and D3DKMT GPU adapter enumeration/open helpers.

**Important symbols / configuration paths**
- `get_system_metrics(...)`: large `SM_*` switch for dynamic/static metrics; pulls from registry-like entries (`get_entry`) and SPI queries.
- `get_system_metrics_for_dpi(index, dpi)`: DPI-specific metric path using `NtUserSystemParametersInfoForDpi` and `get_entry_dpi`.
- `get_sys_color`, `get_sys_color_brush`, `get_sys_color_pen`, `get_55aa_brush`: lazy-create/cached GDI objects with interlocked publish.
- `NtUserGetDoubleClickTime`, `NtUserSetSysColors`: user-facing sysparam APIs; `SetSysColors` broadcasts `WM_SYSCOLORCHANGE` and forces redraw.
- DPI awareness:
  - `NtUserSetProcessDpiAwarenessContext` (single-set semantics via `InterlockedCompareExchange`)
  - `NtUserGetProcessDpiAwarenessContext`
  - `NtUserCallOneParam_SetThreadDpiAwarenessContext` dispatch.
- Thread/process state:
  - `thread_detach`, `is_exiting_thread`, `exiting_thread_id`
  - `NtUserGet/SetProcessDefaultLayout`.
- Dispatcher entrypoints:
  - `NtUserCallNoParam`, `NtUserCallOneParam`, `NtUserCallTwoParam`.
- Display config and GPU plumbing:
  - `NtUserDisplayConfigGetDeviceInfo` (multiple packet types; several semi-stubs/FIXMEs)
  - `NtGdiDdDDIEnumAdapters2`, `NtGdiDdDDIEnumAdapters`, `NtGdiDdDDIOpenAdapterFromDeviceName`
  - `get_gpu_uuid_from_luid`, `get_gpu_info_from_uuid`.

**Dependencies and external integration**
- Win32/Wine internals: `NtUserSystemParametersInfo*`, `NtGdi*`, `RtlSetLastWin32Error`, `NtCompareObjects`, `send_message_timeout`, `NtUserRedrawWindow`.
- Display subsystem globals/helpers: `gpus`, `sources`, `monitors`, `lock_display_devices()/unlock_display_devices()`, monitor/gpu structs and EDID metadata.
- Driver callbacks: `user_driver->pBeep()`, `user_driver->pThreadDetach()`.
- Synchronization: `InterlockedCompareExchange*`, `ReadNoFence`.
- Text/metrics helpers: `get_text_metr_size`, `get_display_dc`, `release_display_dc`.

**Behavioral notes**
- Many metrics are derived from other metrics and SPI values; some are hardcoded (`SM_CXBORDER = 1`, `SM_NETWORK = 3` with FIXME).
- Cursor size is quantized to `{32,48,64}` after DPI mapping.
- `NtUserDisplayConfigGetDeviceInfo` supports key packet types (source/target names, preferred mode, adapter name, advanced color info) but marks some paths as semi-stub/unimplemented.
- Adapter enumeration opens adapters by LUID, returns handles, and rolls back opened handles on partial failure.

**Risks / potential edge cases**
- Multiple `FIXME`/semi-stub branches can diverge from Windows behavior (toolbars in max metrics, IME/RTL/tablet/media/HDR details, packet types).
- Metric computations mix hardcoded fallbacks and live SPI data; compatibility-sensitive apps may observe discrepancies.
- `thread_detach` assumes orderly teardown; misuse around `exiting_thread_id` could affect lifecycle-sensitive paths.
- Display enumeration has fixed temporary capacity (`current_gpus[34]`), with truncation warning.
- Device-name parsing in `NtGdiDdDDIOpenAdapterFromDeviceName` is strict and ASCII-oriented; unusual names may fail.

**Study notes**
- Compare `get_system_metrics` vs `get_system_metrics_for_dpi` to map which `SM_*` indices are DPI-special-cased vs fallback.
- Track all `FIXME` sites here as likely compatibility backlog.
- For graphics stack understanding, follow call chain: `EnumAdapters2` -> `OpenAdapterFromLuid` -> adapter handle lifecycle.
- For UI behavior debugging, pair this file with entry storage (`get_entry`/`set_entry`) and monitor/device topology population code.
