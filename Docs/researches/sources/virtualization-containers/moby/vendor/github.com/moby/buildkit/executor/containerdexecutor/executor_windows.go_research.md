# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/containerdexecutor/executor_windows.go

Source group: `group-033559-ab418456b4d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/containerdexecutor/executor.go`

- **Purpose**
  - Core `containerdExecutor` implementation for BuildKit’s executor interface: create/run containers, exec additional processes, manage lifecycle, and normalize IO/signal/exit handling.
- **Important symbols / configuration**
  - `containerdExecutor` fields: `client`, `networkProviders`, `cgroupParent`, `dnsConfig`, `apparmorProfile`, `selinux`, `traceSocket`, `rootless`, `hypervIsolation`, `runtime`, `cdiManager`.
  - `ExecutorOptions` wires all runtime/platform/network/security options.
  - `Run(...)`: validates container ID, tracks running state, prepares env, creates OCI spec/container/task, starts process, waits for exit.
  - `Exec(...)`: waits until existing task is truly `Running` (poll + `details.done` channel), derives process spec, executes extra process.
  - `runProcess(...)`: central wait/start/kill/resize/signal loop; validates exit code set (`ValidExitCodes`) and maps failures to `gatewayapi.ExitError`.
  - `OnCreateRuntimer`: optional network-namespace hook analogous to OCI `createRuntime`.
- **Dependencies**
  - containerd client/task/cio APIs, BuildKit executor/OCI/network helpers, OpenTelemetry tracing, `gatewayapi.ExitError`, `identity.NewID`, `iohelper.NopWriteCloser`.
- **Integration role**
  - Orchestrates platform-specific helpers (`prepareExecutionEnv`, `ensureCWD`, `createOCISpec`, `getTaskOpts`, `setArgs`) implemented in `_unix.go` / `_windows.go`.
  - Acts as bridge between BuildKit solver execution requests and containerd runtime primitives.
- **Risks / edge cases**
  - `Exec` readiness polling can race with fast-failing containers; handled via `details.done`, but still timing-sensitive.
  - `runProcess` starts goroutines for resize/signal; correctness depends on channel discipline and cancellation flow.
  - Kill-on-cancel timeout (`10s`) may report `"failed to kill process on cancel"` if shim/runtime misbehaves.
  - `fixProcessOutput` masks missing stdio by discarding output; can hide diagnostics if callers forget streams.
- **Study notes**
  - Focus on deferred cleanup ordering in `Run` (running map removal, container/task delete, start signal close).
  - Trace events (`Container created/started/exited`) are useful for end-to-end execution timeline analysis.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/containerdexecutor/executor_unix.go`

- **Purpose**
  - Unix-specific environment prep, user resolution, OCI spec shaping, rootfs task options, and argv wiring.
- **Important symbols / configuration**
  - `getUserSpec`: resolves user via rootfs (`oci.GetUser`) or direct parse (`oci.ParseUIDGID`).
  - `prepareExecutionEnv`: creates resolv/hosts via `oci.GetResolvConf` + `oci.GetHostsFile`, mounts root snapshot, stores `details.rootfsPath` and `rootMounts`, registers cleanup stack.
  - `ensureCWD`: validates cwd path under rootfs (`fs.RootPath`), creates it with container user ownership.
  - `createOCISpec`: calls `oci.GenerateSpec` with security/runtime/network knobs; applies readonly rootfs and rootless conversion.
  - `getTaskOpts`: bind-mount rootfs (`rbind`), FreeBSD uses `nullfs`.
  - `setArgs`: Linux/Unix uses `spec.Args`.
- **Dependencies**
  - BuildKit `oci` + `snapshot` packages, containerd OCI/spec opts, continuity FS path safety, rootless spec converter, `moby/sys/user`.
- **Integration role**
  - Supplies all Unix behavior consumed by generic `Run`/`Exec`, especially rootfs-path-based user/cwd semantics and DNS/hosts injection.
- **Risks / edge cases**
  - Multiple layered releasers require strict ordering; leakage possible if new cleanup paths are added incorrectly.
  - `ensureCWD` depends on passwd/group resolution inside mounted rootfs; malformed images can fail execution.
  - Rootless conversion may conflict with spec options if upstream assumptions change.
- **Study notes**
  - Track how `details.rootfsPath` is reused later (user lookup in `Exec`, task rootfs bind mount).
  - `os.OpenRoot(w.root)` use suggests hardened path handling for state files.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/containerdexecutor/executor_windows.go`

- **Purpose**
  - Windows-specific variant for user/cwd/spec/task setup and command-line argument behavior.
- **Important symbols / configuration**
  - `getUserSpec`: sets `specs.User.Username` only.
  - `prepareExecutionEnv`: mounts root snapshot and stores `details.rootMounts`; no resolv/hosts generation.
  - `ensureCWD`: mounts local rootfs temporarily, validates path, creates directory (UID/GID ignored on Windows).
  - `createOCISpec`: adds `WithUser(meta.User)` and optional `WithWindowsHyperV` when `hypervIsolation` enabled.
  - `getTaskOpts`: passes native `rootMounts` to `ctd.WithRootFS`.
  - `setArgs`: joins argv into single `spec.CommandLine`.
- **Dependencies**
  - containerd client/OCI opts, BuildKit `oci` + `snapshot`, continuity FS, Windows-compatible user mkdir helper.
- **Integration role**
  - Provides platform-specific compatibility while keeping shared lifecycle logic in `executor.go`.
- **Risks / edge cases**
  - `strings.Join(args, " ")` for `CommandLine` can mis-handle quoting/escaping for complex arguments.
  - Cleanup in `prepareExecutionEnv` ignores releaser return errors.
  - Empty resolv/hosts parameters rely on Windows networking assumptions in `oci.GenerateSpec`.
- **Study notes**
  - Compare with Unix path to understand why Windows uses mounts directly (`rootMounts`) instead of persistent `rootfsPath`.
  - Hyper-V isolation flag is a key runtime behavior switch worth tracing to caller config.

