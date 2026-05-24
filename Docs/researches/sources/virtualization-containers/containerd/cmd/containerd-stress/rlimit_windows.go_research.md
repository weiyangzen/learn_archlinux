# Research: sources/virtualization-containers/containerd/cmd/containerd-stress/rlimit_windows.go

Source group: `group-028319-63b95b36b676`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/cri_worker.go`
- **Purpose:** CRI-mode worker that repeatedly creates pod sandboxes for stress throughput measurement, plus CRI namespace cleanup helper.
- **Important symbols/config:** `criWorker` (`id`, `count`, `failures`, `runtimeHandler`, `snapshotter`, `commit`), `podNamespaceLabel = "pod.namespace"`, `run()`, `runSandbox()`, `criCleanup()`.
- **Dependencies:** `integration/remote.RuntimeService` (CRI client), `k8s.io/cri-api` runtime types, `internal/cri/util.GenerateID`, global metrics (`ct`, `errCounter`) and `stressNs`.
- **Integration role:** Used by `criTest()` in `main.go`; contributes run counts/failures and labeled latency metrics.
- **Risks/issues:**
  - `runSandbox()` defers `StopPodSandbox`/`RemovePodSandbox` and returns immediately, so sandbox is torn down right away; ticker goroutine may query a deleted sandbox.
  - Ticker stop condition appears inverted/suspicious: `if err != nil && status.GetState() == SANDBOX_READY`.
  - `snapshotter` field is unused in this file.
  - `failures` can be incremented in multiple places for a single operation path.
- **Study notes:** Compare intended lifecycle vs non-CRI `ctrWorker` (which waits for process exit) to validate CRI stress semantics.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/density.go`
- **Purpose:** `density` subcommand that launches many long-lived containers and reports aggregate shim memory (RSS/PSS) + per-container averages.
- **Important symbols/config:** `densityCommand`, `--count`; uses namespace `"density"`; per-container `sleep 120m`; output struct with `PSS/RSS` totals and per-container fields.
- **Dependencies:** containerd client (`Pull`, `NewContainer`, `NewTask`), OCI spec helpers, Linux `/proc` parsing (`/proc/<pid>/stat`, `/proc/<pid>/smaps`), `parseStat()`.
- **Integration role:** Optional CLI mode under same binary; complements throughput stress with memory-density measurement.
- **Risks/issues:**
  - Loop `for i := 0; i < count+1; i++` is off-by-one vs requested `count`; later divides by `count`.
  - `getMaps()` indexes `fields[0]` before `len(fields)` check (panic risk on empty lines).
  - `parseStat()` lacks bounds checks for `parts[22-3]` and `parts[4-3]`; `Sscanf` errors for those fields ignored.
  - Linux `/proc` assumption makes behavior non-portable.
- **Study notes:** Memory accounting is on shim parent PID (`getppid(taskPid)`), not container process itself; verify if that is intended metric target.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/exec_worker.go`
- **Purpose:** Exec-focused worker that keeps one long-lived container and repeatedly runs short `exec` processes (`true`) inside it.
- **Important symbols/config:** `execWorker` embedding `ctrWorker`; `exec()`, `runExec()`; base container process `sleep 30d`.
- **Dependencies:** containerd task/process APIs (`Task.Exec`, `Process.Wait/Start/Delete`), OCI process spec, global metrics (`execTimer`, `errCounter`).
- **Integration role:** Spawned by `test()` when `--exec` is enabled; measures exec-path latency separately from container create/start/delete.
- **Risks/issues:**
  - `runExec()` increments failure metrics on result error and caller may also increment, causing potential double-counting.
  - Shared `spec.Process` pointer is mutated (`Args = []string{"true"}`); fine per-worker but worth noting for reuse assumptions.
- **Study notes:** This path isolates runtime exec overhead from full container lifecycle overhead.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/main.go`
- **Purpose:** CLI entrypoint, config wiring, metric setup/serving, and orchestration for CRI/non-CRI/exec stress runs.
- **Important symbols/config:** `config`, `worker` interface, `run`/`result` structs, global metrics (`ct`, `execTimer`, `errCounter`, `binarySizeGauge`), flags (`--cri`, `--exec`, `--duration`, `--concurrent`, etc.), `serve()`, `test()`, `criTest()`, `cleanup()`.
- **Dependencies:** `urfave/cli`, containerd client, CRI `remote.RuntimeService`, docker `go-metrics`, containerd defaults/plugins/version/namespaces, OS signals.
- **Integration role:** Central coordinator; constructs workers from `worker.go`/`cri_worker.go`/`exec_worker.go`, emits JSON or logs, optionally hosts `/metrics`.
- **Risks/issues:**
  - In `test()`, `exec` result aggregation tracks only the **last** exec worker (`exec` variable overwritten in loop).
  - `run.gather()` computes `SecondsPerContainer` with `r.total`; if zero work, division by zero risk.
  - `cleanup()` ignores task delete errors and has fallback delete behavior that may mask partial cleanup.
- **Study notes:** Metrics mode (`--metrics`) runs HTTP server in goroutine and then executes stress test; stress exits but server lifetime/termination handling is minimal.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/rlimit_freebsd.go`
- **Purpose:** FreeBSD-specific file descriptor limit bump for stress runs.
- **Important symbols/config:** `setRlimit()` sets `RLIMIT_NOFILE` current limit to at least `100000` (`int64`).
- **Dependencies:** `syscall.Getrlimit/Setrlimit`.
- **Integration role:** Called from `init()` in `main.go` before CLI runs.
- **Risks/issues:** Does not adjust `Max`; may fail if requested `Cur` exceeds allowed max.
- **Study notes:** Behavior intentionally differs from generic Unix implementation.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/rlimit_unix.go`
- **Purpose:** Non-Windows, non-FreeBSD file descriptor limit setup.
- **Important symbols/config:** build tag `!windows && !freebsd`; `setRlimit()` raises `Cur` to `100000` and raises `Max` when needed.
- **Dependencies:** `syscall` rlimit APIs.
- **Integration role:** Default Unix rlimit path used by `main.init()`.
- **Risks/issues:** Requires privileges/capabilities depending on host limits.
- **Study notes:** More robust than FreeBSD variant due to explicit `Max` adjustment.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/rlimit_windows.go`
- **Purpose:** Windows no-op stub for rlimit API parity.
- **Important symbols/config:** `setRlimit()` returns `nil`.
- **Dependencies:** none.
- **Integration role:** Satisfies cross-platform build; lets `main.init()` call uniformly.
- **Risks/issues:** No descriptor tuning on Windows.
- **Study notes:** Platform abstraction kept minimal.

### `sources/virtualization-containers/containerd/cmd/containerd-stress/size.go`
- **Purpose:** Collects binary sizes and exports them as Prometheus gauges.
- **Important symbols/config:** `defaultPath = "/usr/local/bin/"`, `binaries` list (`ctr`, `containerd`, shim binaries), `checkBinarySizes()`.
- **Dependencies:** `os.Stat`, global `binarySizeGauge`, logging.
- **Integration role:** Invoked by `serve()` before running stress test.
- **Risks/issues:** Hardcoded install path can miss distro/custom locations; emits errors rather than discovering alternatives.
- **Study notes:** Metric label value is full path string (`WithValues(name)`).

### `sources/virtualization-containers/containerd/cmd/containerd-stress/worker.go`
- **Purpose:** Non-CRI container lifecycle worker for repeated create/start/wait/delete throughput testing.
- **Important symbols/config:** `ctrWorker`, `run()`, `runContainer()`, ID format `"<worker>-<count>"`; task process args `true`, user `games`.
- **Dependencies:** containerd client/task APIs, OCI spec helpers, global timers/counters.
- **Integration role:** Primary worker type used by `test()` in `main.go`; basis also embedded by `execWorker`.
- **Risks/issues:**
  - `runContainer()` may increment failure metrics on status result error; caller `run()` may also increment on returned error (possible double-counting paths).
  - Uses `context.Background`-derived test context; cancellation behavior depends on upper `tctx` loop exit, not per-call timeout.
- **Study notes:** Lifecycle cleanup is carefully deferred with error-preserving pattern (`if err==nil { err=derr }`).

