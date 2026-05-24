# Research: sources/gaming/gamemode/example/gamemode.ini

Source group: `group-017848-afc4a7c6c521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamemode/example/gamemode.ini`

**Purpose**
Example `gamemode.ini` showing how GameMode daemon behavior can be tuned for CPU/GPU scheduling, power profiles, process priority, filtering, supervisor control, and lifecycle hooks.

**Important symbols / configuration**
- `[general]`
  - `reaper_freq=5`: periodic daemon maintenance interval.
  - `desiredgov`, `defaultgov`: CPU governor on enter/exit.
  - `desiredprof`: platform profile target on enter.
  - `igpu_desiredgov`, `igpu_power_threshold`: switch governor based on iGPU/CPU power ratio.
  - `softrealtime`: optional `SCHED_ISO` behavior (`auto|on|off`), default shown as `off`.
  - `renice`, `ioprio`: CPU niceness and IO priority adjustment.
  - `inhibit_screensaver`, `disable_splitlock`: runtime system toggles.
- `[filter]`
  - `whitelist`, `blacklist`: client admission controls.
- `[gpu]`
  - `apply_gpu_optimisations`: explicit consent gate for risky GPU tuning.
  - NVIDIA knobs: `nv_powermizer_mode`, core/mem offsets, per-profile editing.
  - AMD knob: `amd_performance_level`.
- `[cpu]`
  - `park_cores`, `pin_cores`: affinity/parking behavior.
  - AMD X3D mode switching: `amd_x3d_mode_desired/default`.
- `[supervisor]`
  - supervisor allow/deny lists and `require_supervisor`.
- `[custom]`
  - `start`/`end` shell hooks and `script_timeout`.

**Dependencies**
- Depends on GameMode daemon parsing this INI and underlying kernel/sysfs/driver capabilities.
- Some options require group membership (`gamemode`) and compatible hardware/driver support.

**Integration role**
- Acts as a deployable example config (`meson.build` installs it to system config dir), intended as a template for system integrators and packagers.

**Risks**
- Unsafe GPU settings can damage/stress hardware (explicitly warned in comments).
- Misconfigured governors/priority/affinity can hurt non-game workloads or system responsiveness.
- Typos/inconsistent comments (e.g., `defaultgov` comment near platform profile) can mislead operators.
- Supervisor and custom script settings can broaden privilege/control surface.

**Study notes**
- Treat this as a feature map: most options are commented to document capability boundaries and prerequisites.
- Good reference for understanding GameMode’s policy scope beyond simple “performance mode” toggling.

---

## `sources/gaming/gamemode/example/main.c`

**Purpose**
Minimal client example showing lifecycle use of GameMode: request start, run workload, request end.

**Important symbols / configuration**
- `gamemode_request_start()`: enters GameMode for current process/client.
- `gamemode_request_end()`: explicit teardown (optional in some flows, but demonstrated).
- `gamemode_error_string()`: retrieves error detail for logging.
- `sleep(10)`: placeholder for game runtime.

**Dependencies**
- `#include "gamemode_client.h"`: GameMode client API.
- Standard C libs: `stdio.h`, `stdlib.h`, `unistd.h`.

**Integration role**
- Serves as sample app for developers integrating GameMode into game launch/runtime logic.
- Built by Meson target `gamemode-simulate-game`.

**Risks**
- Uses blocking `sleep` as simulation only; not representative of real event loops.
- Hard-fails on start/end API errors; production clients may need fallback behavior.
- No retry/backoff or daemon availability checks beyond API return code.

**Study notes**
- Canonical “happy path” API usage.
- Error handling pattern is straightforward and useful for first integration tests.

---

## `sources/gaming/gamemode/example/meson.build`

**Purpose**
Build/install recipe for the example program and example config file.

**Important symbols / configuration**
- `executable('gamemode-simulate-game', ...)`
  - Source: `main.c`
  - Dependency: `gamemode_dep`
  - `install: true`, `install_dir: path_bindir`
- `install_data(files('gamemode.ini'), install_dir: path_sysconfdir)`

**Dependencies**
- Meson build system variables/objects from parent project:
  - `gamemode_dep`, `path_bindir`, `path_sysconfdir`.

**Integration role**
- Connects example sources into the project build and ensures artifacts land in expected runtime locations (binary dir + system config dir).

**Risks**
- Installing example config into system config dir may conflict with local admin expectations if used unmodified.
- Assumes parent build defines dependency/path variables correctly.

**Study notes**
- Useful reference for consumers packaging GameMode examples.
- Demonstrates clean split between executable installation and config data installation.

