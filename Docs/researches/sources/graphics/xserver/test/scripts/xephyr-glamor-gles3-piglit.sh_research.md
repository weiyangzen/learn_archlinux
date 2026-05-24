# Research: sources/graphics/xserver/test/scripts/xephyr-glamor-gles3-piglit.sh

Source group: `group-022527-760b4cc6e88e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/test/scripts/build-travis-osx.sh`
- **Purpose:** CI/bootstrap script for building `xorg-server` on macOS (Travis-era), including installing XQuartz and running Meson build/tests.
- **Important symbols/config:** `XQUARTZ_VERSION=2.7.11`; environment setup (`PATH`, `PKG_CONFIG_PATH`, `ACLOCAL`, `CFLAGS/CXXFLAGS/OBJCFLAGS/LDFLAGS`); build mode switch via `$1` (`autotools` vs `meson`) for `xorgproto`.
- **Dependencies:** `wget`, `hdiutil`, `installer`, `git`, `autoreconf/configure/make` or `meson/ninja`, `sudo`, XQuartz package contents under `/opt/X11`.
- **Integration role:** Prepares macOS CI host with X11 headers/libs, installs newer `xorgproto`, then builds/tests xserver with Meson.
- **Risks:** Hardcoded legacy download host (`dl.bintray.com`) is likely dead; pinned old XQuartz version; requires privileged install; shell uses `[[ ... ]]` though shebang is `/bin/sh` (portability hazard).
- **Study notes:** Script reflects transitional build-system period (autotools + meson) and explicit ccache workaround for historical Travis macOS images.

## `sources/graphics/xserver/test/scripts/run-piglit.sh`
- **Purpose:** Main piglit test orchestrator: launches test session, generates summaries/HTML report, and maps results to CI exit status.
- **Important symbols/config:** Required env vars: `XTEST_DIR`, `PIGLIT_DIR`, `PIGLIT_RESULTS_DIR`, `XSERVER_DIR`, `XSERVER_BUILDDIR`, `SERVER_COMMAND`; skip semantics via `exit 77` for missing optional test deps.
- **Dependencies:** `simple-xinit`, `xinit-piglit-session.sh`, piglit CLI (`summary console/html`), `grep`, `cat`.
- **Integration role:** Common backend used by multiple server-mode wrappers (`xvfb`, `Xephyr`, `Xwayland`) so all share consistent reporting and pass/fail logic.
- **Risks:** Summary parsing is text-format dependent (`grep "^ *pass: *0$"` etc.); if piglit output format changes, status logic can misfire.
- **Study notes:** Distinguishes “skip” vs “hard fail” carefully to keep `make check` meaningful while still enforcing required output paths.

## `sources/graphics/xserver/test/scripts/xephyr-glamor-gles2-piglit.sh`
- **Purpose:** Run piglit against Xephyr in glamor GLES2 mode, hosted under Xvfb for headless environments.
- **Important symbols/config:** `PIGLIT_RESULTS_DIR=.../xephyr-glamor-gles2`; `SERVER_COMMAND` uses `Xephyr -glamor_gles2 -glamor-skip-present -noreset -schedMax 2000 -screen 1280x1024`; appends several `PIGLIT_ARGS -x ...` exclusions.
- **Dependencies:** Built `Xephyr`, built `Xvfb`, `simple-xinit`, shared `run-piglit.sh`.
- **Integration role:** Variant wrapper selecting one rendering backend/profile while delegating execution/reporting to shared piglit runner.
- **Risks:** Skipped tests can mask regressions; Travis skip (`TRAVIS_BUILD_DIR`) reduces CI coverage.
- **Study notes:** Uses two-level server setup (Xvfb host + Xephyr under test), which is a recurring pattern in headless graphics CI.

## `sources/graphics/xserver/test/scripts/xephyr-glamor-gles3-piglit.sh`
- **Purpose:** Intended GLES3-focused Xephyr piglit wrapper (parallel to GLES2 script).
- **Important symbols/config:** `PIGLIT_RESULTS_DIR=.../xephyr-glamor-gles3`; `SERVER_COMMAND` is still `-glamor_gles2`; same exclusion list as GLES2.
- **Dependencies:** Same as GLES2 variant (`Xephyr`, `Xvfb`, `simple-xinit`, `run-piglit.sh`).
- **Integration role:** Provides separate result bucket for another glamor profile in CI/test matrix.
- **Risks:** Configuration appears identical to GLES2 path except output dir, suggesting possible copy/paste or missing GLES3 flag differentiation.
- **Study notes:** Worth checking surrounding build/test metadata to confirm whether GLES3 behavior is actually selected elsewhere.

## `sources/graphics/xserver/test/scripts/xephyr-glamor-piglit.sh`
- **Purpose:** Run piglit against Xephyr using generic glamor mode (non-explicit GLES2 flag).
- **Important symbols/config:** `PIGLIT_RESULTS_DIR=.../xephyr-glamor`; `SERVER_COMMAND` uses `Xephyr -glamor ...`; same CI-driven exclusion list.
- **Dependencies:** Xephyr, Xvfb, `simple-xinit`, shared piglit runner script.
- **Integration role:** Baseline Xephyr+glamor test entry in the suite; complements GLES-specific wrappers.
- **Risks:** Same skip-on-Travis coverage gap; exclusion list may drift from real failure state over time.
- **Study notes:** Minimal wrapper design indicates strong centralization of pass/fail/reporting logic in `run-piglit.sh`.

## `sources/graphics/xserver/test/scripts/xinit-piglit-session.sh`
- **Purpose:** `.xinitrc`-style session script run inside test server; executes piglit test run and exits.
- **Important symbols/config:** Requires `PIGLIT_DIR`, `PIGLIT_RESULTS_DIR`, `XTEST_DIR`; augments `PIGLIT_ARGS` with known failing test exclusions; excludes `rendercheck` because it is run as Meson unit tests.
- **Dependencies:** piglit executable in repo root (`./piglit`), xtest tree, environment injected by caller.
- **Integration role:** Called by `simple-xinit` from `run-piglit.sh`; acts as per-session client workload.
- **Risks:** Static blacklist can stale and hide fixed/regressed behavior; relies on relative execution from `$PIGLIT_DIR`.
- **Study notes:** Separation of session workload from server-launch scripts keeps wrapper scripts focused on server topology.

## `sources/graphics/xserver/test/scripts/xvfb-piglit.sh`
- **Purpose:** Simplest piglit wrapper: run tests directly on Xvfb.
- **Important symbols/config:** Sets `SERVER_COMMAND` to `Xvfb -noreset -screen scrn 1280x1024x24`; `PIGLIT_RESULTS_DIR=.../xvfb`; executes shared `run-piglit.sh`.
- **Dependencies:** Built `Xvfb`, shared runner script, piglit/xtest env vars required downstream.
- **Integration role:** Baseline virtual framebuffer target in the test matrix.
- **Risks:** Travis timeout guard is commented out, so runtime behavior may differ across CI environments.
- **Study notes:** Uses `exec` to replace shell, preserving exit code directly from `run-piglit.sh`.

## `sources/graphics/xserver/test/scripts/xwayland-piglit.sh`
- **Purpose:** End-to-end piglit runner for Xwayland under headless Weston compositor.
- **Important symbols/config:** Validates `XTEST_DIR`/`PIGLIT_DIR`; skips on Travis; creates `XDG_RUNTIME_DIR` if absent; launches `weston --backend=headless-backend.so`; trap kills Weston on exit; readiness probe uses `Xwayland -pogo -displayfd 1`; final `SERVER_COMMAND="$.../Xwayland -noreset"`; sets `GBM_ALWAYS_SOFTWARE=1`; applies known-failing test exclusions.
- **Dependencies:** `bash`, `weston`, `timeout`, built `Xwayland`, piglit/xtest, shared `run-piglit.sh`.
- **Integration role:** Exercises Xwayland path (Wayland compositor + X server bridge) rather than standalone X server targets.
- **Risks:** Timing-sensitive startup loop (5s timeout) may be flaky; trap assumes bash EXIT behavior; software rendering forced, so HW-only regressions are not covered.
- **Study notes:** Strong cleanup and readiness handling here compared to other wrappers, due to extra compositor process lifecycle complexity.

