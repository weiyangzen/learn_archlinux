# Research: sources/virtualization-containers/podman/pkg/machine/e2e/config_system_connection_list_test.go

Source group: `group-034739-6b5a063addb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/machine/e2e/README.md`
- **Purpose:** Operator guide for running `pkg/machine/e2e` tests across Linux, Windows, and macOS providers.
- **Key configuration:** Requires `gvproxy`; requires a clean machine state (`podman machine reset`); supports test scoping via `FOCUS`/`FOCUS_FILE` and Windows `winmake`/`ginkgo.exe` flow.
- **Dependencies:** `make`, `winmake.ps1`, provider-specific helpers (`vfkit`, `krunkit`), environment vars like `CONTAINERS_MACHINE_PROVIDER`.
- **Integration role:** Human-facing execution contract that matches assumptions embedded in tests (provider selection, helper binaries, temp-dir constraints on macOS).
- **Risks/study notes:** Undocumented dependencies beyond `gvproxy`; macOS `$TMPDIR` length caveat is critical and mirrored in code checks.

## `sources/virtualization-containers/podman/pkg/machine/e2e/api_test.go`
- **Purpose:** Verifies Podman machine API reachability via Docker client and raw curl.
- **Important symbols:** `NamedPipeProto`, tests for Unix socket, Windows named pipe, and `curl --unix-socket`.
- **Dependencies:** `github.com/moby/moby/client`, `jsoniter`, `machine.InspectInfo`, Ginkgo/Gomega.
- **Integration role:** Cross-checks machine inspect connection metadata against real API ping behavior.
- **Risks/study notes:** OS-conditional skips are essential; relies on inspect JSON shape and path translation (`filepath.ToSlash` for pipes).

## `sources/virtualization-containers/podman/pkg/machine/e2e/basic_test.go`
- **Purpose:** Broad functional coverage: init/start, volumes, podman run/build/pull, forwarding via gvproxy, build contexts, TLS regression checks.
- **Important symbols/config:** `TESTIMAGE`, `testHTTPServer`, `TLSConfig`, `testImagePullTLS`; provider guards (`skipIfWSL`, `skipIfVmtype`).
- **Dependencies:** Podman CLI through `basicMachine`, SSH checks, `rawversion.RawVersion` for exact manifest error strings.
- **Integration role:** Core end-to-end validation tying machine lifecycle to container workloads and security defaults.
- **Risks/study notes:** String-exact error assertions are brittle; CVE tests intentionally depend on strict transport/TLS behavior and may vary by platform (darwin cert message path).

## `sources/virtualization-containers/podman/pkg/machine/e2e/compose_test.go`
- **Purpose:** Validates `podman machine compose` environment wiring.
- **Important symbols:** `fakeCompose` command builder; checks first line endpoint URI and second line rootful flag (`0`).
- **Dependencies:** `inspectMachine`, `machine.InspectInfo`, runtime OS handling for npipe vs unix socket.
- **Integration role:** Confirms compose provider receives machine connection env matching inspect output.
- **Risks/study notes:** Depends on fake compose script behavior configured in suite setup.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_basic_test.go`
- **Purpose:** Command builder for raw remote Podman subcommands.
- **Important symbols:** `basicMachine.buildCmd()` prepends `-r`; `withPodmanCommand`.
- **Dependencies:** `machineTestBuilder` command orchestration.
- **Integration role:** Reused by many tests to execute podman operations through remote machine context.
- **Risks/study notes:** Minimal validation; caller must provide correct args.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_compose_test.go`
- **Purpose:** Builder for compose test command.
- **Important symbols:** `fakeCompose.buildCmd()` emits `compose env`.
- **Dependencies:** `machineTestBuilder`.
- **Integration role:** Enables deterministic capture of compose environment in tests.
- **Risks/study notes:** Hardcoded subcommand; not a generic compose wrapper.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_cp_test.go`
- **Purpose:** Builder for `podman machine cp`.
- **Important symbols:** `cpMachine` fields (`quiet`, `src`, `dest`) and chainable setters.
- **Dependencies:** `machineTestBuilder`.
- **Integration role:** Used by `cp_test.go` for host↔guest copy cases.
- **Risks/study notes:** No internal field validation; bad `src/dest` surface as CLI errors.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_darwin_test.go`
- **Purpose:** Darwin-specific podman binary path.
- **Important symbols:** `const podmanBinary = "../../../bin/darwin/podman"`.
- **Dependencies:** build artifacts location.
- **Integration role:** Selected by Go test file suffix rules for macOS runs.
- **Risks/study notes:** Sensitive to repo build layout changes.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_freebsd_test.go`
- **Purpose:** FreeBSD-specific binary path.
- **Important symbols:** `podmanBinary = "../../../bin/podman-remote"`.
- **Integration role:** OS-specific binary selection.
- **Risks/study notes:** Assumes remote binary exists at expected relative path.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_help_test.go`
- **Purpose:** Builder for `podman help`.
- **Important symbols:** `helpMachine.buildCmd() -> ["help"]`.
- **Integration role:** Supports help output test.
- **Risks/study notes:** Simple, low risk.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_info_test.go`
- **Purpose:** Builder for `podman machine info`.
- **Important symbols:** optional `--format` handling via `withFormat`.
- **Integration role:** Used by info tests for template/json outputs.
- **Risks/study notes:** Format string correctness delegated to tests/CLI.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_init_test.go`
- **Purpose:** Main builder for `podman machine init` with extensive flags and automatic cleanup.
- **Important symbols/config:** fields for CPU/mem/disk/swap/provider/volume/TLS/update-connection/import-native-ca; `buildCmd`; `DeferCleanup` removing VM via `rmMachine`.
- **Dependencies:** Ginkgo `DeferCleanup`, `defaultDiskSize`, `machineTestBuilder`.
- **Integration role:** Central abstraction powering most lifecycle tests.
- **Risks/study notes:** Cleanup has known exception workarounds (`VM does not exist`, ignition removal issue); this affects failure-mode expectations.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_inspect_test.go`
- **Purpose:** Builder for `podman machine inspect`.
- **Important symbols:** optional `--format`; appends machine name from builder.
- **Integration role:** Used heavily for state/connection assertions.
- **Risks/study notes:** Comments mention “volume output” but command is machine inspect (doc-comment drift).

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_linux_test.go`
- **Purpose:** Linux-specific binary path.
- **Important symbols:** `podmanBinary = "../../../bin/podman-remote"`.
- **Integration role:** OS-specific binary resolution.
- **Risks/study notes:** Build artifact path coupling.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_list_test.go`
- **Purpose:** Builder for `podman machine list`.
- **Important symbols:** flags `--format`, `--noheading`, `--quiet`, `--all-providers`; fluent setters.
- **Integration role:** Backing list behavior/format tests.
- **Risks/study notes:** Stateful builder object reused in tests; callers must reset/instantiate carefully.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_os_apply_test.go`
- **Purpose:** Builder for `podman machine os apply`.
- **Important symbols:** `withRestart`, `withImage`; appends `imageName` then machine name.
- **Integration role:** Supports OS-apply negative tests.
- **Risks/study notes:** No validation for empty image name.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_reset_test.go`
- **Purpose:** Builder for `podman machine reset`.
- **Important symbols:** `force` flag (`--force`).
- **Integration role:** Used in reset lifecycle tests.
- **Risks/study notes:** Straightforward.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_rm_test.go`
- **Purpose:** Builder for `podman machine rm`.
- **Important symbols:** flags `--force`, `--save-ignition`, `--save-image`; machine name append.
- **Integration role:** Supports removal and preservation-path tests.
- **Risks/study notes:** Behavior differences across providers tested elsewhere.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_set_test.go`
- **Purpose:** Builder for `podman machine set`.
- **Important symbols:** mutable fields for resources/rootful/user-mode/import-native-ca.
- **Dependencies:** `strconv`; `machineTestBuilder`.
- **Integration role:** Used in settings mutation tests.
- **Risks/study notes:** Has `importNativeCA` field in builder but no fluent setter in this file (feature may be unused from tests).

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_ssh_test.go`
- **Purpose:** Builder for `podman machine ssh`.
- **Important symbols:** optional machine name and passthrough ssh command args.
- **Integration role:** Gateway for many in-guest assertions.
- **Risks/study notes:** `username` field/setter is currently unused (`nolint`).

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_start_test.go`
- **Purpose:** Builder for `podman machine start`.
- **Important symbols:** `quiet`, `noInfo`, `updateConnection`; `ptrBool` helper.
- **Integration role:** Used by start and connection-default tests.
- **Risks/study notes:** Flag ordering and name injection handled centrally.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_stop_test.go`
- **Purpose:** Builder for `podman machine stop`.
- **Important symbols:** optional machine name only.
- **Integration role:** stop lifecycle tests.
- **Risks/study notes:** Value receiver on `buildCmd` is fine here (stateless).

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_system_connection_list_test.go`
- **Purpose:** Builder for `podman system connection list`.
- **Important symbols:** optional `--format`.
- **Integration role:** Used when validating default connection transitions.
- **Risks/study notes:** Narrow scope by design.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_test.go`
- **Purpose:** Core test harness utilities and abstractions.
- **Important symbols/config:** `machineTestBuilder`, `machineSession`, `runWrapper`, timeouts, output parsers, `BeValidJSON`, provider skip helpers, env-derived `PODMAN_BINARY`/`MACHINE_TEST_TIMEOUT`.
- **Dependencies:** Ginkgo/Gomega/gexec, `machine.InspectInfo`, `define.VMType`, `stringid`.
- **Integration role:** Foundation used by nearly every e2e file; centralizes process execution, timeout kill/diagnostics, random naming, and inspect helper.
- **Risks/study notes:** `outputToString()` normalizes whitespace (can hide formatting differences); shared mutable `mb` object can race under parallel goroutines (acknowledged in `start_test.go`).

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_unix_test.go`
- **Purpose:** Unix-platform helpers (build-tagged).
- **Important symbols:** `fakeImagePath = os.DevNull`, `pgrep` wrapper (hardcoded `gvproxy`), no-op `initPlatform/cleanupPlatform`, `withFakeImage`.
- **Integration role:** Speeds tests that do not require booting full VM image.
- **Risks/study notes:** `pgrep` ignores input arg; helper only safe for specific gvproxy checks.

## `sources/virtualization-containers/podman/pkg/machine/e2e/config_windows_test.go`
- **Purpose:** Windows-platform helpers and setup.
- **Important symbols/config:** `podmanBinary` path, `initPlatform` Hyper-V fake VHDX creation, `pgrep` via `tasklist.exe`, `runWslCommand`, provider-aware `withFakeImage`.
- **Dependencies:** `hypervctl`, Ginkgo/gexec, provider enums.
- **Integration role:** Supplies Windows-only bootstrapping and process probing needed by cross-platform tests.
- **Risks/study notes:** Cleanup attempts file removal even when path empty; behavior differs by provider and host permissions.

## `sources/virtualization-containers/podman/pkg/machine/e2e/cp_test.go`
- **Purpose:** End-to-end coverage for `podman cp` and `podman machine cp`.
- **Important symbols:** extensive scenario matrix: host↔container, container↔container, stdin tar import, host↔guest via SCP, permission/error semantics by OS.
- **Dependencies:** tar creation, runtime-conditional expectations, `cpMachine`, `sshMachine`, remote container lifecycle.
- **Integration role:** Validates copy semantics, metadata preservation, and path parsing edge-cases (including Windows `C` ambiguity).
- **Risks/study notes:** Error-string assertions are platform-specific and brittle; broad test scope means high flake surface if remote timings vary.

## `sources/virtualization-containers/podman/pkg/machine/e2e/help_test.go`
- **Purpose:** Verifies help output command naming excludes `.exe` suffix.
- **Important symbols:** `helpMachine`; output substring assertion.
- **Integration role:** UX consistency check for command usage text.
- **Risks/study notes:** Depends on exact help text format.

## `sources/virtualization-containers/podman/pkg/machine/e2e/info_test.go`
- **Purpose:** Tests `podman machine info` baseline, template format, and JSON unmarshalling.
- **Important symbols:** `entities.MachineInfo`; machine count delta after init with fake image.
- **Dependencies:** `jsoniter`, `infoMachine`, `initMachine`.
- **Integration role:** Confirms reporting API correctness for human and machine-readable outputs.
- **Risks/study notes:** Assumes numeric output parseable after whitespace normalization.

## `sources/virtualization-containers/podman/pkg/machine/e2e/init_test.go`
- **Purpose:** Largest init behavior suite: validation errors, resources, playbook, rootful/rootless socket links, provider handling, config compatibility, cleanup on failure, rosetta flags.
- **Important symbols/config:** `p4Config`, `rosettaConfig`, provider skip helpers, username/subid checks, `withProvider`, `withUpdateConnection`.
- **Dependencies:** `mem.VirtualMemory`, `strongunits`, provider registry, `entities.ListReporter`, ssh checks.
- **Integration role:** Canonical verification of machine creation semantics and cross-version resilience.
- **Risks/study notes:** Heavy reliance on exact stderr strings and host capabilities; includes skipped rosetta path and provider-dependent behavior that can drift.

## `sources/virtualization-containers/podman/pkg/machine/e2e/init_windows_test.go`
- **Purpose:** Windows-only init scenarios (WSL user-mode networking, pre-existing VM protection, Hyper-V HVSock registry lifecycle).
- **Important symbols:** `vsock.LoadAllHVSockRegistryEntriesByPurpose`, Hyper-V VM creation with dummy VHDX, WSL export/import flow.
- **Dependencies:** `go-winio/vhd`, `hypervctl`, `hyperv/vsock`.
- **Integration role:** Guards Windows-specific safety and registry resource management.
- **Risks/study notes:** Touches host-level virtualization state; cleanup robustness is critical to avoid persistent side effects.

## `sources/virtualization-containers/podman/pkg/machine/e2e/inspect_test.go`
- **Purpose:** Tests inspect error handling, formatting, multi-machine behavior, and socket uniqueness.
- **Important symbols:** `inspectMachine.withFormat`, JSON unmarshal into `machine.InspectInfo`.
- **Integration role:** Ensures inspect output is stable for downstream consumers and machine isolation.
- **Risks/study notes:** Template error assertions use exact message text.

## `sources/virtualization-containers/podman/pkg/machine/e2e/list_test.go`
- **Purpose:** Verifies `machine list` output modes and correctness (quiet/noheading/template/json/human/byte formats, running state messaging).
- **Important symbols:** `stripAsterisk`, `entities.ListReporter`, `withFormat("json")`.
- **Dependencies:** runtime/provider skip logic; start without wait for transient-state checks.
- **Integration role:** Covers primary machine inventory UX/API.
- **Risks/study notes:** Timing-sensitive logic around startup state and “Currently running” text may be flaky.

## `sources/virtualization-containers/podman/pkg/machine/e2e/machine_pull_test.go`
- **Purpose:** Pulls OCI machine disk artifact and decompresses into test image path.
- **Important symbols/config:** `pullOCITestDisk`, `ocipull.NewOCIArtifactPull`, `compression.Decompress`, globals `fqImageName`/`suiteImageName`.
- **Dependencies:** machine `define.MachineFile`, image types optional TLS verify, runtime OS for naming.
- **Integration role:** Supplies shared test disk used by suite setup.
- **Risks/study notes:** Network/registry dependency and compression handling are critical suite prerequisites.

## `sources/virtualization-containers/podman/pkg/machine/e2e/machine_test.go`
- **Purpose:** Suite bootstrap/teardown and environment isolation for all e2e tests.
- **Important symbols/config:** `BeforeSuite` pull + `initPlatform`, `BeforeEach setup()` creating isolated HOME/XDG dirs and SSH config, `SynchronizedAfterSuite` timings + cleanup, `setTmpDir` policy.
- **Dependencies:** Ginkgo suite hooks, provider detection, shared image globals, container config parsing.
- **Integration role:** Orchestrates deterministic test environment and provider-specific setup.
- **Risks/study notes:** Global mutable state (`mb`, `tmpDir`, env vars) is necessary but can interact badly with parallelism; macOS TMPDIR constraints enforced here.

## `sources/virtualization-containers/podman/pkg/machine/e2e/os_test.go`
- **Purpose:** Negative/compat test for `machine os apply`.
- **Important symbols:** Provider-conditional expected error (unsupported WSL vs VM does not exist).
- **Integration role:** Ensures command failure surfaces correctly by provider.
- **Risks/study notes:** Minimal positive-path coverage; mostly error-text check.

## `sources/virtualization-containers/podman/pkg/machine/e2e/proxy_test.go`
- **Purpose:** Verifies proxy env propagation into machine on start and update across restarts.
- **Important symbols/config:** `HTTP_PROXY`, `HTTPS_PROXY`, `NO_PROXY` with special-character credentials.
- **Dependencies:** `startMachine`, `sshMachine`, env mutation.
- **Integration role:** Confirms startup scripts correctly pass and refresh proxy settings.
- **Risks/study notes:** Host env side effects mitigated by deferred unsets; exact multiline output expected for final assertion.

## `sources/virtualization-containers/podman/pkg/machine/e2e/reset_test.go`
- **Purpose:** Covers `machine reset` from empty state and with existing running/idle machines.
- **Important symbols:** `resetMachine.withForce`, list length assertions pre/post reset.
- **Integration role:** Validates global cleanup semantics.
- **Risks/study notes:** Assumes reset always safe/idempotent in test-isolated HOME.

## `sources/virtualization-containers/podman/pkg/machine/e2e/rm_test.go`
- **Purpose:** Tests machine removal semantics including force behavior, running VM constraints, saved assets, connection defaults, shared SSH key retention.
- **Important symbols/config:** `withSaveIgnition`, `withSaveImage`, rootful default connection rename (`-root`), shared identity checks.
- **Dependencies:** inspect format queries, provider conditional for ignition.
- **Integration role:** Critical lifecycle deletion and resource-retention verification.
- **Risks/study notes:** Strong dependence on connection naming conventions and filesystem layout under test HOME.

## `sources/virtualization-containers/podman/pkg/machine/e2e/set_test.go`
- **Purpose:** Validates `machine set` resource and mode mutations plus provider-specific constraints.
- **Important symbols:** rejection of excessive CPU/memory, disk shrink prevention, rootful toggle effects, WSL unsupported mutations.
- **Dependencies:** runtime CPU count, in-guest SSH checks, `setMachine`.
- **Integration role:** Ensures post-init configuration mutation behavior is correct and guarded.
- **Risks/study notes:** Mixes command-level and in-guest assertions; several checks depend on text output and host/provider specifics.

## `sources/virtualization-containers/podman/pkg/machine/e2e/ssh_test.go`
- **Purpose:** Verifies ssh behavior for invalid/non-running/running machines, exit code propagation, and rootfulness transitions.
- **Important symbols:** dual invocation forms (`machine ssh` vs `podman machine ssh`), expected users (`core`/`user`/`root`) by provider/mode.
- **Dependencies:** `setMachine.withRootful`, provider checks.
- **Integration role:** Confirms primary guest-access command path and semantics.
- **Risks/study notes:** WSL emits extra ssh keychain noise, so stderr assertions are conditional.

## `sources/virtualization-containers/podman/pkg/machine/e2e/start_test.go`
- **Purpose:** Comprehensive `machine start` behavior tests: normal, duplicate starts, SSH port conflict recovery, targeted start, parallel starts, connection default updates, native CA import paths.
- **Important symbols/config:** `mapToPort`, `addSystemConnection`, `SysConns`, `getSystemConnectionsAsSysConns`, `withUpdateConnection`, `withImportNativeCA`.
- **Dependencies:** URL parsing, socket listeners, concurrent goroutines, inspect/list/system-connection commands.
- **Integration role:** Validates startup orchestration and side effects on connection management.
- **Risks/study notes:** Contains acknowledged shared-builder race workaround; one assertion appears malformed (`ContainSubstring` with `%s` formatting args) and may not test intended string.

## `sources/virtualization-containers/podman/pkg/machine/e2e/stop_test.go`
- **Purpose:** Tests stop on bad name, idempotent stopping, and `LastUp` timestamp update.
- **Important symbols:** RFC3339 parse of formatted `LastUp`.
- **Dependencies:** `inspectMachine.withFormat`.
- **Integration role:** Validates shutdown semantics and metadata update.
- **Risks/study notes:** Time-based assertion may be sensitive to clock/timezone formatting but uses strict parse.

## `sources/virtualization-containers/podman/pkg/machine/e2e/test-tls.crt`
- **Purpose:** Self-signed test certificate used by TLS regression tests.
- **Important symbols/config:** CN `test.podman.io`, SAN includes `127.0.0.1`, long validity window.
- **Integration role:** Enables deterministic “unknown/invalid cert” validation paths in `basic_test.go`.
- **Risks/study notes:** Test-only secret material; should never be reused for real trust.

## `sources/virtualization-containers/podman/pkg/machine/e2e/test-tls.key`
- **Purpose:** Private key paired with `test-tls.crt` for local HTTPS test server.
- **Integration role:** Required for `ServeTLS` branch in `testImagePullTLS`.
- **Risks/study notes:** Sensitive by nature even in tests; keep scoped to test fixtures and avoid accidental production use.

