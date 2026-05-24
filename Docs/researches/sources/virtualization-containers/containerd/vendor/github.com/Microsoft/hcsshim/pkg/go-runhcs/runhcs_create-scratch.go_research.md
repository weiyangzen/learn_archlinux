# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_create-scratch.go

Source group: `group-028690-d6a1fc591d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/LICENSE`
- **Purpose**: Full Apache License 2.0 text governing use/modification/redistribution of this vendored package.
- **Important terms**: Copyright + patent grant, redistribution conditions (`LICENSE` + notices + change marking), patent termination on litigation, warranty/liability disclaimer.
- **Dependencies**: Legal dependency for downstream distribution/compliance.
- **Integration role**: Defines how containerd’s vendored `go-runhcs` code can be shipped and modified.
- **Risks**: Compliance gaps if redistributors omit required notices or fail to preserve attribution.
- **Study notes**: Focus on sections 3 (patent), 4 (redistribution), and NOTICE handling.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/NOTICE`
- **Purpose**: Attribution notice; states `go-runhcs` is forked from `go-runc` and includes runc legal notice text.
- **Important content**: Docker copyright and export-control reminder references.
- **Dependencies**: Complements Apache-2.0 redistribution requirements.
- **Integration role**: Must accompany derivative/binary distributions where required.
- **Risks**: Missing NOTICE propagation can create legal/compliance issues.
- **Study notes**: Track this file in packaging/release pipelines.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/doc.go`
- **Purpose**: Package declaration anchor (`package runhcs`).
- **Important symbols**: None beyond package identity.
- **Dependencies**: None.
- **Integration role**: Minimal doc/package file for Go tooling.
- **Risks**: None functional.
- **Study notes**: No behavioral logic here.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs.go`
- **Purpose**: Core Windows-only client plumbing for invoking `runhcs.exe`.
- **Important symbols/config**: `Format` (`Text`/`JSON`), `Runhcs` global options (`Debug`, `Log`, `LogFormat`, `Owner`, `Root`), `getCommandPath`, `runOrError`, `cmdOutput`, shared `bytes.Buffer` pool.
- **Dependencies**: `github.com/containerd/go-runc` monitor for process lifecycle; `internal/runhcs` for safe pipe prefix constant.
- **Integration role**: Base command construction/execution path used by all operation-specific files.
- **Risks**:  
  - Cached `runhcsPath` may become stale if binary moves after first lookup.  
  - Error formatting is legacy string-wrapping (`nolint:errorlint`), reducing structured error handling.  
  - `cmdOutput` returns pooled buffer bytes; safe here because caller consumes before buffer is reset on function return.
- **Study notes**: Understand fallback command resolution order (`LookPath` -> sibling executable -> bare command) and combined stderr/stdout behavior.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_create-scratch.go`
- **Purpose**: Wraps `runhcs create-scratch` to create ext4-formatted scratch VHDX.
- **Important symbols/config**: `CreateScratchOpts` (`SizeGB`, `CacheFile`, `UseVirtualMemory`) with validation/abs-path normalization.
- **Dependencies**: Base `Runhcs.command` + `runOrError`.
- **Integration role**: Prepares writable layer backing storage for Windows container workflows.
- **Risks**: Caller-supplied `destpath` is not normalized in this layer; option typo in comment (`vhx`) suggests doc drift.
- **Study notes**: Option args are appended only when non-default; negative size rejected early.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_create.go`
- **Purpose**: Implements container `create` command wrapper.
- **Important symbols/config**: `CreateOpts` embeds `runc.IO`; optional `PidFile`, `ShimLog`, `VMLog`, `VMConsole`; safe pipe handling for logs.
- **Dependencies**: `go-runc` monitor + optional `StartCloser`; `internal/runhcs.SafePipePrefix`.
- **Integration role**: Entry point for container instantiation, including I/O wiring and shim/VM logging setup.
- **Risks**:  
  - `bundle` path is passed as provided (no abs normalization here).  
  - IO lifecycle depends on caller providing proper `runc.IO` implementation.
- **Study notes**: Behavior branches on whether stdout/stderr are set; no-output path captures combined output for richer errors.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_delete.go`
- **Purpose**: Wraps `delete` operation.
- **Important symbols/config**: `DeleteOpts.Force` -> `--force`.
- **Dependencies**: Shared execution helper.
- **Integration role**: Container teardown/resource cleanup.
- **Risks**: Force deletion may terminate running workloads abruptly.
- **Study notes**: Thin wrapper; no extra validation beyond flag mapping.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_exec.go`
- **Purpose**: Wraps `exec` for additional process launch inside a container.
- **Important symbols/config**: `ExecOpts` (`Detach`, `PidFile`, `ShimLog`, embedded `runc.IO`).
- **Dependencies**: Same monitor and safe-pipe logic pattern as `create`.
- **Integration role**: Runtime process injection for maintenance/debug/workload commands.
- **Risks**:  
  - `processFile` path forwarded without normalization in this layer.  
  - Detached mode shifts lifecycle responsibility to caller/system.
- **Study notes**: Mirrors `Create` control flow closely; useful for understanding package-wide conventions.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_kill.go`
- **Purpose**: Sends signal to container init process via `kill`.
- **Important symbols/config**: `Kill(ctx, id, signal)`.
- **Dependencies**: Shared execution helper.
- **Integration role**: Process control/termination.
- **Risks**: Signal string is unchecked here; invalid values fail at CLI/runtime.
- **Study notes**: Very thin passthrough.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_list.go`
- **Purpose**: Lists containers in JSON and unmarshals into state objects.
- **Important symbols/config**: `type ContainerState = irunhcs.ContainerState`; `List()` uses `--format=json`.
- **Dependencies**: JSON schema compatibility with `runhcs` output and internal state type.
- **Integration role**: Discovery/inspection API scoped by `Runhcs.Root` namespace.
- **Risks**: Output schema changes in CLI could break unmarshal.
- **Study notes**: Uses non-combined stderr capture (`combined=false`) unlike some other commands.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_pause.go`
- **Purpose**: Pauses all processes in container.
- **Important symbols/config**: `Pause(ctx, id)`.
- **Dependencies**: Shared execution helper.
- **Integration role**: Workload suspension control.
- **Risks**: Operational impact if used unexpectedly (service freeze).
- **Study notes**: No option struct; direct command mapping.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_ps.go`
- **Purpose**: Retrieves process list for a container.
- **Important symbols/config**: `Ps()` expects JSON array of `[]int` PIDs from `ps --format=json`.
- **Dependencies**: JSON output contract of `runhcs`.
- **Integration role**: Runtime observability/process management.
- **Risks**: Assumes numeric PID-only schema; richer output would require interface changes.
- **Study notes**: Uses combined output and wraps error with output payload for diagnosis.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_resize-tty.go`
- **Purpose**: Resizes TTY for container process.
- **Important symbols/config**: `ResizeTTYOpts.Pid` optional selector; width/height are `uint16`.
- **Dependencies**: Shared command execution.
- **Integration role**: Interactive session support (terminal UX).
- **Risks**: Width/height range capped by `uint16`; caller must ensure meaningful dimensions.
- **Study notes**: PID omitted means init process by default.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_resume.go`
- **Purpose**: Resumes previously paused processes.
- **Important symbols/config**: `Resume(ctx, id)`.
- **Dependencies**: Shared execution helper.
- **Integration role**: Counterpart to pause in lifecycle control.
- **Risks**: Minimal at wrapper layer.
- **Study notes**: Direct passthrough.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_start.go`
- **Purpose**: Starts an already created container.
- **Important symbols/config**: `Start(ctx, id)`.
- **Dependencies**: Shared execution helper.
- **Integration role**: Core lifecycle transition (`created` -> `running`).
- **Risks**: Startup failures surface via CLI error output.
- **Study notes**: No additional flags handled here.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/pkg/go-runhcs/runhcs_state.go`
- **Purpose**: Fetches single-container state and unmarshals JSON.
- **Important symbols/config**: `State(ctx, id) (*ContainerState, error)`.
- **Dependencies**: `ContainerState` alias to `internal/runhcs` type; JSON output compatibility.
- **Integration role**: Detailed lifecycle/status inspection for orchestrator logic.
- **Risks**: Same schema-coupling risk as `List`; string-wrapped errors limit typed handling.
- **Study notes**: Returns pointer to value object; uses combined output for better failure diagnostics.

