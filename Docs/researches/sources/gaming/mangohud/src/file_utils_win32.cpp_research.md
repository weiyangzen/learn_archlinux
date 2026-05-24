# Research: sources/gaming/mangohud/src/file_utils_win32.cpp

Source group: `group-017899-7ce78c1b6d36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/mangohud/src/amdgpu.cpp`
- **Purpose:** Linux AMD GPU sampler; reads `/sys/bus/pci/devices/<pci>/gpu_metrics` and hwmon/sysfs nodes, then feeds overlay-ready `metrics`.
- **Important symbols/configuration:** `AMDGPU::get_instant_metrics`, `get_samples_and_copy`, `metrics_polling_thread`, `get_sysfs_metrics`; version branches for `format_revision` 1/2/3; `IS_VALID_METRIC`; `TEMP_HOTSPOT_BIT` quirk; `METRICS_SAMPLE_COUNT` averaging macros.
- **Dependencies:** `amdgpu.h` metric structs/macros, `cpuStats.ReadcpuTempFile`, `GPU_fdinfo`, `Throttling`, `overlay params`, `spdlog`, sysfs/hwmon files.
- **Integration role:** Core producer for AMD/APU load/power/clock/temp/throttle data used by overlay and logging paths.
- **Risks:** Raw `reinterpret_cast` parsing of kernel structs (ABI drift risk), partial fallback heuristics, thread lifetime/file-handle ownership complexity, and per-device quirks (e.g., Vangogh core clock override).
- **Study notes:** Verify lock discipline around `metrics`; check whether all opened sysfs `FILE*` are closed on teardown; compare supported revisions (v2.4 exists in header but not parsed here).

### FILE: `sources/gaming/mangohud/src/amdgpu.h`
- **Purpose:** AMDGPU interface + wire-format structs for multiple `gpu_metrics` revisions and shared metric aggregation macros.
- **Important symbols/configuration:** `gpu_metrics_v1_3`, `v2_1..v2_4`, `v3_0`, `amdgpu_common_metrics`, `amdgpu_files`, `UPDATE_METRIC_*`, `V3_THROTTLING_DELTA`.
- **Dependencies:** `gpu_metrics_util.h`, `overlay_params.h`, `gpu.h`, `gpu_fdinfo.h` (non-test), threading primitives.
- **Integration role:** Contract between low-level parser (`amdgpu.cpp`) and higher-level overlay metric consumers.
- **Risks:** Macro-heavy math (type/overflow/readability risks), duplicated kernel layout structs require strict sync with upstream definitions.
- **Study notes:** Audit for unused struct revisions and ensure per-field unit assumptions (mW, centi-C, MHz) stay consistent with parser math.

### FILE: `sources/gaming/mangohud/src/battery.cpp`
- **Purpose:** Battery sampler from `/sys/class/power_supply`, computing charge %, discharge power (W), and estimated remaining time.
- **Important symbols/configuration:** `BatteryStats::numBattery`, `update`, `getPercent`, `getPower`, `getTimeRemaining`; fallback chains (`charge_*`, `energy_*`, `capacity`).
- **Dependencies:** `ghc::filesystem`, `fstream`, `spdlog`.
- **Integration role:** Supplies laptop battery telemetry to overlay/global battery singleton `Battery_Stats`.
- **Risks:** Hard limit of two batteries via header arrays; early `return 0` if any battery state is `Charging/Unknown/Full`; `stof` parse failures are not guarded.
- **Study notes:** Check multi-battery semantics and moving-average behavior of `current_now_vec` (shared rolling buffer across updates).

### FILE: `sources/gaming/mangohud/src/battery.h`
- **Purpose:** `BatteryStats` data model/API declaration.
- **Important symbols/configuration:** public fields `battPath[2]`, `state[2]`, `current_now_vec`, and outputs `current_watt/current_percent/remaining_time`.
- **Dependencies:** STL string/vector.
- **Integration role:** Global singleton interface (`extern Battery_Stats`) for overlay-side battery reads.
- **Risks:** Fixed-size arrays and mostly-public mutable state make invariants weak.
- **Study notes:** Consider encapsulating state and replacing fixed-size arrays with vectors.

### FILE: `sources/gaming/mangohud/src/blacklist.cpp`
- **Purpose:** Process/engine blacklist gate to disable MangoHud in launchers/helpers or incompatible contexts.
- **Important symbols/configuration:** static `blacklist`, `blacklist_engine`, `get_proc_name`, `check_blacklisted`, `is_blacklisted(force_recheck)`, `add_blacklist`.
- **Dependencies:** `file_utils` (`get_exe_path`, `get_wine_exe_name`, basename), `spdlog`, STL.
- **Integration role:** Queried by config/load path to skip per-app behavior for blocked processes.
- **Risks:** Exact-string matching is brittle; global mutable state (`global_proc_name`, `global_engine_name`) is non-thread-safe.
- **Study notes:** Confirm expected casing/extension behavior for Wine and Linux process names.

### FILE: `sources/gaming/mangohud/src/blacklist.h`
- **Purpose:** Blacklist API surface.
- **Important symbols/configuration:** `is_blacklisted`, `add_blacklist`, extern globals for proc/engine names.
- **Dependencies:** STL string.
- **Integration role:** Used by config and runtime logic to gate overlay behavior.
- **Risks:** Exposed globals invite uncontrolled writes.
- **Study notes:** Prefer accessor APIs over shared mutable globals.

### FILE: `sources/gaming/mangohud/src/config.cpp`
- **Purpose:** Config discovery + parsing into `overlay_params`.
- **Important symbols/configuration:** `parseConfigLine`, `enumerate_config_files`, `parseConfigFile`, `get_program_name`, `MANGOHUD_CONFIGFILE`.
- **Dependencies:** `file_utils`, `string_utils::trim`, `HUDElements.options`, blacklist check.
- **Integration role:** Early initialization path that populates runtime overlay options and selected config path.
- **Risks:** Search precedence is reverse-iterated and non-obvious; simple `key=value` parser with limited validation.
- **Study notes:** Document actual precedence order and verify whether `/etc` vs user config ordering is intended.

### FILE: `sources/gaming/mangohud/src/config.h`
- **Purpose:** Config parser declarations.
- **Important symbols/configuration:** `parseConfigFile`, `get_program_name`, `parseConfigLine`.
- **Dependencies:** `overlay_params`, STL/unordered_map.
- **Integration role:** Shared entry points for config loading.
- **Risks:** Header depends on `unordered_map` type in signature; include discipline matters.
- **Study notes:** Keep parser API minimal; consider hiding line parser if only internal.

### FILE: `sources/gaming/mangohud/src/control.cpp`
- **Purpose:** Socket-based runtime control channel (toggle HUD/logging/FCAT).
- **Important symbols/configuration:** `parse_command`, `process_char` (`:cmd=param;` protocol), `control_send`, `control_client_check`, `process_control_socket`.
- **Dependencies:** Mesa socket wrappers (`os_socket_*`), `overlay`, `logger`, version constants.
- **Integration role:** Remote control path for MangoHud clients/tools.
- **Risks:** Static parse buffers/state are global per-process; `control_send` only appends `;` when param exists (protocol edge case for paramless commands).
- **Study notes:** Validate interoperability with clients that send/expect paramless commands.

### FILE: `sources/gaming/mangohud/src/cpu.cpp`
- **Purpose:** CPU telemetry backend (usage %, per-core MHz, temp, power, core-type labeling).
- **Important symbols/configuration:** `calculateCPUData`, `CPUStats::Init/UpdateCPUData/UpdateCoreMhz/UpdateCpuTemp/UpdateCpuPower/GetCpuFile/InitCpuPowerData`; multi-source power backends (`k10temp`, `zenpower`, `zenergy`, `rapl`, `amdgpu`, `xgene`).
- **Dependencies:** `/proc` and `/sys` files, `file_utils`, `string_utils`, `gpu` global list, `overlay_params`.
- **Integration role:** Main CPU data producer consumed by overlay widgets and possibly logger.
- **Risks:** Many sensor-path heuristics, retry/partial-init behavior, and multiple parsing paths with sparse error recovery.
- **Study notes:** Test across Intel/AMD/ARM + laptops/APUs; verify fallback from `scaling_cur_freq` to `/proc/cpuinfo` behavior over long runs.

### FILE: `sources/gaming/mangohud/src/cpu.h`
- **Purpose:** CPU data structures + `CPUStats` class interface.
- **Important symbols/configuration:** `CPUData`, `CPUPowerData*` polymorphic types, power source enum, core-type maps (`intel_cores`, `arm_cores`).
- **Dependencies:** timing helper, `gpu.h`, STL.
- **Integration role:** Shared contract for CPU telemetry and cross-platform implementations.
- **Risks:** Large mutable state and many responsibilities in one class.
- **Study notes:** Keep power-source ownership rules clear (destructors close `FILE*`).

### FILE: `sources/gaming/mangohud/src/cpu_win32.cpp`
- **Purpose:** Windows-specific minimal CPU usage implementation.
- **Important symbols/configuration:** `CPUStats::UpdateCPUData` using `GetSystemTimes`; `ReadcpuTempFile` hardcoded false.
- **Dependencies:** Win32 API.
- **Integration role:** Platform fallback for non-Linux builds.
- **Risks:** Very limited coverage (no temp/power/per-core), includes unused constants/buffers.
- **Study notes:** Treat as stub-level backend; feature parity is intentionally low.

### FILE: `sources/gaming/mangohud/src/dbus.cpp`
- **Purpose:** D-Bus manager for MPRIS media metadata tracking and GameMode status query.
- **Important symbols/configuration:** metadata parsers (`parse_song_data`, `parse_mpris_properties`), `dbus_manager::init/select_active_player/filter_signals/gamemode_enabled`, global `main_metadata`.
- **Dependencies:** `dbus_helpers`, `dbus_info`, dynamically loaded libdbus wrapper.
- **Integration role:** Async event source for media ticker/status in overlay.
- **Risks:** Complex state transitions around active player/owner changes; depends on dynamic loader and runtime session bus availability.
- **Study notes:** Validate player selection policy when multiple players exist and playback state flips rapidly.

### FILE: `sources/gaming/mangohud/src/dbus_helpers.h`
- **Purpose:** Thin C++ wrappers around low-level `DBusMessage` and iterators with type helpers.
- **Important symbols/configuration:** `dbus_type_traits`, `DBusMessageIter_wrap`, `DBusMessage_wrap`, variant resolution, typed argument append.
- **Dependencies:** `loader_dbus`, `spdlog`, DBus C API semantics.
- **Integration role:** Core utility layer used by `dbus.cpp`.
- **Risks:** Type classification bug surface is high-impact (e.g., signed/unsigned checks); template/runtime mismatch can trigger traps in debug.
- **Study notes:** Audit `is_unsigned()` logic and all stringify paths against DBus type IDs.

### FILE: `sources/gaming/mangohud/src/dbus_info.h`
- **Purpose:** D-Bus metadata structures and `dbus_manager` class declaration (gated by `HAVE_DBUS`).
- **Important symbols/configuration:** `metadata`, `mutexed_metadata`, `Service` flags, `DBusSignal` table, manager lifecycle APIs.
- **Dependencies:** `loader_dbus`, STL threading/containers.
- **Integration role:** Public header for D-Bus-backed overlay features.
- **Risks:** Compile-time feature gating can create platform divergence; signal table currently only MPRIS hooks enabled.
- **Study notes:** Ensure callers handle `HAVE_DBUS` absence cleanly.

### FILE: `sources/gaming/mangohud/src/device.cpp`
- **Purpose:** Detects battery-reporting peripherals (gamepads/mouse/keyboard) and builds display entries.
- **Important symbols/configuration:** globals (`device_data`, counters, flags), `device_update(params)`, `device_info()`, path-pattern matching (`gip`, `xpadneo`, `sony_controller`, etc.).
- **Dependencies:** `/sys/class/power_supply`, `overlay_params.device_battery`, filesystem/ifstream.
- **Integration role:** Populates device battery widgets for overlay.
- **Risks:** Heavy global mutable state; sorting inside loop; hardcoded naming/patterns and two-category booleans may drift with kernel driver naming.
- **Study notes:** Re-check locking and per-update reset semantics (`check_gamepad/check_mouse/device_found` lifecycle).

### FILE: `sources/gaming/mangohud/src/device.h`
- **Purpose:** Device battery structs and API declarations.
- **Important symbols/configuration:** `device_batt` fields, extern globals, `device_update`, `device_info`.
- **Dependencies:** `overlay_params`, STL.
- **Integration role:** Shared contract for peripheral battery subsystem.
- **Risks:** `device_batt` booleans are not value-initialized in struct definition.
- **Study notes:** Consider explicit defaults to avoid undefined display states.

### FILE: `sources/gaming/mangohud/src/elfhacks.c`
- **Purpose:** Runtime ELF introspection/hooking helpers (find objects/symbols, iterate/patch PLT relocations).
- **Important symbols/configuration:** `eh_find_obj`, `eh_init_obj`, `eh_find_sym(_gnu_hash/_hash)`, `eh_set_rel`, `eh_iterate_rel`, `ABS_ADDR`.
- **Dependencies:** `dl_iterate_phdr`, ELF headers, dynamic section parsing.
- **Integration role:** Low-level utility for symbol resolution/patching in-process.
- **Risks:** Architecture/libc conditional address math, fragile assumptions about dynamic sections/tables, and direct relocation writes.
- **Study notes:** Validate behavior on non-glibc and newer ELF layouts; strong candidate for targeted tests.

### FILE: `sources/gaming/mangohud/src/fcat.h`
- **Purpose:** FCAT overlay color-strip helper for frame capture analysis.
- **Important symbols/configuration:** `fcatoverlay::sequence` 16-color pattern, `get_next_color`, `get_overlay_corners`, `fcat_screen_edge`, `fcat_overlay_width`.
- **Dependencies:** ImGui types, `overlay_params`, `swapchain_stats`.
- **Integration role:** Generates deterministic on-screen markers for external FCAT tools.
- **Risks:** Hardcoded modulo-16 assumption and orientation logic complexity.
- **Study notes:** Confirm corner math for rotated displays and ultrawide/multi-monitor setups.

### FILE: `sources/gaming/mangohud/src/fex.cpp`
- **Purpose:** Reads FEX-Emu shared-memory stats for emulation load, hot threads, and event counts.
- **Important symbols/configuration:** SHM structs (`fex_stats_header`, `fex_thread_stats`), `init_shm`, `update_fex_stats`, `check_shm_update_necessary`, architecture-specific capability/cycle-counter helpers.
- **Dependencies:** POSIX SHM/mmap/stat, atomics, `HUDElements.g_gamescopePid`, SIMD copy path.
- **Integration role:** Optional telemetry backend when running under FEX emulation.
- **Risks:** ABI-version lock (`FEX_STATS_VERSION`), weak-atomic/barrier assumptions, and sample-period math sensitivity.
- **Study notes:** Verify load/event-rate calculations across long sample intervals and SHM growth/remap events.

### FILE: `sources/gaming/mangohud/src/fex.h`
- **Purpose:** Public FEX telemetry API and event-rate helper type.
- **Important symbols/configuration:** `fex_event_counts`, `fex_status`, `fex_load_data`, `fex_max_thread_loads`, `update_fex_stats`.
- **Dependencies:** chrono, STL, `HAVE_FEX`.
- **Integration role:** Header consumed by HUD elements to render FEX status/graphs.
- **Risks:** `fex_event_counts::account` second-average formula should be reviewed for unit correctness.
- **Study notes:** Add unit tests for `Count()/Avg()` behavior at different sampling cadences.

### FILE: `sources/gaming/mangohud/src/file_utils.cpp`
- **Purpose:** Linux file/process utility layer (path reads, directory listing, env dirs, Wine executable detection, library-presence checks).
- **Important symbols/configuration:** `ls`, `file_exists`, `read_symlink`, `get_exe_path`, `get_wine_exe_name`, `get_config_dir/get_data_dir`, `lib_loaded`.
- **Dependencies:** POSIX fs/syscalls, `ghc::filesystem`, `string_utils`, `spdlog`.
- **Integration role:** Shared infrastructure for config, blacklist, sensor discovery, and runtime detection.
- **Risks:** `/proc` traversal in `lib_loaded` can be expensive; some APIs use rvalue-reference signatures (`const std::string&&`) atypically.
- **Study notes:** Review API signatures for ergonomics and potential accidental moves/copies.

### FILE: `sources/gaming/mangohud/src/file_utils.h`
- **Purpose:** Declarations for filesystem/process utility helpers.
- **Important symbols/configuration:** `LS_FLAGS`, `ls`, path/env helpers, `lib_loaded`, string-normalization helpers.
- **Dependencies:** STL regex/vector/string, `ghc::filesystem`.
- **Integration role:** Common header used across many subsystems.
- **Risks:** Platform split behavior is large (Linux full implementation vs Win32 stubs).
- **Study notes:** Keep callers robust to stubbed return values on non-Linux.

### FILE: `sources/gaming/mangohud/src/file_utils_win32.cpp`
- **Purpose:** Win32 placeholder implementations for file utils.
- **Important symbols/configuration:** Most functions return empty/false/no-op.
- **Dependencies:** minimal STL.
- **Integration role:** Allows cross-platform build completion where features are Linux-only.
- **Risks:** Silent false/empty returns can hide unsupported behavior if not guarded.
- **Study notes:** Audit call sites for explicit platform checks before relying on these results.

### FILE: `sources/gaming/mangohud/src/font.cpp`
- **Purpose:** Builds ImGui font atlas (primary/text/secondary/small) with optional custom TTF and merged ForkAwesome icons.
- **Important symbols/configuration:** `create_fonts`, glyph range flags (`FG_*`), `font_scale/font_size/font_file*`, fallback to embedded default font.
- **Dependencies:** ImGui, `file_utils::file_exists`, embedded icon/font data headers.
- **Integration role:** UI typography bootstrap for the overlay.
- **Risks:** Font fallback/glyph-range interplay can produce missing glyphs; size coupling logic is non-trivial.
- **Study notes:** Test multilingual glyph-range options and mixed custom/default font combinations.

### FILE: `sources/gaming/mangohud/src/font_default.h`
- **Purpose:** C-compatible accessor for embedded default compressed TTF data.
- **Important symbols/configuration:** `GetDefaultCompressedFontDataTTFBase85()`.
- **Dependencies:** none beyond C/C++ linkage guards.
- **Integration role:** Used by `font.cpp` fallback path.
- **Risks:** None significant in header itself.
- **Study notes:** Keep ABI stable (`const char*` lifetime is static storage).

### FILE: `sources/gaming/mangohud/src/font_unispace.c`
- **Purpose:** Stores embedded Base85-compressed default font payload and exposes it via accessor.
- **Important symbols/configuration:** `ttf_compressed_data_base85` static blob; `GetDefaultCompressedFontDataTTFBase85`.
- **Dependencies:** `font_default.h`.
- **Integration role:** Removes runtime font-file dependency for default overlay rendering.
- **Risks:** Large static binary payload increases binary size; changing blob requires careful regeneration.
- **Study notes:** Treat as generated asset; avoid manual edits.

