# Research: sources/multimedia/pipewire/spa/include/spa/support/plugin-loader.h

Source group: `group-025561-3bfa134a95a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/include/spa/support/cpu.h`
- **Purpose:** Defines SPA `CPU` support interface used to query/override CPU capabilities, core count, alignment, VM environment, and denormal handling.
- **Important symbols/config:** `struct spa_cpu`, `struct spa_cpu_methods` (`get_flags`, `force_flags`, `get_count`, `get_max_align`, `get_vm_type`, `zero_denormals`), per-arch flag bitmasks (`SPA_CPU_FLAG_*`), VM flags (`SPA_CPU_VM_*`), keys `SPA_KEY_CPU_FORCE`, `SPA_KEY_CPU_VM_TYPE`, `SPA_KEY_CPU_ZERO_DENORMALS`.
- **Dependencies:** `spa/utils/defs.h`, `spa/utils/hook.h`, `errno.h`; relies on SPA interface dispatch macros (`spa_api_method_r`).
- **Integration role:** Runtime feature negotiation point for DSP/audio code paths (SIMD selection, alignment-sensitive buffers, FTZ/DAZ behavior).
- **Risks:** Bit values are reused across architectures, so consumers must interpret flags in arch context; `vm_type_to_string()` expects single VM flag values (combinations map to `"unknown"`); forcing wrong flags can cause illegal instructions.
- **Study notes:** Method versioning is explicit (`SPA_VERSION_CPU_METHODS=2`); wrappers include fallback error codes (`-ENOTSUP`) enabling optional implementation.

## `sources/multimedia/pipewire/spa/include/spa/support/dbus.h`
- **Purpose:** Abstracts DBus access behind SPA interfaces and provides managed connection wrappers with lifecycle events.
- **Important symbols/config:** `struct spa_dbus`, `enum spa_dbus_type`, `struct spa_dbus_connection` (`get`, `destroy`, `add_listener`), connection events (`destroy`, `disconnected`), `spa_dbus_get_connection()`.
- **Dependencies:** Includes `spa/support/loop.h`; uses SPA hooks/listener infrastructure (`spa_hook`).
- **Integration role:** Lets PipeWire/SPA components obtain session/system/starter DBus connections tied to host loop context.
- **Risks:** Returned raw DBus handle may be invalidated before async `disconnected`; caller must ref or handle teardown safely. API doc references DBusError but method signature does not expose it directly.
- **Study notes:** Connection wrapper version is `1` (adds listeners), while top-level dbus methods stay at version `0`.

## `sources/multimedia/pipewire/spa/include/spa/support/i18n.h`
- **Purpose:** Minimal gettext-style translation interface (`text`/`ntext`) for SPA components.
- **Important symbols/config:** `struct spa_i18n`, `struct spa_i18n_methods`, `spa_i18n_text()`, `spa_i18n_ntext()`.
- **Dependencies:** `spa/utils/hook.h`, `spa/utils/defs.h`; SPA method-dispatch macros.
- **Integration role:** Optional localization layer for plugin/user-facing strings while preserving defaults when no translator exists.
- **Risks:** Fallback behavior returns original msgid/plural; if caller assumes ownership/mutability of returned strings, bugs can occur.
- **Study notes:** `SPA_FORMAT_ARG_FUNC(2)` annotates format-awareness for tooling; null-safe wrapper macros avoid hard failure when interface absent.

## `sources/multimedia/pipewire/spa/include/spa/support/log-impl.h`
- **Purpose:** Provides a simple default `spa_log` backend implementation writing formatted messages to `stderr`.
- **Important symbols/config:** `spa_log_impl_logtv/logt/logv/log`, `SPA_LOG_IMPL_DEFINE`, `SPA_LOG_IMPL_INIT`, `SPA_LOG_IMPL`.
- **Dependencies:** `stdio.h`, `spa/utils/type.h`, `spa/support/log.h`.
- **Integration role:** Drop-in logger for components that need a concrete `spa_log` implementation without external logging stack.
- **Risks:** Fixed-size buffers (`text[512]`, `location[1024]`) truncate long messages; direct `stderr` output may be unsuitable for realtime-sensitive paths; level index assumes valid enum range.
- **Study notes:** Topic formatting is lightweight; `topic_init` is noop, so topic-level customization must come from higher-level logger implementations.

## `sources/multimedia/pipewire/spa/include/spa/support/log.h`
- **Purpose:** Core logging interface, levels, topic model, compatibility shims, and registration macros for plugin log topics.
- **Important symbols/config:** `enum spa_log_level`, `struct spa_log`, `struct spa_log_methods` (v0/v1 compatibility), `struct spa_log_topic`, `spa_log_logt`/`spa_log_logtv` fallback behavior, topic auto-registration macros, keys `SPA_KEY_LOG_*`.
- **Dependencies:** `stdarg.h`, `spa/utils/type.h`, `spa/utils/defs.h`, `spa/utils/hook.h`.
- **Integration role:** Standard logging contract across SPA plugins/hosts; supports host-controlled filtering and topic discovery (`SPA_LOG_TOPIC_ENUM_NAME`).
- **Risks:** Macro-heavy call path can hide control flow; if `log` is NULL, logging is silently disabled; section-based topic registration may vary by toolchain/linker behavior.
- **Study notes:** Designed for ABI evolution: v1 methods (`logt/logtv`) fall back to v0 (`log/logv`) automatically.

## `sources/multimedia/pipewire/spa/include/spa/support/loop.h`
- **Purpose:** Defines event-loop abstraction, loop control, cross-thread invocation, and helper source creation APIs.
- **Important symbols/config:** `struct spa_loop`, `spa_source`, `spa_loop_methods` (`add/update/remove_source`, `invoke`, `locked`), `spa_loop_control_methods` (enter/leave/iterate/check/lock/unlock/wait/signal/accept), `spa_loop_utils_methods` (io/idle/event/timer/signal sources).
- **Dependencies:** `errno.h`, `spa/utils/defs.h`, `spa/utils/hook.h`, `spa/support/system.h`.
- **Integration role:** Central concurrency/scheduling substrate used by transports, IO watchers, timers, and inter-thread messaging.
- **Risks:** `invoke(block=true)` can deadlock; hooks cannot self-remove safely during callbacks; many methods require loop-thread or locked-context discipline.
- **Study notes:** Strong versioning (`LoopControl` v2 adds synchronization/time funcs); wrappers consistently return `-ENOTSUP` when optional methods are missing.

## `sources/multimedia/pipewire/spa/include/spa/support/plugin-loader.h`
- **Purpose:** Interface for dynamically loading/unloading SPA plugin handles by factory name.
- **Important symbols/config:** `struct spa_plugin_loader`, `struct spa_plugin_loader_methods` (`load`, `unload`), wrappers `spa_plugin_loader_load/unload`.
- **Dependencies:** `spa/utils/hook.h`, `spa/utils/dict.h`.
- **Integration role:** Host-level indirection for plugin discovery/instantiation without exposing loader backend details.
- **Risks:** Ownership/lifetime rules for returned `spa_handle*` are implicit; unload error handling is minimal (`int` only).
- **Study notes:** Pairs with `plugin.h` factory model; `info` dict is the main configuration injection path.

## `sources/multimedia/pipewire/spa/include/spa/support/plugin.h`
- **Purpose:** Fundamental SPA plugin ABI: handles, factories, support injection, and factory enumeration entrypoint.
- **Important symbols/config:** `struct spa_handle` (`get_interface`, `clear`), `struct spa_handle_factory` (`get_size`, `init`, `enum_interface_info`), `spa_support`/`spa_support_find`, `spa_handle_factory_enum_func_t`, `SPA_HANDLE_FACTORY_ENUM_FUNC_NAME`, metadata keys `SPA_KEY_FACTORY_*`, `SPA_KEY_LIBRARY_NAME`.
- **Dependencies:** `errno.h`, `spa/utils/defs.h`, `spa/utils/hook.h`, `spa/utils/dict.h`.
- **Integration role:** Core contract enabling hosts to instantiate plugins, request interfaces by type, and provide dependencies (e.g., logger, loop).
- **Risks:** C ABI requires strict struct/version compatibility; incorrect size/init handling can corrupt memory; `spa_support_find` is linear scan (fine for small sets, not large).
- **Study notes:** `spa_handle_factory_enum` is declared as plugin entrypoint; alternate implementations can share same logical factory name.

## `sources/multimedia/pipewire/spa/include/spa/support/system.h`
- **Purpose:** Abstracts low-level system primitives (read/write/ioctl/close, clock, pollfd, timerfd, eventfd, signalfd).
- **Important symbols/config:** `struct spa_system`, `struct spa_system_methods`, event flags (`SPA_IO_*`), fd flags (`SPA_FD_*`), `struct spa_poll_event`.
- **Dependencies:** `time.h`, `errno.h`, `sys/types.h`, `spa/utils/defs.h`, `spa/utils/hook.h`.
- **Integration role:** Portability and testability layer for loop implementations and realtime components; decouples higher layers from direct libc/syscall usage.
- **Risks:** Semantics may differ per backend/platform despite uniform API; packed `spa_poll_event` on `__x86_64__` can create ABI assumptions.
- **Study notes:** Uses `spa_api_method_fast_r` heavily, suggesting hot-path intent; version `1` indicates matured but still extensible ABI.

## `sources/multimedia/pipewire/spa/include/spa/support/thread.h`
- **Purpose:** Thread utility interface for thread creation/join and realtime priority management.
- **Important symbols/config:** Opaque `struct spa_thread`, `struct spa_thread_utils`, methods `create`, `join`, `get_rt_range`, `acquire_rt`, `drop_rt`; keys `SPA_KEY_THREAD_NAME`, `SPA_KEY_THREAD_STACK_SIZE`, `SPA_KEY_THREAD_AFFINITY`, `SPA_KEY_THREAD_CREATOR`, `SPA_KEY_THREAD_RESET_ON_FORK`.
- **Dependencies:** `string.h`, `errno.h`, `spa/utils/defs.h`, `spa/utils/hook.h`, `spa/utils/dict.h`.
- **Integration role:** Centralizes thread policy tuning via property dicts so hosts/modules can coordinate realtime behavior consistently.
- **Risks:** Realtime acquisition can fail due to permissions/cgroup limits; affinity/creator props are platform-specific and may silently degrade portability.
- **Study notes:** API is intentionally small; property dict is the extensibility mechanism instead of expanding function signatures.

