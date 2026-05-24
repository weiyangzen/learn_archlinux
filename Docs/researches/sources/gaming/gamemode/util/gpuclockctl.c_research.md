# Research: sources/gaming/gamemode/util/gpuclockctl.c

Source group: `group-017852-de5bfa0e6c8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/gamemode/util/cpucorectl.c`
- **Purpose**: CLI helper to online/offline CPU cores by writing `'1'`/`'0'` to `/sys/devices/system/cpu/cpuN/online`.
- **Important symbols/config**:
  - `write_state(path, state)`: low-level sysfs write.
  - `set_state(cpulist, state)`: parses CPU ranges via `parse_cpulist(...)`, applies per core, groups contiguous success logs.
  - `log_state(...)`: logs parked/unparked ranges.
  - CLI: `cpucorectl online CPULIST` or `offline CPULIST`.
- **Dependencies**:
  - `common-cpu.h` (`parse_cpulist`), `common-logging.h`.
  - Linux sysfs CPU hotplug interface.
- **Integration role**: privileged utility likely invoked by GameMode daemon/scripts to temporarily park/unpark selected cores.
- **Risks**:
  - Uses `strncmp(argv[1], "online", 6)` / `"offline",7`; prefix-matching could accept extra trailing chars.
  - Core 0 write failures are silently tolerated (intentional) but may hide policy mismatch.
  - `snprintf` checks only `<0`, not truncation.
- **Study notes**:
  - Return semantics are non-uniform (`0`, `-1`, `1`), but `main` only checks truthiness.
  - Logging is success-range oriented, useful for auditability of applied subset.

### `sources/gaming/gamemode/util/cpugovctl.c`
- **Purpose**: get/set CPU frequency governor across all discovered governor sysfs files.
- **Important symbols/config**:
  - `set_gov_state(value)`: enumerates governor paths and writes `value\n`.
  - `main`: `get` prints `get_gov_state()`, `set VALUE` requires root.
- **Dependencies**:
  - `common-governors.h` (`fetch_governors`, `get_gov_state`, `MAX_GOVERNORS`, `MAX_GOVERNOR_LENGTH`).
  - `common-logging.h`, Linux cpufreq sysfs nodes.
- **Integration role**: thin privileged actuator for daemon policy transitions (performance/powersave etc.).
- **Risks**:
  - Partial failure model: continues on open failure; may leave mixed governors.
  - `strncmp(...,3)` allows prefix forms (e.g. `getter`).
  - No validation that `value` is supported by each CPU policy.
- **Study notes**:
  - Failing `fprintf` sets failure status, but open failures currently only log and continue without flipping `retval`.

### `sources/gaming/gamemode/util/gpuclockctl.c`
- **Purpose**: get/set GPU tuning state for NVIDIA (via `nvidia-settings`) and AMD (via DRM sysfs).
- **Important symbols/config**:
  - NVIDIA attrs/constants: `GPUGraphicsClockOffset`, `GPUMemoryTransferRateOffset`, `GPUPowerMizerMode`, `GPUPerfModes`.
  - AMD path template: `"/sys/class/drm/card%ld/device/%s"`.
  - `get_gpu_index_id_nv(...)`: maps DRM card index to NVIDIA X driver GPU index by scanning existing DRM cards/vendors.
  - `get_gpu_state_nv` / `set_gpu_state_nv`: supports two modes via `nv_per_profile_editable` (`1` per perf-level, `0` all levels).
  - `get_gpu_state_amd` / `set_gpu_state_amd`: reads/writes `power_dpm_force_performance_level`.
  - CLI form: `gpuclockctl DEVICE get [NV_PER_PROFILE_EDITABLE]` or `set ...`.
- **Dependencies**:
  - `common-gpu.h` (`GameModeGPUInfo`, `GPU_VALUE_MAX`, vendor enum, `gamemode_get_gpu_vendor`).
  - `common-external.h` (`run_external_process`) for invoking `nvidia-settings`.
  - `common-logging.h`, sysfs, X11 env (`DISPLAY`, `XAUTHORITY`) for NVIDIA.
- **Integration role**: central GPU performance control utility for GameMode’s vendor-specific boost logic.
- **Risks**:
  - Heavy dependence on `nvidia-settings` output format parsing (`; perf=%ld`) and X session environment.
  - `main` accepts `argc >= 4 && <= 7` for `set`, but NVIDIA path reads `argv[4]`; insufficient arg validation edge exists.
  - AMD path currently only toggles performance level; manual OC flow intentionally TODO.
  - Multiple `snprintf` calls don’t check truncation, only indirect behavior.
- **Study notes**:
  - Good handling of sparse DRM card indices (`drm_card_exists`) avoids noisy sysfs access.
  - `nv_per_profile_editable` behavioral branch is key to understanding compatibility across driver capabilities.

### `sources/gaming/gamemode/util/meson.build`
- **Purpose**: declares util executables and installs them into `path_libexecdir`.
- **Important symbols/config**:
  - Targets: `cpugovctl`, `gpuclockctl`, `cpucorectl`, `procsysctl`, `platprofctl`, `x3dmodectl`.
  - Shared dependency: `link_daemon_common`.
  - `install: true`, `install_dir: path_libexecdir` for all.
- **Dependencies**:
  - Meson build system, project-provided `link_daemon_common` and path variables.
- **Integration role**: packages runtime helper binaries used by daemon/service workflows.
- **Risks**:
  - Any ABI/API drift in `link_daemon_common` impacts all utilities simultaneously.
- **Study notes**:
  - Build layout implies these helpers are internal libexec-style tools, not necessarily user-facing CLI commands.

### `sources/gaming/gamemode/util/platprofctl.c`
- **Purpose**: get/set platform profile (e.g., firmware/platform performance profile) via shared profile helpers.
- **Important symbols/config**:
  - `set_profile_state(value)`: writes `value\n` to `profile_path`.
  - `main`: `get` prints `get_profile_state()`, `set VALUE` requires root.
- **Dependencies**:
  - `common-profile.h` (`profile_path`, `get_profile_state`).
  - `common-logging.h`, sysfs/proc path behind profile abstraction.
- **Integration role**: privileged platform-profile actuator for GameMode transitions.
- **Risks**:
  - Prefix command matching via `strncmp(...,3)` as in other utils.
  - No pre-validation of accepted profile strings; kernel/firmware rejects at write-time.
- **Study notes**:
  - Minimal wrapper design keeps policy/lookup logic centralized in `common-profile`.

### `sources/gaming/gamemode/util/procsysctl.c`
- **Purpose**: write selected `/proc/sys` tunables; currently only `split_lock_mitigate`.
- **Important symbols/config**:
  - `write_value(key, value)`: generic file write with ENOENT-soft handling.
  - `splitlock_path` from `common-splitlock.h`.
  - CLI: `procsysctl split_lock_mitigate VALUE`.
- **Dependencies**:
  - `common-splitlock.h`, `common-logging.h`, root privileges.
- **Integration role**: constrained sysctl writer used for targeted mitigation tuning under GameMode policy.
- **Risks**:
  - Only one key supported; user-facing error string says “can by any of” (minor typo).
  - ENOENT is non-logged in helper; absence may be silent unless caller checks return.
- **Study notes**:
  - Intentional whitelist model limits arbitrary `/proc/sys` mutation surface.

### `sources/gaming/gamemode/util/x3dmodectl.c`
- **Purpose**: get/set AMD X3D V-Cache mode (`frequency` vs `cache`) via kernel driver sysfs node.
- **Important symbols/config**:
  - `X3D_MODE_GLOB_PATTERN` to locate dynamic sysfs path.
  - `find_x3d_mode_path()`: caches first matched path in static `x3d_mode_path`.
  - `get_x3d_mode()`: returns mode string or `"unavailable"`/`"error"`.
  - `set_x3d_mode(value)`: validates against allowed literals then writes.
- **Dependencies**:
  - `glob(3)`, filesystem access, `common-logging.h`, root for set.
  - AMD driver path `/sys/bus/platform/drivers/amd_x3d_vcache/*/amd_x3d_mode`.
- **Integration role**: hardware-specific helper for toggling X3D cache/frequency bias during mode switches.
- **Risks**:
  - Caches first glob result; if topology/path changes during runtime, stale path possible.
  - Fixed valid values assume driver interface stability.
  - `get` returns sentinel strings on failure; callers must handle non-mode outputs.
- **Study notes**:
  - Discovery-on-demand + caching reduces repeated glob overhead while keeping startup simple.

