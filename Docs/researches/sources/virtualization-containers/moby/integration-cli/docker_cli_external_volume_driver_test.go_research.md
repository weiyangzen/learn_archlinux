# Research: sources/virtualization-containers/moby/integration-cli/docker_cli_external_volume_driver_test.go

Source group: `group-032693-0fe39580c432`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_cp_test.go`
- **Purpose:** Broad integration coverage for `docker cp` behavior across path handling, symlink semantics, special files, mounted volumes, stdout output mode, edge filenames, and restart safety.
- **Important symbols/config:** `DockerCLICpSuite`; constants (`cpTestPath`, `cpFullPath`, `cpContainerContents`, `cpHostContents`) standardize fixtures; heavy use of `cli.DockerCmd`, `testRequires`, and `runDockerCp`.
- **Dependencies:** Relies on shared helpers/constants from cp utility/test harness files (`runDockerCp`, `readContainerFile`, `testEnv`, daemon capability gates).
- **Integration role:** Acts as end-to-end CLI regression suite for historical bugs (`#5656`, `#5619`) and for host/container boundary correctness.
- **Risks:** Linux/local-daemon assumptions in many tests; filesystem/symlink behavior can vary by platform and rootless/userns mode; timing and host FS state can cause flakiness if cleanup fails.
- **Study notes:** Pay special attention to trailing slash behavior (`link` vs `link/`) and rootfs escape protections via garbage/relative path tests.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_cp_to_container_test.go`
- **Purpose:** Systematic matrix testing of copy-to-container semantics (cases A–J) mirroring archive package copy rules.
- **Important symbols/config:** `TestCpToCase[A-J]` encode src/dst combinations; `TestCpToSymlinkDestination` validates write-through-to-target behavior while preserving symlink objects.
- **Dependencies:** Uses helper layer from `docker_cli_cp_utils_test.go` (`makeTestContainer`, `cpPath`, `containerCpPath`, `isCpDirNotExist`, `isCpCannotCopyDir`).
- **Integration role:** Bridges low-level archive copy invariants with actual CLI behavior against real containers.
- **Risks:** Expected error classification depends on archive error strings; portability constrained by Linux/userns/local-daemon guards.
- **Study notes:** This file is effectively the executable spec for `docker cp` destination semantics.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_cp_to_container_unix_test.go`
- **Purpose:** Unix-only ownership/permission checks when copying into containers.
- **Important symbols/config:** `TestCpToContainerWithPermissions` (`docker cp -a`) and `TestCpCheckDestOwnership`; `getRootUIDGID()` infers remapped root IDs from `DockerRootDir`.
- **Dependencies:** Uses shared cp helpers and syscall stat data (`syscall.Stat_t`).
- **Integration role:** Verifies ownership preservation/remapping under both userns and non-userns daemon layouts.
- **Risks:** `getRootUIDGID` parsing assumes a specific root-dir naming convention for remap metadata.
- **Study notes:** Good reference for expected UID/GID results in bind-mounted destinations.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_cp_utils_test.go`
- **Purpose:** Core fixture and helper library for cp integration tests.
- **Important symbols/config:** `fileData` model, `defaultFileData` tree, `makeTestContentInDir`, `makeTestContainer`, path builders (`cpPath`, `containerCpPath*`), comparators (`fileContentEquals`, `symlinkTargetEquals`), error matchers (`isCpDirNotExist`, `isCpCannotCopyDir`).
- **Dependencies:** `go-archive` errors, CLI wrappers (`cli.DockerCmd`, `icmd.RunCommand`), runtime OS checks.
- **Integration role:** Centralizes deterministic test data and container setup logic used by multiple cp test files.
- **Risks:** Helpers assert on shell command success and use fixed BusyBox assumptions; behavior differences on Windows are partially gated but still coupled.
- **Study notes:** Start here to understand all cp tests quickly; this file defines the semantic vocabulary for the cp suite.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_create_test.go`
- **Purpose:** Validate `docker create` CLI parsing, config wiring, defaults/overrides, and persistence across inspect/start.
- **Important symbols/config:** Tests for args/entrypoint, host config fields, port-range expansion, labels merge rules, workdir creation, stop signal/timeout, logging option validation.
- **Dependencies:** JSON inspect decoding, `network.PortMap`, build helpers (`build.WithDockerfile`, `fakecontext`).
- **Integration role:** Ensures CLI flags map correctly to daemon-side container config and lifecycle behavior.
- **Risks:** Large port range test (`1-65535`) is heavy; some tests are OS/isolation specific (Windows Hyper-V branches).
- **Study notes:** Useful for understanding precedence rules (image labels vs CLI labels, entrypoint unset behavior).

## `sources/virtualization-containers/moby/integration-cli/docker_cli_daemon_plugins_test.go`
- **Purpose:** Linux plugin lifecycle and daemon-restart/live-restore behavior validation.
- **Important symbols/config:** `pName`/`pNameWithTag` plugin install/remove flows; tests for enabled/disabled state restore, plugin process survival on kill/interrupt, plugin list filtering.
- **Dependencies:** `DockerDaemonSuite` daemon harness (`s.d.*`), `pgrep`, `unix.Kill`.
- **Integration role:** Confirms plugin state persistence and runtime process management across daemon transitions.
- **Risks:** Requires network + amd64; external plugin availability introduces environmental flake potential.
- **Study notes:** Distinguishes behavior under graceful shutdown vs hard kill and under `--live-restore`.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_daemon_test.go`
- **Purpose:** Comprehensive daemon behavior suite: restart policy semantics, network/bridge setup, TLS, logging, runtime config reload, mount cleanup, live-restore, and many regressions.
- **Important symbols/config:** `containerdSocket`, daemon harness methods (`Start`, `Restart`, `Kill`, `Signal`, `ReadLogFile`), helper funcs (`createInterface`, `deleteInterface`), config-reload tests via `SIGHUP`.
- **Dependencies:** Docker client APIs, containerd CLI (`ctr`), system tools (`ip`, `iptables`, `mount`, `mkfs`, `dd`), TLS cert fixtures, poll/checker utilities.
- **Integration role:** High-value system-level safety net for daemon correctness across crashes, reloads, and configuration permutations.
- **Risks:** Very environment-sensitive (kernel/network/cgroup/userns/snapshotter). Timing-based waits and log-content assertions can be flaky.
- **Study notes:** This file is a key map of daemon contracts; prioritize restart/live-restore, cleanup, and config-reload tests for architectural understanding.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_events_test.go`
- **Purpose:** Validate `docker events` correctness for containers/images/plugins and filters/formatting/timestamp bounds.
- **Important symbols/config:** `DockerCLIEventSuite`; heavy use of `daemonUnixTime`/`daemonTime`; event parsing via `eventstestutils.ScanMap` and helper `eventActionsByIDAndType`.
- **Dependencies:** CLI/build helpers, API event types, direct API calls for resize.
- **Integration role:** Ensures event stream is a reliable audit surface with correct filtering, ordering expectations, and template behavior.
- **Risks:** Time-window tests are sensitive to daemon timestamp granularity and race timing; API-version-dependent event counts are explicitly acknowledged.
- **Study notes:** The `--since/--until` and filter-combination tests are especially useful for debugging event query issues.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_events_unix_test.go`
- **Purpose:** Unix-only event-stream scenarios: TTY redirection cleanliness, OOM event emission, pre-create filters, volume/network/daemon event coverage, streaming observer behavior.
- **Important symbols/config:** PTY-based tests, `newEventObserver` streaming matcher pipeline, daemon reload event assertions with config changes.
- **Dependencies:** `pty`, unix signals, event helper functions, network/volume lifecycle commands.
- **Integration role:** Extends core events coverage into runtime/streaming behavior and daemon-originated event payloads.
- **Risks:** OOM tests are resource- and environment-sensitive (explicit GitHub Actions skip).
- **Study notes:** Observer-based tests demonstrate expected async event handling patterns.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_exec_test.go`
- **Purpose:** Integration coverage for `docker exec`: interactive/TTY, env/user/privilege handling, restart interactions, errors, cgroup consistency, exec metadata lifecycle.
- **Important symbols/config:** `DockerCLIExecSuite`; tests for paused/read-only containers, exit codes, parse errors, `ExecIDs` inspect behavior, privileged exec in capability-dropped container.
- **Dependencies:** CLI/build helpers, API client `ExecInspect`, concurrency primitives for cgroup consistency checks.
- **Integration role:** Validates process-in-container execution contract and lifecycle robustness.
- **Risks:** Several tests are Linux-only and timing-sensitive (interactive stdin close, concurrent exec); capability/cgroup behavior can vary by runtime config.
- **Study notes:** `TestExecInspectID` is important for understanding exec-instance persistence and cleanup boundaries.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_exec_unix_test.go`
- **Purpose:** Unix PTY-focused exec regressions (`-i`/`-t` semantics, TERM propagation).
- **Important symbols/config:** PTY-driven `exec` interaction tests and explicit TERM presence/absence assertions.
- **Dependencies:** `pty`, `exec.Command`, shared helpers.
- **Integration role:** Guards terminal behavior contracts that are easy to regress in CLI attach/exec code paths.
- **Risks:** PTY timing and read buffering can be brittle under load.
- **Study notes:** Small but critical for user-facing interactive reliability.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_external_volume_driver_test.go`
- **Purpose:** End-to-end testing of legacy external volume plugin protocol behavior via an in-test HTTP plugin server.
- **Important symbols/config:** `volumePlugin` with handlers for `Plugin.Activate` and `VolumeDriver.*`; `eventCounter` tracks call counts; plugin spec files under `/etc/docker/plugins/*.spec`.
- **Dependencies:** daemon harness, HTTP test server, volume API types, plugin MIME/version conventions.
- **Integration role:** Verifies daemon-plugin RPC contract, lifecycle semantics, cache behavior, restart behavior, and failure handling (null `Get`, down driver, mount failures).
- **Risks:** Global filesystem side effects (`/etc/docker/plugins`, `/var/lib/docker/volumes`) and daemon coupling can interfere with parallel tests.
- **Study notes:** Strong reference for legacy plugin protocol expectations and daemon behavior under plugin inconsistencies.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_health_test.go`
- **Purpose:** Validate healthcheck lifecycle, overrides (`--no-healthcheck`, CLI-provided checks), status transitions, timeout behavior, and log/status fields.
- **Important symbols/config:** `waitForHealthStatus`, `getHealth`; checks `FailingStreak`, log exit codes, timeout message, and JSON-vs-shell healthcheck formats.
- **Dependencies:** container health types, image build helper, inspect output parsing.
- **Integration role:** Confirms health state machine visibility and CLI/image-level configuration precedence.
- **Risks:** Polling logic in `waitForHealthStatus` has a noted TODO about potentially flawed assertion flow.
- **Study notes:** Good source for expected inspect fields and transition sequences (`starting -> healthy -> unhealthy -> healthy`).

## `sources/virtualization-containers/moby/integration-cli/docker_cli_history_test.go`
- **Purpose:** Validate `docker history` output behavior: existence/non-existence handling, commit messages, and `--human` size formatting.
- **Important symbols/config:** label-heavy heisen test (`TestBuildHistory`), regex-based size column parsing.
- **Dependencies:** CLI/build helpers, string/regex parsing.
- **Integration role:** Checks user-visible history formatting and metadata propagation from commit/build.
- **Risks:** `TestBuildHistory` explicitly acknowledged as timing/sort-sensitive (potential flaky ordering).
- **Study notes:** Focus on format assertions rather than exact timestamps.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_images_test.go`
- **Purpose:** Broad `docker images` / `docker image ls` behavior tests: listing, tag filtering, ordering, filters (`label`, `dangling`, `since`, `before`), formatting, and config defaults.
- **Important symbols/config:** helper `getImageIDs`; tests around dangling-image dedupe and invalid filter handling.
- **Dependencies:** build helpers, ID utilities (`stringid`), CLI config file override (`imagesFormat`).
- **Integration role:** Enforces correctness of image listing/filter UX and stable ordering expectations by creation time.
- **Risks:** Order tests rely on `time.Sleep` spacing; parsing depends on formatted output fields.
- **Study notes:** `since`/`before` matrix is useful for understanding temporal filter semantics across tags and digests.

## `sources/virtualization-containers/moby/integration-cli/docker_cli_import_test.go`
- **Purpose:** Validate `docker import` from stdin/file/gzip/URL, commit-message propagation, and quoted `-c` changes.
- **Important symbols/config:** pipeline helpers (`export | import`), gzip writer path, history verification for `-m`, ENTRYPOINT JSON change test.
- **Dependencies:** CLI wrappers, `icmd`, shell pipelines, gzip.
- **Integration role:** Confirms image creation from exported rootfs tar streams and metadata mutation options.
- **Risks:** URL failure test allows multiple acceptable error signatures (environment/network-stack dependent).
- **Study notes:** Good reference for import UX expectations (single-line image ID output, runnable result image).

