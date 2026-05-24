# Research: sources/graphics/mesa/.gitlab-ci/common/capture-devcoredump.sh

Source group: `group-020556-6b584588b514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/.gitlab-ci/common/capture-devcoredump.sh`
- **Purpose:** Background poller that captures the first GPU crash artifact (`devcoredump` or i915 error state) into CI artifacts, then exits.
- **Important symbols/config:**
  - `RESULTS_DIR/first.devcore`, `RESULTS_DIR/first.i915_error_state`
  - Poll interval `sleep 10`
  - i915 “empty” state heuristic: file size `25` bytes (assumes “No error state collected” payload)
- **Dependencies:** `find`, `cp`, `mktemp`, `stat`, sysfs paths under `/sys/devices/...`.
- **Integration role:** Launched in background by `init-stage2.sh`; `cleanup` is called before artifact tar/upload to avoid write/read races.
- **Risks:**
  - Infinite loop until success; if no crash appears, process runs for full job lifetime.
  - Size-based empty-state detection is brittle if kernel output changes.
  - Intentional unquoted word-splitting could misbehave on unusual paths.
- **Study notes:** Verify why direct reads are avoided for i915 error files (likely one-shot/consuming semantics) and whether a content check is safer than fixed size.

### `sources/graphics/mesa/.gitlab-ci/common/init-stage1.sh`
- **Purpose:** Early bootstrapping for test DUTs: mount core pseudo-filesystems, set DNS/hosts, sync time, normalize `/dev/fd`.
- **Important symbols/config:**
  - `FARM=vmware` switches DNS to `192.19.189.10`; otherwise `8.8.8.8`.
  - Optional host alias: `NFS_SERVER_IP -> caching-proxy`.
  - NTP retries: `ntpdig -sS pool.ntp.org` up to 3 tries, non-fatal.
- **Dependencies:** root mount privileges, `findmnt`, `mount`, `ntpdig`.
- **Integration role:** Stage-1 initializer before higher-level CI/test scripts.
- **Risks:**
  - Overwrites `/etc/resolv.conf` unconditionally.
  - Hardcoded DNS choices may be environment-sensitive.
- **Study notes:** Check whether later stages depend on additional network setup or if this script is expected to be idempotent across reruns.

### `sources/graphics/mesa/.gitlab-ci/common/init-stage2.sh`
- **Purpose:** Main pre-test orchestration: environment setup, hardware tuning, optional display server launch, test execution, and post-test artifact upload.
- **Important symbols/config:**
  - Process lifecycle: `BACKGROUND_PIDS` + `trap cleanup INT TERM EXIT`.
  - Env/bootstrap: sources `/dut-env-vars.sh`, `set-job-env-vars.sh`, then `$SCRIPTS_DIR/setup-test-env.sh`.
  - Install/layout normalization: symlink `/install` to `$CI_PROJECT_DIR/install`.
  - Runtime paths: `LD_LIBRARY_PATH`, `LIBGL_DRIVERS_PATH`, `PATH`, `XDG_CACHE_HOME`.
  - Driver pruning with `MESA_LOADER_DRIVER_OVERRIDE` (`extglob` remove non-selected DRI modules).
  - Performance knobs: `HWCI_FREQ_MAX`, `FREEDRENO_HANGCHECK_MS`, KVM enable via `HWCI_ENABLE_X86_KVM`.
  - Display mode controls: `HWCI_START_XORG` vs `HWCI_START_WESTON` (mutually exclusive).
  - Test dispatch: `$HWCI_TEST_SCRIPT ${HWCI_TEST_ARGS}` with captured `EXIT_CODE`.
  - Optional S3 upload: `S3_RESULTS_UPLOAD` via `ci-fairy`.
- **Dependencies:** kernel/sysfs debug interfaces, `modprobe`, `zramctl`, `mkswap/swapon`, Xorg/weston stack, scripts under `/install/common`.
- **Integration role:** Central CI executor coordinating helper scripts (`intel-gpu-freq.sh`, `kdl.sh`, `capture-devcoredump.sh`, `weston.sh`) and final result signaling (`hwci: mesa: exit_code:`).
- **Risks:**
  - Aggressive environment/device mutation (governors, autosuspend, module loading) can vary by platform.
  - `rm /install/lib/dri/!($MESA_LOADER_DRIVER_OVERRIDE)_dri.so` can fail dangerously if override is wrong/missing.
  - Several operations rely on hardcoded sysfs paths (e.g., `/sys/kernel/debug/dri/128/...`).
  - Weston/Xorg waits can stall if readiness condition never appears.
- **Study notes:** Track which sourced helpers define `section_*` and timing functions; validate assumptions for non-Intel/non-MSM/non-freedreno boards.

### `sources/graphics/mesa/.gitlab-ci/common/intel-gpu-freq.sh`
- **Purpose:** CLI utility to inspect/set Intel GPU frequencies (i915/Xe), optionally set CPU max frequency percentage, and run a throttling detector.
- **Important symbols/config:**
  - Xe detection: checks `/sys/class/drm/card*/device/tile0`.
  - Sysfs patterns:
    - i915: `gt_*_freq_mhz`
    - Xe: `device/tile0/gt0/freq0/*_freq`
  - Key functions: `identify_intel_gpu`, `read_freq_info`, `set_freq_min/max`, `detect_throttling`, `set_cpu_freq_max`.
  - Options: `-g`, `-s`, `-r`, `-m`, `-d/--detect-thrott`, `--cpu-set-max`, `--dry-run`.
  - Throttle detector PID file: `/tmp/thrott-detect.pid`.
- **Dependencies:** Intel DRM sysfs, CPU cpufreq/pstate sysfs, `watch`, root write access to sysfs.
- **Integration role:** Called by `init-stage2.sh` to lock GPU to a percentage and cap CPU max to reduce thermal variance in CI.
- **Risks:**
  - Heavy use of `eval`/word-splitting and broad shellcheck suppressions increase robustness risk.
  - Assumes card indices 0..15 and specific sysfs layout.
  - Frequent background detector can become stale if PID file handling fails.
- **Study notes:** Compare behavior on Xe-only systems and verify whether 50 MHz rounding still matches all platforms.

### `sources/graphics/mesa/.gitlab-ci/common/kdl.sh`
- **Purpose:** Launches thermal/telemetry monitor (`ci-kdl`) and writes continuous JSON samples.
- **Important symbols/config:**
  - Gate: `/ci-kdl/bin/activate` must exist.
  - Args: `--output-file=${RESULTS_DIR}/kdl.json`, `--log-level=WARNING`, `--num-samples=-1` (infinite).
- **Dependencies:** Python venv at `/ci-kdl`, executable `/ci-kdl/bin/ci-kdl`, `RESULTS_DIR`.
- **Integration role:** Started in background from `init-stage2.sh`; terminated by shared cleanup trap.
- **Risks:** Infinite sampling by design; relies on external install and writable results directory.
- **Study notes:** Confirm schema/consumer of `kdl.json` in downstream reporting.

### `sources/graphics/mesa/.gitlab-ci/common/weston.ini`
- **Purpose:** Minimal Weston config for headless CI with XWayland enabled.
- **Important symbols/config:**
  - `[core] backend=headless-backend.so`, `xwayland=true`, `idle-time=0`
  - `[xwayland] path=/usr/local/bin/Xwayland`
- **Dependencies:** Weston headless backend plugin and Xwayland at fixed path.
- **Integration role:** Consumed by `weston.sh` when `HWCI_START_WESTON` is set.
- **Risks:** Hardcoded Xwayland path may mismatch distro/image layout.
- **Study notes:** Validate whether test jobs rely on idle-time disabled to prevent compositor sleep behavior.

### `sources/graphics/mesa/.gitlab-ci/common/weston.sh`
- **Purpose:** Starts Weston headless session for CI and blocks until X11 socket is ready.
- **Important symbols/config:**
  - `DISPLAY=:0`
  - `WAYLAND_DISPLAY=wayland-0`
  - Weston log: `$RESULTS_DIR/weston.log`
  - Uses colocated config: `weston.ini` via `CI_COMMON_DIR`.
- **Dependencies:** `weston` binary, writable `/tmp/.X11-unix`, `RESULTS_DIR`.
- **Integration role:** Sourced/executed by `init-stage2.sh` for Wayland+Xwayland test environments.
- **Risks:**
  - Readiness loop has no timeout (`while [ ! -S /tmp/.X11-unix/X0 ]; do sleep 1; done`).
  - Global `DISPLAY` export can affect subsequent tooling unexpectedly.
- **Study notes:** Check whether Weston startup failures are surfaced clearly in job logs before loop hang.

