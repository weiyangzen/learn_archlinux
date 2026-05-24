# Research: sources/virtualization-containers/moby/hack/make/test-integration-flaky

Source group: `group-032687-62244048a4a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/hack/make/.binary`
- **Purpose:** Central Go binary build helper; computes output name, adjusts flags/env per platform, runs `go build`, validates Windows resources.
- **Important symbols/config:** `BINARY_NAME`, `DEST`, `GO_PACKAGE`, `BUILDFLAGS`, `LDFLAGS*`, `DOCKER_STATIC`, `DOCKER_DEBUG`, `TARGETPLATFORM`, `CGO_*`, `GOARM/GOAMD64`.
- **Dependencies:** `go env`, `go build`, sourced `.go-autogen`, optional `wrestool`.
- **Integration role:** Core implementation used by `binary-*` and `dynbinary-*` bundle scripts.
- **Risks:** Many conditional flag rewrites can drift with new Go versions/arches; platform-specific hacks (Windows `netgo` stripping, arm/v5 `-latomic`) are brittle if upstream behavior changes.
- **Study notes:** Good map of Moby’s cross-compilation policy and static-vs-dynamic build handling.

### `sources/virtualization-containers/moby/hack/make/.go-autogen`
- **Purpose:** Assembles linker-injected version metadata and triggers Windows resource generation.
- **Important symbols/config:** `LDFLAGS` adds `dockerversion.*` fields (`Version`, `GitCommit`, `BuildTime`, `PlatformName`, `ProductName`, `DefaultProductLicense`).
- **Dependencies:** `go env`, optional `go-winres`, `.mkwinres`, `go generate`.
- **Integration role:** Sourced by build/test helper scripts before compilation.
- **Risks:** Silent degrade on missing `go-winres` (warn-only), so Windows artifact quality depends on tool availability.
- **Study notes:** This is the canonical metadata injection point for daemon/client version reporting.

### `sources/virtualization-containers/moby/hack/make/.go-autogen.ps1`
- **Purpose:** Native PowerShell version metadata/resource generator for Windows workflows.
- **Important symbols/config:** Parameters for commit/version/product/licensing/packager; builds `winres.json`; normalizes version quad.
- **Dependencies:** PowerShell runtime, `go generate`, writable `cmd/dockerd/winresources`.
- **Integration role:** Windows-specific autogen path parallel to shell scripts.
- **Risks:** String-built JSON is error-prone; assumes version regex matches; fixed output path is dockerd-specific.
- **Study notes:** Mirrors `.mkwinres` logic but in PS; useful for understanding Windows-native CI behavior.

### `sources/virtualization-containers/moby/hack/make/.install`
- **Purpose:** Shared installer function to copy built binaries into install prefix.
- **Important symbols/config:** `install_binary()`, `DOCKER_MAKE_INSTALL_PREFIX` default `/usr/local`.
- **Dependencies:** `go env`, `mkdir`, `cp`.
- **Integration role:** Used by `install-binary` and `install-proxy`.
- **Risks:** Linux-only hard gate; no checksum/ownership/permission hardening beyond `cp -f -L`.
- **Study notes:** Simple post-build deploy helper, not a packaging system.

### `sources/virtualization-containers/moby/hack/make/.integration-daemon-start`
- **Purpose:** Starts/targets a Docker daemon for integration tests and waits for readiness.
- **Important symbols/config:** `TEST_CLIENT_BINARY`, `DOCKER_TEST_HOST`, `DOCKER_HOST`, `DOCKER_GRAPHDRIVER`, `DOCKER_ROOTLESS`, `DOCKER_FIREWALL_BACKEND`, `DOCKER_EXPERIMENTAL`, storage/remap options.
- **Dependencies:** `dockerd`, optional `dockerd-rootless.sh`, `sysctl`, `sudo`, apparmor init script, test client binary.
- **Integration role:** Standard test harness startup script used by integration bundles.
- **Risks:** Heavy environment branching; rootless/user assumptions (`unprivilegeduser`); network/firewall side effects; retries are time-based only.
- **Study notes:** Critical script for reproducing CI-like daemon lifecycle locally.

### `sources/virtualization-containers/moby/hack/make/.integration-daemon-stop`
- **Purpose:** Stops integration daemons and related host services.
- **Important symbols/config:** Finds `docker.pid` under `DEST`, kills/waits, unmounts per-daemon `root`, apparmor stop handling.
- **Dependencies:** `find`, `kill`, `wait`, `umount`, apparmor init script.
- **Integration role:** Paired teardown for `.integration-daemon-start`.
- **Risks:** PID-file trust model; may warn on nonzero exits; Windows path is no-op by design.
- **Study notes:** Cleanup robustness affects test isolation and flaky behavior.

### `sources/virtualization-containers/moby/hack/make/.integration-test-helpers`
- **Purpose:** Shared framework for selecting, building, running, repeating, and cleaning integration test suites.
- **Important symbols/config:** `TEST_*` knobs, `setup_integration_test_filter`, `run_test_integration*`, `build_test_suite_binary`, `test_env`, `set_repeat_timeout`.
- **Dependencies:** `go test`, `go list`, `gotestsum`, optional `dlv`, `go tool test2json`.
- **Integration role:** Core orchestration library sourced by integration test entry scripts.
- **Risks:** Complex env filtration can hide required vars; filter logic relies on grep patterns; timeout multiplication assumes suffix format like `10m`.
- **Study notes:** Best entry point to understand Moby integration test execution semantics.

### `sources/virtualization-containers/moby/hack/make/.mkwinres`
- **Purpose:** Generates `winres.json` for Windows resource embedding via `go-winres`.
- **Important symbols/config:** `quadVersionNum`, `VERSION_QUAD`, fields for icon/manifest/message table/version info.
- **Dependencies:** `sed`, `cut`, `date`, shell heredoc output into `cmd/${BINARY_NAME}/winresources/winres.json`.
- **Integration role:** Called by `.go-autogen` on Windows builds.
- **Risks:** Version parsing is shell-regex fragile; assumes resource asset files exist at expected paths.
- **Study notes:** Encodes Windows metadata policy for produced executables.

### `sources/virtualization-containers/moby/hack/make/README.md`
- **Purpose:** Explains `hack/make` bundle-script model and invocation via `hack/make.sh`.
- **Important symbols/config:** `DEFAULT_BUNDLES` mention as extension point.
- **Dependencies:** Documentation-only.
- **Integration role:** Contributor orientation for adding build/test bundles.
- **Risks:** Minimal docs; can drift from actual bundle behavior.
- **Study notes:** Confirms scripts are intended as `make.sh` subcommands, not direct entrypoints.

### `sources/virtualization-containers/moby/hack/make/binary`
- **Purpose:** Backward-compatible wrapper producing daemon/proxy static binaries in `*-daemon` destination.
- **Important symbols/config:** rewrites `DEST`/`ABS_DEST`, sources `binary-daemon` and `binary-proxy`.
- **Dependencies:** Those two bundle scripts.
- **Integration role:** Legacy CI-facing aggregate target.
- **Risks:** `rm -rf "$DEST"` unconditional; behavior depends on inherited env correctness.
- **Study notes:** Compatibility shim rather than primary build logic.

### `sources/virtualization-containers/moby/hack/make/binary-daemon`
- **Purpose:** Builds static `dockerd` and copies nested runtime binaries when available.
- **Important symbols/config:** `DOCKER_STATIC=1`, `GO_PACKAGE=.../cmd/dockerd`, `copy_binaries()` list (`containerd`, `runc`, `rootlesskit`, etc.).
- **Dependencies:** `.binary`, host-installed runtime tools in `/usr/local/bin` or `PATH`.
- **Integration role:** Main daemon artifact producer for static bundle.
- **Risks:** Copy step only when host/target arch match; implicit dependency on host tooling versions.
- **Study notes:** Shows Moby’s “bundle daemon plus companion executables” strategy.

### `sources/virtualization-containers/moby/hack/make/binary-proxy`
- **Purpose:** Builds static `docker-proxy` on Linux only.
- **Important symbols/config:** Linux gate, `CGO_ENABLED=0`, `DOCKER_STATIC=1`, proxy package path.
- **Dependencies:** `.binary`, Go toolchain.
- **Integration role:** Companion producer to `binary-daemon`.
- **Risks:** Non-Linux builds silently skip by design.
- **Study notes:** Proxy is handled as separate optional artifact.

### `sources/virtualization-containers/moby/hack/make/dynbinary`
- **Purpose:** Backward-compatible wrapper producing dynamic daemon/proxy bundles.
- **Important symbols/config:** rewrites destination to `*-daemon`, sources `dynbinary-daemon` and `dynbinary-proxy`.
- **Dependencies:** Dynamic variants.
- **Integration role:** Legacy aggregate dynamic target.
- **Risks:** Same unconditional destination cleanup pattern as `binary`.
- **Study notes:** Mirrors static wrapper structure.

### `sources/virtualization-containers/moby/hack/make/dynbinary-daemon`
- **Purpose:** Builds dynamic `dockerd` by stripping static-related tags/ldflags.
- **Important symbols/config:** clears `LDFLAGS_STATIC`; removes `netgo`, `osusergo`, `static_build` from `BUILDFLAGS`.
- **Dependencies:** `.binary`.
- **Integration role:** Dynamic daemon producer.
- **Risks:** String-replacement on flag arrays can miss variants/spacing.
- **Study notes:** Build-mode differences are mostly tag/linker-policy deltas.

### `sources/virtualization-containers/moby/hack/make/dynbinary-proxy`
- **Purpose:** Builds dynamic `docker-proxy` on Linux only.
- **Important symbols/config:** same static-tag removals as dyn daemon; Linux gate.
- **Dependencies:** `.binary`.
- **Integration role:** Dynamic proxy producer.
- **Risks:** Same flag-rewrite fragility as `dynbinary-daemon`.
- **Study notes:** Minimal variant of dynamic build path.

### `sources/virtualization-containers/moby/hack/make/install-binary`
- **Purpose:** Installs daemon bundle executables into system prefix.
- **Important symbols/config:** targets `binary-daemon` directory and installs fixed list (`dockerd`, `runc`, `containerd`, proxy, rootless helpers, etc.).
- **Dependencies:** `.install`.
- **Integration role:** Post-build deployment for full daemon toolchain.
- **Risks:** Assumes all files exist; first missing binary fails whole install.
- **Study notes:** Encodes expected runtime binary set for a local install.

### `sources/virtualization-containers/moby/hack/make/install-proxy`
- **Purpose:** Installs only `docker-proxy`.
- **Important symbols/config:** targets `binary-proxy` output.
- **Dependencies:** `.install`.
- **Integration role:** Narrow install target for proxy-only workflows.
- **Risks:** Same Linux-only limitation via `.install`.
- **Study notes:** Useful for split packaging/testing.

### `sources/virtualization-containers/moby/hack/make/run`
- **Purpose:** Launches built `dockerd` locally with configurable networking/storage/debug options.
- **Important symbols/config:** `DOCKER_PORT`, `DOCKERD_ARGS`, `DOCKER_ROOTLESS`, `DOCKER_*` runtime knobs, optional `DELVE_PORT` wrapping.
- **Dependencies:** built `dockerd`, optional `dlv`, optional `dockerd-rootless.sh`, `sudo`.
- **Integration role:** Developer convenience runner after `binary-daemon`/`dynbinary-daemon`.
- **Risks:** Rootless path assumes `unprivilegeduser`; dynamic argument assembly can be sensitive to whitespace; exposes TCP host (`0.0.0.0`) by default.
- **Study notes:** Good reference for runtime flags expected in local dev loops.

### `sources/virtualization-containers/moby/hack/make/test-docker-py`
- **Purpose:** Runs upstream `docker-py` integration tests against local daemon-under-test in containerized pytest environment.
- **Important symbols/config:** `DOCKER_PY_COMMIT`, extensive `PY_TEST_OPTIONS` deselections, daemon start/stop via bundles, UNIX vs TCP socket mode handling.
- **Dependencies:** `.integration-test-helpers`, `docker build/run`, network access to `github.com/docker/docker-py.git`.
- **Integration role:** Cross-project compatibility check for Engine API behavior.
- **Risks:** Multiple hardcoded skipped tests can mask regressions; image-inspect line uses literal `"dockerPyImage"` (likely typo vs variable), causing unnecessary rebuild logic/path issues.
- **Study notes:** Valuable for API compatibility drift tracking; skip list reveals known behavior changes.

### `sources/virtualization-containers/moby/hack/make/test-integration`
- **Purpose:** Main entrypoint for integration and integration-cli test execution.
- **Important symbols/config:** skip guards (`TEST_SKIP_INTEGRATION*`), logs env, builds test binaries, starts daemon, repeats tests, always tears down and cleans.
- **Dependencies:** `.integration-test-helpers`, `.integration-daemon-start/stop`.
- **Integration role:** Canonical integration CI bundle.
- **Risks:** Subshell/log redirection can hide immediate interactive diagnostics; correctness depends on helper scripts’ env hygiene.
- **Study notes:** Lifecycle wrapper around helper primitives; start here for end-to-end test flow.

### `sources/virtualization-containers/moby/hack/make/test-integration-flaky`
- **Purpose:** Detects newly added integration tests from git diff and stress-runs them to surface flakiness.
- **Important symbols/config:** `validate_diff`, regex for `func Test...(*testing.T)`, `TEST_REPEAT=5`, derived `TESTFLAGS`.
- **Dependencies:** `hack/validate/.validate`, git diff context, `test-integration`.
- **Integration role:** Pre-merge quality gate focused on new tests.
- **Risks:** Regex/diff parsing may miss nonstandard test forms or renamed paths; high repeat count increases runtime cost.
- **Study notes:** Encodes policy: new integration tests should survive repeated execution and daemon restarts.

### `sources/virtualization-containers/moby/hack/make/test-integration-shell`
- **Purpose:** Opens an interactive shell with integration daemon running.
- **Important symbols/config:** starts daemon bundle, exports `ABS_DEST`, runs `bash +e`, then stops daemon.
- **Dependencies:** `.integration-daemon-start/stop`, bash.
- **Integration role:** Manual debugging harness for integration environment.
- **Risks:** Interactive sessions can mutate state unpredictably; cleanup relies on normal flow after shell exits.
- **Study notes:** Useful for reproducing failing tests with live daemon context.

