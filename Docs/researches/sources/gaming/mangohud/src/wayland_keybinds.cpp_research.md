# Research: sources/gaming/mangohud/src/wayland_keybinds.cpp

Source group: `group-017902-ce4ee11e9d9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/src/overlay_params.cpp`
- **Purpose:** Central config parser/normalizer for MangoHud overlay; merges defaults, presets, env (`MANGOHUD_CONFIG`), optional config file, then publishes immutable runtime snapshot.
- **Important symbols/config:** `parse_overlay_config`, `parse_overlay_env`, `set_param_defaults`, `set_parameters_from_options`, `presets`, `parse_preset_config`, atomic global `g_params`, `config_mtx/config_cv/config_ready`, many `parse_*` adapters (colors, keybinds, FPS limit, Vulkan present mode).
- **Dependencies:** `overlay_params.h`, `config.*` parsing helpers, `hud_elements`, `blacklist`, DBus/MPRIS hooks, `fpsLimiter`, `fpsMetrics`, `xkbcommon` (X11/Wayland), Mesa socket helpers, Vulkan enums.
- **Integration role:** Feeds both rendering (layout/colors/fonts/present mode) and runtime control (keybinds, control socket, logging, limiter, GPU selection). Builds `HUDElements.options` ordering used for non-legacy layout.
- **Risks:** fixed-size `char key[256], value[256]` in `parse_string` with no bounds guard; several `stoi/stoul` parses lack exception handling; `get_params()` spin-waits until config exists; macro-generated parsing can hide option collisions/ordering effects.
- **Study notes:** Read in order: defaults → env/config merge → preset flow → post-processing (color conversion, width/font derivation, Vulkan present mode override) → atomic publication.

## `sources/gaming/mangohud/src/overlay_params.h`
- **Purpose:** Declares full overlay config schema and macro list (`OVERLAY_PARAMS`) used to generate option enums/names and parser wiring.
- **Important symbols/config:** `OVERLAY_PARAMS` macro, `overlay_param_enabled`, `overlay_params` struct (feature flags + typed config + `fex_stats`/`ftrace` sub-options), `overlay_transfer_function`, `get_params()`.
- **Dependencies:** Vulkan core types (`VkPresentModeKHR`), optional `FTrace::Tracepoint`, STL containers, condition variable/mutex globals.
- **Integration role:** Contract shared by parser, HUD composition, Vulkan hook path, notifier/logging, and keybind/control subsystems.
- **Risks:** Very large macro surface can introduce silent drift (name duplication/semantics mismatch); bool feature flags and value fields are split across `enabled[]` and typed members, easy to misuse.
- **Study notes:** Treat this as the authoritative option index; any new option requires updates across macro list, defaults, parse functions, and renderer consumers.

## `sources/gaming/mangohud/src/pci_ids.cpp`
- **Purpose:** Loads PCI vendor/device/subsystem descriptions from system `pci.ids` into global lookup map.
- **Important symbols/config:** global `pci_ids`, `parse_pciids()`, helper `get_uncommented_line()`, tab-depth parser (`vendor`/`device`/`subsys` levels).
- **Dependencies:** System files `/usr/share/hwdata/pci.ids` fallback `/usr/share/misc/pci.ids`, `spdlog`.
- **Integration role:** Enables richer GPU/vendor naming in overlay paths that identify hardware.
- **Risks:** Parsing is format-sensitive; minimal whitespace normalization; global mutable map has no synchronization; silently partial data if file format diverges.
- **Study notes:** Verify behavior against actual distro `pci.ids` variants; add trim/error counters if diagnostics are needed.

## `sources/gaming/mangohud/src/pci_ids.h`
- **Purpose:** Data model and API for PCI ID parsing.
- **Important symbols/config:** `subsys_device`, `device`, global `pci_ids`, `parse_pciids()`.
- **Dependencies:** STL `map/vector` and string/int types.
- **Integration role:** Shared lookup table for modules that need human-readable PCI names.
- **Risks:** Header exposes writable global state; consumers can mutate map unexpectedly.
- **Study notes:** Consider encapsulation if future thread-safety or lazy loading is required.

## `sources/gaming/mangohud/src/real_dlsym.c`
- **Purpose:** Resolves and wraps real `dlopen/dlsym/dlerror` to avoid self-interposition issues in injected/LD_PRELOAD contexts.
- **Important symbols/config:** `__dlopen/__dlsym/__dlerror` function pointers, `get_real_functions()`, debug envs `MANGOHUD_DEBUG_DLOPEN` / `MANGOHUD_DEBUG_DLSYM`, wrappers `real_dlopen`, `real_dlsym`, `real_dlerror`, `get_proc_address`.
- **Dependencies:** `elfhacks` symbol scanning, libc/libdl/musl loader naming patterns.
- **Integration role:** Foundational for dynamic hooking paths (Wayland/X11/Vulkan/OpenGL loader interactions).
- **Risks:** Hard process exit on resolution failure; wildcard library matching may be fragile across unusual runtimes.
- **Study notes:** If debugging injection failures, start here and enable debug env flags.

## `sources/gaming/mangohud/src/real_dlsym.h`
- **Purpose:** C/C++ compatible declarations for real dlsym wrappers.
- **Important symbols/config:** `real_dlopen`, `real_dlsym`, `get_proc_address`, `real_dlerror`, `EXPORT_C_` visibility helper.
- **Dependencies:** none beyond C ABI guards.
- **Integration role:** Shared interface used by hook modules needing safe symbol resolution.
- **Risks:** Minimal; correctness relies on `.c` implementation behavior.
- **Study notes:** Keep ABI stable because many hook paths may call these early during process startup.

## `sources/gaming/mangohud/src/shared_x11.cpp`
- **Purpose:** Lazily initializes a shared X11 `Display*` with RAII cleanup and basic display-server detection (`XORG` vs `XWAYLAND`).
- **Important symbols/config:** `init_x11()`, `get_xdisplay()`, static `display` unique_ptr with custom deleter, one-way `failed` latch.
- **Dependencies:** dynamic X11 loader (`loader_x11.h`), `HUDElements.display_server`, `DISPLAY` env.
- **Integration role:** Supplies X11 connection for features needing X server access and display-type reporting.
- **Risks:** `failed` prevents future retries if env/setup changes later; only checks `DISPLAY`, so early call timing matters.
- **Study notes:** Useful pivot when GPU stats/keybind behavior differs under XWayland vs native Xorg.

## `sources/gaming/mangohud/src/shared_x11.h`
- **Purpose:** Public interface for shared X11 display helpers.
- **Important symbols/config:** `init_x11()`, `get_xdisplay()`.
- **Dependencies:** `<X11/Xlib.h>`.
- **Integration role:** Small bridge for other modules requiring an initialized `Display*`.
- **Risks:** None beyond lifecycle assumptions in implementation.
- **Study notes:** Call `init_x11()` before consuming `get_xdisplay()`.

## `sources/gaming/mangohud/src/shell.cpp`
- **Purpose:** Lightweight persistent shell subprocess for executing commands and collecting output.
- **Important symbols/config:** `Shell::Shell` (pipe/fork/exec `/bin/sh` with `LD_PRELOAD` unset), `exec`, `writeCommand`, `readOutput`, `runtime` detection via `/run/pressure-vessel`.
- **Dependencies:** POSIX `pipe/fork/dup2/read/write/waitpid`, `string_utils::trim`, `spdlog`.
- **Integration role:** Backend utility for overlay features that execute external commands (`exec`-style HUD entries).
- **Risks:** `writeCommand` writes raw command without newline terminator; runtime prefix logic appears logged but not actually executed (prefix applied after write); nonblocking read + fixed 50ms delay can drop/partial-read output.
- **Study notes:** If command HUD output is flaky, inspect command framing/newline handling and runtime command path first.

## `sources/gaming/mangohud/src/shell.h`
- **Purpose:** Class definition for shell subprocess wrapper and global `shell` handle.
- **Important symbols/config:** `Shell` members (`to_shell/from_shell`, `shell_pid`, `runtime`, `success`), `setNonBlocking`, `exec`.
- **Dependencies:** POSIX fd/process headers.
- **Integration role:** Exposes command execution facility to higher-level HUD code.
- **Risks:** `success`/PID lifecycle must stay consistent with constructor early-failure paths.
- **Study notes:** Constructor/destructor behavior is critical for avoiding zombie/hanging shell processes.

## `sources/gaming/mangohud/src/string_utils.h`
- **Purpose:** Header-only string helpers used throughout parsing and formatting paths.
- **Important symbols/config:** `trim*`, `starts_with/ends_with`, case-insensitive `iequal`, `strip_prefix/suffix`, `str_tokenize`, numeric parse helpers, `trim_char`.
- **Dependencies:** STL string/algorithm/locale + C APIs (`sscanf`, `strlen`, `memmove`).
- **Integration role:** Core utility layer for config parsing (`overlay_params.cpp`) and general text handling.
- **Risks:** `std::isspace`/`std::toupper` called on `char` in some paths can be locale/signed-char sensitive; header `static` functions avoid ODR issues but duplicate code per TU.
- **Study notes:** `str_tokenize` drops empty tokens by design; keep that in mind for options where empties are meaningful.

## `sources/gaming/mangohud/src/timing.hpp`
- **Purpose:** Defines MangoHud clock abstraction backed by Mesa nanosecond timer.
- **Important symbols/config:** `MesaClock` (`rep=int64_t`, `period=std::nano`, `now()` uses `os_time_get_nano`), alias `using Clock = MesaClock`.
- **Dependencies:** `mesa/util/os_time.h`, `<chrono>`.
- **Integration role:** Provides consistent monotonic timing source across metrics/frame timing code.
- **Risks:** Assumes Mesa timer availability/semantics on target platform.
- **Study notes:** Good anchor when tracing frametime/fps metric timestamp origins.

## `sources/gaming/mangohud/src/vulkan.cpp`
- **Purpose:** Main Vulkan implicit layer hook: intercepts instance/device/swapchain/present paths, gathers stats, renders ImGui overlay, and applies user config overrides.
- **Important symbols/config:** object maps (`vk_object_to_data` + `FIND`), lifecycle structs (`instance_data/device_data/queue_data/swapchain_data/overlay_draw`), hooks (`overlay_CreateInstance/CreateDevice/CreateSwapchainKHR/QueuePresentKHR/...`), render pipeline setup, font upload/recreation, present-mode override logic.
- **Dependencies:** Vulkan loader/layer APIs, Mesa vk dispatch tables, ImGui/ImPlot helpers, overlay/HUD subsystems, blacklist, notifier, wayland hook, fps limiter, pci IDs, real dlsym.
- **Integration role:** Runtime core on Vulkan titles: config ingestion (`parse_overlay_config`), per-frame stats snapshot, keybind/control handling, draw submission/synchronization, swapchain color-space transfer handling.
- **Risks:** Global map + manual lifetime management is complex; many `FIND(...)` dereferences assume map presence; suspicious `new_instance_data(*pInstance)` occurs before `vkCreateInstance` fills output handle; heavy synchronization/queue-family transitions are error-prone under atypical apps.
- **Study notes:** Follow execution in this order: `CreateInstance` → `CreateDevice` → `CreateSwapchainKHR`/`setup_swapchain_data` → `QueuePresentKHR` (`before_present` → render) → destroy hooks. This gives the cleanest mental model.

## `sources/gaming/mangohud/src/wayland_hook.h`
- **Purpose:** Declares Wayland key/input tracking interface used by overlay keybind handling.
- **Important symbols/config:** global `wl_handle`, `init_wayland_data`, `wayland_data_unref`, `update_wl_queue`, `wayland_has_keys_pressed`, `has_wayland_display`.
- **Dependencies:** Wayland client headers, `KeySym` alias.
- **Integration role:** Decouples Vulkan/other paths from Wayland input implementation details.
- **Risks:** Global state surface; lifecycle correctness depends on implementation.
- **Study notes:** Pair with `wayland_keybinds.cpp` for actual behavior.

## `sources/gaming/mangohud/src/wayland_keybinds.cpp`
- **Purpose:** Implements Wayland display/seat/keyboard tracking and key-state detection for overlay hotkeys.
- **Important symbols/config:** `wayland_display` state struct, global `displays` map, listeners (`registry_listener`, `seat_listener`, `keyboard_listener`), `init_wayland_data`, `wayland_data_unref`, `wayland_has_keys_pressed`, `update_wl_queue`.
- **Dependencies:** Wayland client API, xkbcommon keymap/state APIs, mmap/FD handling, `real_dlopen`.
- **Integration role:** Enables compositor-friendly keybind detection where X11 key polling is unavailable.
- **Risks:** Resource teardown assumes objects exist; keymap path lacks robust error checks (`format`, `mmap` failures); erase-loop in `wayland_data_unref` can skip entries after erase.
- **Study notes:** Event queue dispatch (`update_wl_queue`) must run regularly or key states become stale.

## `sources/gaming/mangohud/src/winesync.h`
- **Purpose:** Detects Wine synchronization backend (winesync/esync/fsync/ntsync) for HUD reporting.
- **Important symbols/config:** `WineSync` class, `methods` map (internal key → display label), `determine_sync_variant`, `set_pid`, `valid`, `get_method`.
- **Dependencies:** `file_utils` helpers (`get_exe_path`, `lib_loaded`), `ghc::filesystem`, `spdlog`, HUD/overlay headers.
- **Integration role:** Adds context metric for Wine/Proton environments by inspecting process executable and loaded libs.
- **Risks:** Linux-only checks; method detection depends on library naming/loading timing; `inside_wine` latches false for non-preloader names.
- **Study notes:** Call `set_pid` on process changes; detection is stateful and not purely query-based.

