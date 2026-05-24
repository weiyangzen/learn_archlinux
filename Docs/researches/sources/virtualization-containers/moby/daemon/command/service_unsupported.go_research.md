# Research: sources/virtualization-containers/moby/daemon/command/service_unsupported.go

Source group: `group-032408-b16d09a8857c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/command/cobra.go`
- **Purpose:** Normalizes `dockerd` root command UX (usage/help templates, flag error behavior, version string).
- **Key symbols/config:** `SetupRootCommand`, `FlagErrorFunc` (returns `StatusError` with exit code `125`), `wrappedFlagUsages`, `usageTemplate`, `helpTemplate`.
- **Dependencies:** `spf13/cobra`, `moby/term` for terminal width detection.
- **Integration role:** Shared command-surface policy for daemon CLI output and error formatting.
- **Risks/study notes:** `wrappedFlagUsages` falls back to width `80`; very narrow terminals may still wrap awkwardly. Error text intentionally mirrors Docker CLI conventions.

### `sources/virtualization-containers/moby/daemon/command/config.go`
- **Purpose:** Registers cross-platform daemon flags and binds them into `config.Config`.
- **Key symbols/config:** `installCommonConfigFlags`; many config knobs (registry, storage, DNS, logging, TLS-adjacent proxy, metrics, runtimes, features, CDI/NRI); generic `stringVar[T]` for enum-like string flags.
- **Dependencies:** `pflag`, `daemon/config`, daemon opts helpers (`opts`, `dopts`), registry validators, containerd log format type.
- **Integration role:** Central flag-to-config mapping used before config file merge/validation.
- **Risks/study notes:** Hidden/deprecated flags preserve compatibility (`mtu` on Windows, `restart` deprecated). Flag defaults can interact subtly with config-file values.

### `sources/virtualization-containers/moby/daemon/command/config_unix.go`
- **Purpose:** Adds Unix-only daemon flags (networking, cgroups, namespaces, seccomp, userns, rootless, runtime).
- **Key symbols/config:** `installConfigFlags` (unix build tag), especially bridge/network/security flags and `--default-shm-size`.
- **Dependencies:** `daemon/config`, `daemon/pkg/opts`, `net`, `pflag`.
- **Integration role:** Completes daemon CLI config surface on Unix after `installCommonConfigFlags`.
- **Risks/study notes:** Large number of booleans with security/network implications (`iptables`, `ip-forward`, `userland-proxy`, `icc`) increases misconfiguration risk.

### `sources/virtualization-containers/moby/daemon/command/config_unix_test.go`
- **Purpose:** Verifies parsing/behavior of Unix-specific SHM-size flag.
- **Key symbols/config:** `TestDaemonParseShmSize`.
- **Dependencies:** `config.New`, `pflag`, `gotest.tools`.
- **Integration role:** Regression guard for `--default-shm-size` default and override path.
- **Risks/study notes:** Narrow scope; only SHM parsing covered here, not broader Unix flag matrix.

### `sources/virtualization-containers/moby/daemon/command/config_windows.go`
- **Purpose:** Adds Windows-only config flags and no-op certificate-dir configurator.
- **Key symbols/config:** `installConfigFlags` (fixed-cidr/bridge/group), `configureCertsDir` no-op.
- **Dependencies:** `daemon/config`, `pflag`.
- **Integration role:** Windows complement to common flags.
- **Risks/study notes:** Minimal Windows flag surface; behavior differences vs Unix are intentional and significant for portability.

### `sources/virtualization-containers/moby/daemon/command/daemon.go`
- **Purpose:** Core daemon bootstrap, runtime wiring, API serving, reload/shutdown orchestration, config load/normalize/validate.
- **Key symbols/config:** `daemonCLI`, `newDaemonCLI`, `start`, `loadDaemonCliConfig`, `loadListeners`, `initBuildkit`, `buildRouters`, TLS config helpers, proxy/log config, CDI handling, containerd initialization hooks.
- **Dependencies:** Broad: daemon core, buildkit, containerd, OTEL, HTTP/gRPC, routers, plugin/authz, cluster, rootless/homedir/userns.
- **Integration role:** Main control-plane entrypoint connecting config, runtime subsystems, network listeners, API routers, and lifecycle events.
- **Risks/study notes:** High complexity and many side effects (env mutation, filesystem creation, socket binding, goroutines). Ordering is critical (e.g., plugin restore before authz validation, readiness notifications, graceful shutdown paths). Security-sensitive path: TCP listener warnings/deprecations when TLS verify absent.

### `sources/virtualization-containers/moby/daemon/command/daemon_freebsd.go`
- **Purpose:** FreeBSD stubs for platform hooks.
- **Key symbols/config:** no-op `preNotifyReady`, `notifyReady`, `notifyReloading`, `notifyStopping`, `validateCPURealtimeOptions`.
- **Dependencies:** `daemon/config`.
- **Integration role:** Satisfies platform abstraction with no systemd/CPU-RT enforcement.
- **Risks/study notes:** Behavior intentionally reduced; feature parity differs from Linux.

### `sources/virtualization-containers/moby/daemon/command/daemon_linux.go`
- **Purpose:** Linux-specific platform policy (userns/snapshotter compatibility, systemd notifications, CPU realtime validation).
- **Key symbols/config:** `setPlatformOptions`, `notifyReady/Stopping/Reloading`, `validateCPURealtimeOptions`.
- **Dependencies:** containerd cgroups mode, systemd sd_notify, daemon remap logic, kernel sysinfo.
- **Integration role:** Injects Linux-only safety checks and service manager integration into startup/reload.
- **Risks/study notes:** Hard failure when userns remap + explicit `containerd-snapshotter=true`; auto-disables snapshotter otherwise (behavioral surprise possible but documented in code).

### `sources/virtualization-containers/moby/daemon/command/daemon_linux_test.go`
- **Purpose:** Tests Linux listener/socket-activation edge case and userns/snapshotter platform option logic.
- **Key symbols/config:** two-phase reexec listener test (`TestLoadListenerNoAddr`), `TestC8dSnapshotterWithUsernsRemap`.
- **Dependencies:** `reexec`, `unix`, `config`, `cmp`.
- **Integration role:** Protects fragile startup paths tied to fd:// activation and remap feature gating.
- **Risks/study notes:** Reexec-based tests are complex; good fidelity but harder to debug when failing.

### `sources/virtualization-containers/moby/daemon/command/daemon_test.go`
- **Purpose:** Broad unit coverage for config loading/merging/conflicts, TLS/log options, CDI dirs, and OTEL leak regression.
- **Key symbols/config:** `defaultOptions`, many `TestLoadDaemonCli...`, `TestConfigureDaemonLogs`, `TestCDISpecDirs`, `TestOtelMeterLeak`.
- **Dependencies:** `config`, `pflag`, `gotest.tools`, `otel`, `cmpopts`.
- **Integration role:** Main safety net for config semantics and regression-prone runtime defaults.
- **Risks/study notes:** Excellent config-path coverage; runtime orchestration in `start` remains mostly outside this unit file.

### `sources/virtualization-containers/moby/daemon/command/daemon_unix.go`
- **Purpose:** Unix helpers for config path defaults, umask, SIGHUP reload trap, swarm runtime dir, daemon port reservation, cgroup parent, containerd init selection.
- **Key symbols/config:** `getDefaultDaemonConfigDir/File`, `setDefaultUmask`, `setupConfigReloadTrap`, `allocateDaemonPort`, `newCgroupParent`, `initContainerd`.
- **Dependencies:** `unix`, signal handling, DNS/IP lookup, portallocator, homedir, daemon/systemd detection.
- **Integration role:** Supplies Unix execution primitives consumed by generic startup/config code.
- **Risks/study notes:** Port allocation depends on hostname resolution; unexpected DNS results can affect reservation behavior.

### `sources/virtualization-containers/moby/daemon/command/daemon_unix_test.go`
- **Purpose:** Validates Unix config merge behavior for flags/network/map options and boolean default normalization.
- **Key symbols/config:** tests for daemon flags precedence, network fields (`bip`, `bip6`, `ip`), `log-opts`, `userland-proxy` reload behavior.
- **Dependencies:** `config`, `gotest.tools`, temp fs files.
- **Integration role:** Guards common Unix config-file + flag interactions.
- **Risks/study notes:** Focused on parsing/merge semantics; doesn’t exercise runtime effects of those values.

### `sources/virtualization-containers/moby/daemon/command/daemon_windows.go`
- **Purpose:** Windows platform hooks for config paths, service readiness callbacks, config reload signaling via Win32 event, runtime/containerd selection.
- **Key symbols/config:** `setPlatformOptions` (pidfile under data-root), `preNotifyReady`, `setupConfigReloadTrap`, Windows-specific `initContainerd`.
- **Dependencies:** `x/sys/windows`, `containerd/log`, Windows service globals (`service` from service file).
- **Integration role:** Bridges daemon lifecycle with Windows service model and runtime constraints.
- **Risks/study notes:** Several no-op Unix analogs (`allocateDaemonPort`, `newCgroupParent`) mean different safety behavior vs Unix.

### `sources/virtualization-containers/moby/daemon/command/docker.go`
- **Purpose:** Constructs top-level `dockerd` cobra command and runner abstraction.
- **Key symbols/config:** `newDaemonCommand`, global `honorXDG` init, `Runner` interface, `daemonRunner`, `NewDaemonRunner`.
- **Dependencies:** `cobra`, daemon config/options installers, rootless detection, buildkit apicaps export.
- **Integration role:** CLI entry wiring from argv to `newDaemonCLI` and `runDaemon`.
- **Risks/study notes:** `honorXDG` global is set at init time from rootless runtime context; affects path defaults across daemon modules.

### `sources/virtualization-containers/moby/daemon/command/docker_unix.go`
- **Purpose:** Unix glue for starting daemon and directing logs to stderr.
- **Key symbols/config:** `runDaemon`, `initLogging`.
- **Dependencies:** `containerd/log`.
- **Integration role:** Platform-specific implementation expected by shared command layer.
- **Risks/study notes:** Minimal file; behavior differences handled elsewhere.

### `sources/virtualization-containers/moby/daemon/command/docker_windows.go`
- **Purpose:** Windows glue for service-aware startup and ETW logging hook setup.
- **Key symbols/config:** `runDaemon` (register/run service path), `initLogging` (stdout + ETW hook).
- **Dependencies:** Windows service init (`initService`), `etwlogrus`, containerd log.
- **Integration role:** Ensures daemon lifecycle integrates with SCM and Windows event logging.
- **Risks/study notes:** Service/global state coupling means failures can be split between CLI and SCM contexts.

### `sources/virtualization-containers/moby/daemon/command/error.go`
- **Purpose:** Defines command-level structured error type with status code.
- **Key symbols/config:** `StatusError`, `Error()`.
- **Dependencies:** stdlib `fmt`.
- **Integration role:** Used for CLI-consistent exit semantics (e.g., flag errors).
- **Risks/study notes:** Message format includes status/code only; consumers must preserve `StatusCode` separately for process exit behavior.

### `sources/virtualization-containers/moby/daemon/command/grpclog.go`
- **Purpose:** Reduces grpc logger verbosity by remapping severity levels.
- **Key symbols/config:** `configureGRPCLog`.
- **Dependencies:** `grpclog`, containerd structured log.
- **Integration role:** Called by runner before command execution to tame grpc noise globally.
- **Risks/study notes:** Severity remap can hide urgency if downstream expectations assume grpc default levels.

### `sources/virtualization-containers/moby/daemon/command/httphandler.go`
- **Purpose:** Multiplexes HTTP API and gRPC on same server; configures gRPC server tracing/interceptors.
- **Key symbols/config:** `httpHandler.ServeHTTP`, `newGRPCServer`, `unaryInterceptor`.
- **Dependencies:** gRPC, OTEL grpc instrumentation, BuildKit tracing/error wrappers, containerd defaults/log.
- **Integration role:** Core request-plane bridge enabling API + BuildKit gRPC traffic on shared listeners.
- **Risks/study notes:** Routing depends on HTTP/2 + `Content-Type` prefix `application/grpc`; malformed proxies/clients may misroute.

### `sources/virtualization-containers/moby/daemon/command/main_linux_test.go`
- **Purpose:** TestMain wiring for reexec-based Linux listener tests.
- **Key symbols/config:** `TestMain`, `reexec.Register`, `reexec.Init`.
- **Dependencies:** `moby/sys/reexec`.
- **Integration role:** Enables multi-phase child-process test flows.
- **Risks/study notes:** Global test harness behavior; failures can look non-local.

### `sources/virtualization-containers/moby/daemon/command/metrics.go`
- **Purpose:** Starts optional Prometheus-style metrics endpoint.
- **Key symbols/config:** `startMetricsServer` (`/metrics`, TCP listener, goroutine serve loop).
- **Dependencies:** `docker/go-metrics`, `net/http`, shared `allocateDaemonPort`.
- **Integration role:** Sidecar observability endpoint started during daemon startup when `metrics-addr` is configured.
- **Risks/study notes:** No auth/TLS in this function; deployment must secure binding/address externally.

### `sources/virtualization-containers/moby/daemon/command/options.go`
- **Purpose:** Defines daemon CLI option structure, TLS/env-derived defaults, flag registration, and post-parse defaulting logic.
- **Key symbols/config:** constants (`FlagTLS`, `FlagTLSVerify`, defaults), globals from env (`DOCKER_CONFIG`, `DOCKER_CERT_PATH`, `DOCKER_TLS_VERIFY`), `daemonOptions`, `installFlags`, `setDefaultOptions`.
- **Dependencies:** `pflag`, `tlsconfig`, `daemon/config`, `homedir`, daemon host opts parser.
- **Integration role:** Front-door argument/env normalization before config merge in `loadDaemonCliConfig`.
- **Risks/study notes:** Uses package-level mutable globals for env-derived paths; test isolation and init-order assumptions matter.

### `sources/virtualization-containers/moby/daemon/command/options_test.go`
- **Purpose:** Verifies TLS flag parsing and default cert path resolution.
- **Key symbols/config:** `TestCommonOptionsInstallFlags`, `TestCommonOptionsInstallFlagsWithDefaults`.
- **Dependencies:** `pflag`, `gotest.tools`, `filepath`.
- **Integration role:** Regression checks for option parsing contract.
- **Risks/study notes:** Does not cover env-mutation edge cases around shared globals (`configDir`, `dockerCertPath`).

### `sources/virtualization-containers/moby/daemon/command/required.go`
- **Purpose:** Enforces no-positional-args rule for daemon command and formats user-facing errors.
- **Key symbols/config:** `NoArgs`.
- **Dependencies:** `cobra`, `pkg/errors`, `strings`.
- **Integration role:** Assigned as cobra `Args` validator in command setup.
- **Risks/study notes:** Returns full usage text when subcommands exist; error text is intentionally CLI-UX specific.

### `sources/virtualization-containers/moby/daemon/command/service_unsupported.go`
- **Purpose:** No-op service flag installer for non-Windows builds.
- **Key symbols/config:** `installServiceFlags` empty implementation.
- **Dependencies:** `pflag`.
- **Integration role:** Keeps cross-platform command construction unified.
- **Risks/study notes:** Prevents unsupported service flags from appearing on Unix.

### `sources/virtualization-containers/moby/daemon/command/service_windows.go`
- **Purpose:** Full Windows service integration: flag handling, SCM registration/unregistration, service execution loop, event log hook, panic-file redirection.
- **Key symbols/config:** service flags (`--service-name`, `--register-service`, `--unregister-service`, hidden `--run-service`), `initService`, `handler.Execute`, `registerService`, `unregisterService`, `etwHook`, `initPanicFile`/`removePanicFile`.
- **Dependencies:** Windows svc/mgr/eventlog APIs, containerd log, daemon system check.
- **Integration role:** Owns Windows daemon lifecycle under SCM, including config reload via `ParamChange` and graceful stop signaling.
- **Risks/study notes:** Global mutable state (`service`, handles/files) and OS-handle manipulation are high-risk areas; failures may affect logging visibility or cleanup.

