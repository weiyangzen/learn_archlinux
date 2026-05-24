# Research: sources/virtualization-containers/containerd/integration/failpoint/cmd/runc-fp/delayexec.go

Source group: `group-028449-a2de3ff15f37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/integration/failpoint/cmd/runc-fp/delayexec.go`

- **Purpose**
  - Implements a failpoint interceptor (`delayExec`) that blocks `runc exec` until an external test trigger arrives, to force race windows around exec/container lifecycle.
  - Linux-only (`//go:build linux`).

- **Important symbols / configuration**
  - `delayExec(ctx, method invoker)`: detects exec invocation by scanning `os.Args` for `,exec,`; non-exec calls pass through.
  - `delay()`: coordinates two FIFOs: signal “ready”, then wait for “delay release”.
  - `fifoFromProcessEnv()`: resolves FIFO paths from exec process env vars:
    - `failpoint.DelayExecReadyEnv`
    - `failpoint.DelayExecDelayEnv`
  - `processEnvironment()`: parses `--process <specFile>` from CLI args, unmarshals OCI `specs.Process`, builds env map from `spec.Env`.

- **Dependencies**
  - External: `github.com/containerd/containerd/v2/integration/failpoint`, `github.com/containerd/containerd/v2/pkg/fifosync`, `github.com/opencontainers/runtime-spec/specs-go`, `logrus`.
  - Standard: JSON/file IO/string parsing.

- **Integration role**
  - Registered as profile `delayExec` in `main.go` failpoint profile map.
  - Used by integration tests to synchronize with this wrapper process through FIFOs.

- **Risks / edge cases**
  - Exec detection via string search on joined args is brittle (argument-format dependent).
  - `processEnvironment` requires `--process`; fails hard otherwise.
  - Env duplicates in OCI spec are collapsed (`map` overwrite), called out by in-code comment.
  - File descriptor from `os.OpenFile` in `processEnvironment` is not explicitly closed.
  - Blocking wait can hang tests if FIFO signaling is misconfigured.

- **Study notes**
  - Understand expected CLI shape from `go-runc` wrapper to validate `os.Args` assumptions.
  - Trace where `DelayExecReadyEnv`/`DelayExecDelayEnv` are injected in tests.

---

### `sources/virtualization-containers/containerd/integration/failpoint/cmd/runc-fp/issue9103.go`

- **Purpose**
  - Reproduces issue pattern from containerd issue #9103 by killing `runc init` right after successful `create`.
  - Linux-only failpoint interceptor.

- **Important symbols / configuration**
  - `issue9103KillInitAfterCreate(ctx, method invoker)`:
    - Detects create command via `,create,` arg match.
    - Runs normal invocation first (`method(ctx)`), then on create:
      - Reads `init.pid`
      - Parses PID
      - Sends `SIGKILL`
      - Sleeps 3s to allow shim SIGCHLD handling/cleanup

- **Dependencies**
  - Standard library only (`os`, `syscall`, `time`, parsing helpers).

- **Integration role**
  - Registered as profile `issue9103` in `main.go`.
  - Test harness can select this profile via OCI annotation to force post-create init death behavior.

- **Risks / edge cases**
  - Assumes `init.pid` exists in current working directory and contains plain PID.
  - Fixed `3s` sleep is timing-sensitive and may be flaky across environments.
  - Hard kill (`SIGKILL`) skips graceful paths by design; can leave state that differs from real-world failure modes.

- **Study notes**
  - Correlate with issue #9103 test expectations to confirm why post-create timing matters.
  - Check whether shim cleanup observation has stronger signals than sleep in adjacent test code.

---

### `sources/virtualization-containers/containerd/integration/failpoint/cmd/runc-fp/main.go`

- **Purpose**
  - Entry point for `runc-fp`: a wrapper around `runc` that applies a selected failpoint “profile” interceptor.
  - Linux-only.

- **Important symbols / configuration**
  - `failpointProfileKey = "oci.runc.failpoint.profile"`: OCI annotation key selecting behavior.
  - `invoker` / `invokerInterceptor`: function types enabling interceptor pattern.
  - `failpointProfiles` map:
    - `"issue9103"` -> `issue9103KillInitAfterCreate`
    - `"delayExec"` -> `delayExec`
  - `setupLog()`:
    - Requires `--log <path>` in args.
    - Writes JSON logs via `logrus` to same log file pattern used by go-runc.
  - `defaultRuncInvoker(ctx)`:
    - Executes `runc` with original args (`os.Args[1:]`).
    - Sets `Pdeathsig=SIGKILL` so child dies if parent exits.
  - `failpointProfileFromOCIAnnotation()`:
    - Reads OCI spec via `oci.ReadSpec(oci.ConfigFilename)`.
    - Fetches required annotation; validates profile exists.

- **Dependencies**
  - External: `containerd/pkg/oci`, `logrus`.
  - Standard: process execution and syscall attrs.

- **Integration role**
  - Glue layer connecting OCI annotation-driven test config to concrete failpoint behavior in other files.
  - Keeps command-line compatibility with runc while injecting deterministic failure/race behavior.

- **Risks / edge cases**
  - Panics/fatals on missing required CLI options or profile annotation (intentional for test tooling, but hard-fail behavior).
  - Assumes runc binary is resolvable as `"runc"` in PATH.
  - Argument parsing is positional/manual and fragile if calling conventions change.

- **Study notes**
  - This binary is test infrastructure, not general runtime code; strict failure behavior is likely deliberate.
  - Central extension point is `failpointProfiles`; adding new scenarios is straightforward via new interceptor + map entry.

