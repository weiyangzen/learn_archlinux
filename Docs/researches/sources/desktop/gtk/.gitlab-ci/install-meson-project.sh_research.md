# Research: sources/desktop/gtk/.gitlab-ci/install-meson-project.sh

Source group: `group-010365-74f0c6773f7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/.gitlab-ci/ProduceDebugKeystore`
- **Purpose:** Tiny Java launcher that creates an Android debug keystore file for CI.
- **Important symbols/config:** Requires output path arg; uses `DefaultSigningConfig.DEFAULT_PASSWORD` and `DEFAULT_ALIAS`; exits `1` when `KeystoreHelper.createDebugStore()` fails.
- **Dependencies:** Java 11 source launcher; Android Studio jars via `STUDIO_DIR`; Android builder jar via `BUILDER_JAR`.
- **Integration role:** Generates signing material used by Android-related CI packaging/signing steps.
- **Risks:** Hard-coupled classpath to Android Studio internals; env vars must be set correctly; uses standard debug credentials (not for release signing).
- **Study notes:** Shebang embeds full classpath, so CI image layout changes can break execution.

### FILE: `sources/desktop/gtk/.gitlab-ci/README.md`
- **Purpose:** Operational guide for GTK GitLab CI container-image lifecycle.
- **Important symbols/config:** Image tag model `${image}:${number|latest}`; checklists for update/add-image/add-dependency flow.
- **Dependencies:** GitLab container registry and Freedesktop CI job templates (`.fdo.*` inheritance).
- **Integration role:** Human process guardrail for changing CI base images safely.
- **Risks:** Using `latest` can overwrite expected image; checklist is manual and easy to partially skip.
- **Study notes:** Explicitly documents layered Fedora image workflow (`fedora-base` then `fedora`).

### FILE: `sources/desktop/gtk/.gitlab-ci/android-sdk.sh`
- **Purpose:** Bootstraps Android SDK/NDK and license acceptance in CI.
- **Important symbols/config:** Requires `ANDROID_HOME` and `ANDROID_SDKVER`; derives `ANDROID_SDKMAJOR`; pins `ANDROID_NDKVER=27.2.12479018`; writes `toolchain.cross`.
- **Dependencies:** `sdkmanager`, `awk`, shell tools; writable `${HOME}/.android` and `$ANDROID_HOME/licenses`.
- **Integration role:** Prepares Android toolchain and Meson-readable cross-toolchain constant.
- **Risks:** Unquoted env tests/expansions can misbehave with spaces; pinned NDK may age; script assumes specific sdkmanager package names.
- **Study notes:** Pre-seeds license hashes and disables several Google repo endpoints for deterministic noninteractive CI.

### FILE: `sources/desktop/gtk/.gitlab-ci/clang-format-diff.py`
- **Purpose:** Reformats only changed lines from unified diff input using `clang-format`.
- **Important symbols/config:** `-i`, `-p`, `-regex/-iregex`, `-sort-includes`, `-style`, `-binary`; exits `1` when formatting diff is non-empty (check mode).
- **Dependencies:** Python 3, `clang-format`, unified diff on stdin.
- **Integration role:** Used by style-check CI to provide advisory formatting feedback on touched hunks only.
- **Risks:** Filename/hunk parsing is regex-based and can miss unusual diff paths; assumes files still exist locally.
- **Study notes:** In non-`-i` mode it recomputes diff against current file contents, not patch text directly.

### FILE: `sources/desktop/gtk/.gitlab-ci/collect-info-gtk.sh`
- **Purpose:** Collects GTK runtime “general-info” diagnostics from `gtk4-demo`.
- **Important symbols/config:** Sets `GTK_DEBUG=general-info`; creates temp `XDG_RUNTIME_DIR`; runs headless Mutter Wayland session.
- **Dependencies:** `dbus-run-session`, `mutter`, built `gtk4-demo`.
- **Integration role:** Produces `gtk-general-info.md` artifact for debugging/environment introspection.
- **Risks:** No cleanup trap for temp runtime dir; assumes demo binary path `$1/demos/gtk-demo/gtk4-demo`.
- **Study notes:** Uses `--autoquit` to keep CI noninteractive.

### FILE: `sources/desktop/gtk/.gitlab-ci/debug.keystore`
- **Purpose:** Binary Android debug keystore committed for CI/debug signing continuity.
- **Important symbols/config:** PKCS12/JKS-like binary blob; contains default Android debug key metadata.
- **Dependencies:** Consumed by Android signing tooling expecting debug keystore format.
- **Integration role:** Avoids regenerating key each run, keeping deterministic debug signatures.
- **Risks:** If rotated unexpectedly, APK signatures change; should never be reused for release/security-sensitive signing.
- **Study notes:** Treat as managed binary artifact, not hand-editable source.

### FILE: `sources/desktop/gtk/.gitlab-ci/flatpak-build.sh`
- **Purpose:** Builds GTK Flatpak app bundle and repo for CI/nightly flows.
- **Important symbols/config:** Arg `appid`; `builddir=flatpak_app`, `repodir=repo`; Meson flags enable X11/Wayland demos, disable tests/introspection; conditional `repo.tar` on `main`.
- **Dependencies:** `flatpak-builder`, `flatpak`, Meson/Ninja inside Flatpak build env, Flatpak manifest `build-aux/flatpak/${appid}.json`.
- **Integration role:** Produces `${appid}-dev.flatpak` and optionally repository tarball for publish jobs.
- **Risks:** Relies on CI env vars (`CI_COMMIT_SHORT_SHA`, `CI_COMMIT_BRANCH`); partial failures leave build dir state.
- **Study notes:** Two-phase flatpak-builder (`--stop-at=gtk` then `--finish-only`) allows custom in-between GTK build.

### FILE: `sources/desktop/gtk/.gitlab-ci/install-meson-project.sh`
- **Purpose:** Generic helper to clone, configure, build, and install external Meson projects.
- **Important symbols/config:** Options `-D`, `--prefix`, `--subdir`, `--prepare`; clones `--depth 1 -b "$COMMIT"`; temp checkout with cleanup trap.
- **Dependencies:** GNU `getopt`, `git`, `meson`, compiler toolchain.
- **Integration role:** CI utility for bootstrapping prerequisite projects from specific refs.
- **Risks:** Requires GNU-compatible `getopt`; `--prepare` runs arbitrary shell from input; `-b "$COMMIT"` expects branch/tag-like ref.
- **Study notes:** `pushd "$CHECKOUT_DIR/$SUBDIR"` means invalid subdir hard-fails early.

### FILE: `sources/desktop/gtk/.gitlab-ci/meson-html-report.py`
- **Purpose:** Converts Meson `testlog.json` stream into styled HTML test report.
- **Important symbols/config:** Jinja2 `REPORT_TEMPLATE`; args for project/backend/job/branch/output/reftest paths; classifies results into pass/fail/timeout/skip/xfail.
- **Dependencies:** Python 3, `jinja2`; Meson JSON log with expected `name` format (`project:suite / unit`).
- **Integration role:** Generates human-readable CI artifact with optional reftest image links.
- **Risks:** Strict string splitting can crash on unexpected test names; progress `print()` goes to stdout and can contaminate HTML if output is stdout.
- **Study notes:** Adds image/link metadata only when suite matches `--reftest-suite`.

### FILE: `sources/desktop/gtk/.gitlab-ci/meson-junit-report.py`
- **Purpose:** Converts Meson `testlog.json` to JUnit XML for CI test ingestion.
- **Important symbols/config:** Root `<testsuites>` attributes include `id`, `package`, UTC timestamp; failures include stdout in `<failure>`.
- **Dependencies:** Python 3 stdlib (`xml.etree.ElementTree`), Meson JSON log format.
- **Integration role:** Produces machine-readable report (`report.xml`) for CI dashboards.
- **Risks:** Same strict `name` splitting assumptions as HTML tool; progress logging to stdout can pollute XML when output defaults to stdout.
- **Study notes:** Counts `UNEXPECTEDPASS` as failure by policy.

### FILE: `sources/desktop/gtk/.gitlab-ci/run-single-test.sh`
- **Purpose:** Runs one Meson test unit under headless Wayland compositor.
- **Important symbols/config:** Args `builddir suite unit`; starts `weston` on `wayland-5`; excludes known unstable suites via `--no-suite`.
- **Dependencies:** `weston`, `meson test`, writable temp dir for `XDG_RUNTIME_DIR`.
- **Integration role:** Targeted repro script for flaky/failing CI units.
- **Risks:** No trap cleanup; if script aborts early, compositor/temp dir may leak.
- **Study notes:** Preserves Meson exit code and kills compositor after test run.

### FILE: `sources/desktop/gtk/.gitlab-ci/run-style-check-diff.sh`
- **Purpose:** CI style gate that runs `clang-format-diff.py` against changes since newest common ancestor with upstream target.
- **Important symbols/config:** `ancestor_horizon=31`; computes branches from MR env vars with fallbacks; advisory messaging after run.
- **Dependencies:** `git`, `date`, `clang-format`, local `.gitlab-ci/clang-format-diff.py`, network access to upstream remote.
- **Integration role:** Merge-request feedback on touched-line formatting only.
- **Risks:** Shallow fetch window can miss merge-base for old branches; style check is intentionally imperfect.
- **Study notes:** Explicitly marks output as advisory vs GTK documented coding style.

### FILE: `sources/desktop/gtk/.gitlab-ci/run-tests.sh`
- **Purpose:** Main Linux CI test runner across setup variants (`x11*`, `wayland*`, `broadway*`) plus HTML report generation.
- **Important symbols/config:** Inputs `builddir setup suite`; excludes multiple suites via computed `nosuite`; honors `MESON_TEST_TIMEOUT_MULTIPLIER` and `MESON_TEST_MAX_PROCESSES`.
- **Dependencies:** `meson test`, `dbus-run-session`, `xvfb-run`/`mutter`/`gtk4-broadwayd`, report script.
- **Integration role:** Central orchestration for backend-specific GTK test jobs.
- **Risks:** In `broadway*` branch, `exit_code` is never assigned, so failures can be masked at final `exit`; cleanup not trap-based.
- **Study notes:** Always runs report generation due to `set +e`, preserving artifacts on failures.

### FILE: `sources/desktop/gtk/.gitlab-ci/show-info-linux.sh`
- **Purpose:** Emits Linux environment and graphics stack diagnostics in CI.
- **Important symbols/config:** Prints `uname`, `/etc/os-release` `PRETTY_NAME`; Fedora-specific RPM query; GNOME OS metadata and Mesa manifest extraction.
- **Dependencies:** `rpm` on Fedora, `jq` on GNOME OS images, `/usr/manifest.json`.
- **Integration role:** Quick triage context for platform-specific failures.
- **Risks:** Assumes tools/files exist for matching distro paths; otherwise partial output.
- **Study notes:** Also checks `/dev/udmabuf` presence/permissions.

### FILE: `sources/desktop/gtk/.gitlab-ci/show-info-macos.sh`
- **Purpose:** Emits macOS/Xcode environment diagnostics.
- **Important symbols/config:** `set -eux -o pipefail`; shows Xcode version and SDK list or `SDKROOT`; prints software profile.
- **Dependencies:** `xcodebuild`, `system_profiler`.
- **Integration role:** Baseline build-host introspection for macOS CI jobs.
- **Risks:** Uses `|| :` so missing tools don’t fail script, potentially hiding setup issues.
- **Study notes:** Balances strict shell flags with tolerant probes.

### FILE: `sources/desktop/gtk/.gitlab-ci/test-docker.sh`
- **Purpose:** Docker CI path to configure/build/test GTK and emit JUnit/HTML reports.
- **Important symbols/config:** Enables all major backends (`x11`, `wayland`, `broadway`) and `--werror`; uses ccache stats with temporary disable during configure.
- **Dependencies:** Meson/Ninja, ccache, xvfb, report scripts.
- **Integration role:** End-to-end Linux container validation plus artifacts.
- **Risks:** Test suite scope excludes `gtk:a11y`; failures captured but report generation still runs (intended).
- **Study notes:** Saves test exit code and exits with it after artifact generation.

### FILE: `sources/desktop/gtk/.gitlab-ci/test-msvc.bat`
- **Purpose:** Windows MSVC CI build script with Rust bootstrap and Meson/Ninja compile.
- **Important symbols/config:** Loads VS2019 build env; `RUST_HOST=x86_64-pc-windows-msvc`; installs/pins `meson==1.10.0rc2`; many Meson feature toggles (disable Vulkan/sysprof/media-gstreamer, enable win32/accesskit).
- **Dependencies:** Visual Studio Build Tools, rustup/rustup-init, MSYS2 `wget`, Python/pip, ccache, Ninja.
- **Integration role:** Native Windows toolchain validation path.
- **Risks:** External bootstrap steps are network-sensitive; strict pin to Meson RC may age; Rust install/update logic depends on `%HOMEPATH%` conventions.
- **Study notes:** Uses `goto :error` flow to return nonzero quickly on any failed step.

### FILE: `sources/desktop/gtk/.gitlab-ci/test-msys2.sh`
- **Purpose:** MSYS2/MinGW CI build bootstrap and compile script.
- **Important symbols/config:** Full `pacman -Suy` then installs large dependency set; `COMMON_MESON_FLAGS` disables many subproject `werror`; builds with `win32-backend=true`, no X11/Wayland.
- **Dependencies:** MSYS2 package repos, MinGW toolchain, Meson/Ninja, ccache.
- **Integration role:** Windows-like build validation in MSYS2 ecosystem; exports built GTK DLL tarball artifact.
- **Risks:** Full system upgrade can introduce nondeterminism; broad package list increases failure surface.
- **Study notes:** Produces `_build/gtkdll.tar.gz` for downstream packaging/use.

