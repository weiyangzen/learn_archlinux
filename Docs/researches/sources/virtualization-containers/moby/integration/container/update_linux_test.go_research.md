# Research: sources/virtualization-containers/moby/integration/container/update_linux_test.go

Source group: `group-032712-bad9d90a0391`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/container/stop_linux_test.go`
- **Purpose:** Reproduces/fixes moby issue #45731: `ContainerStop` should keep progressing daemon-side even if client request context is canceled mid-stop.
- **Important symbols/configuration:**  
  `TestStopContainerWithTimeoutCancel`, `stopTimeout=3`, `logsContains(...)`, `cerrdefs.IsCanceled`, `poll.WaitOn`, `container.IsStopped`.
- **Dependencies:** Docker API client (`ContainerStop`, `ContainerInspect`, `ContainerLogs`), `stdcopy.StdCopy` for demuxing log stream, integration helper `container.Run`.
- **Integration role:** Validates stop lifecycle semantics across API cancellation boundaries and signal/timeout behavior in daemon stop path.
- **Risks:** Timing-sensitive assertions (`5s` cancel wait, extra `+3s` stop buffer) can still be flaky on slow CI; log polling assumes TERM trap output appears reliably.
- **Study notes:** Cross-check with daemon stop implementation comments/linked lines to understand why cancel returns early to client but stop continues in background.

### `sources/virtualization-containers/moby/integration/container/stop_test.go`
- **Purpose:** Covers generic container stop behavior: restart-policy interactions, timeout semantics, and raw HTTP `/containers/{id}/stop` API contract.
- **Important symbols/configuration:**  
  `TestStopContainerWithRestartPolicyAlways`, `TestStopContainerWithTimeout`, `TestContainerAPIPostContainerStop`, `StopContainerWindowsPollTimeout=75s`, timeout matrix (`0`, `2`, `20`, `-1`), expected exit codes (`137` or graceful `42`).
- **Dependencies:** `containertypes.RestartPolicyAlways`, API client stop/inspect calls, low-level `request.Post`, `common.ErrorResponse`.
- **Integration role:** Guards user-facing behavior at both SDK and HTTP API layers, including status codes (`204`, `304`, `404`) and error payload text.
- **Risks:** Platform conditionals and commented-out `t.Parallel()` indicate historical flakiness; exit-code expectations differ by OS/runtime behavior.
- **Study notes:** The `-1` timeout behavior is a key compatibility guarantee (unlimited wait); track any future API changes that reinterpret negative values.

### `sources/virtualization-containers/moby/integration/container/update_linux_test.go`
- **Purpose:** Verifies runtime mutability of Linux resource controls (`memory`, `swap`, `cpu quota`, `pids`) and cgroup v1/v2 mapping.
- **Important symbols/configuration:**  
  `TestUpdateMemory`, `TestUpdateCPUQuota`, `TestUpdatePidsLimit`; cgroup file probes (`memory.max`, `memory.swap.max`, `cpu.max`, `pids.max`); old API client `WithAPIVersion("1.24")`; PIDs unset cases (`0`, `-1`, `-2`).
- **Dependencies:** Daemon capability flags (`MemoryLimit`, `SwapLimit`, `PidsLimit`, `CgroupDriver`, `CgroupVersion`), `container.Exec` for in-container cgroup file reads.
- **Integration role:** Ensures `ContainerUpdate` writes consistent daemon state (`inspect`) and effective kernel/cgroup state; validates backward-compat behavior for older API versions.
- **Risks:** Strong coupling to kernel cgroup file layout and runtime behavior; cgroup v2 CPU quota workaround references known runc issue; host performance affects timing.
- **Study notes:** This file is the most direct evidence of daemon→OCI/runtime→kernel propagation correctness for update APIs.

### `sources/virtualization-containers/moby/integration/container/update_test.go`
- **Purpose:** Tests restart-policy updates and forbidden update when `AutoRemove` is enabled.
- **Important symbols/configuration:**  
  `TestUpdateRestartPolicy`, `TestUpdateRestartWithAutoRemove`; update retry count from `3` to `5`; conflict expectation with `cerrdefs.IsConflict`.
- **Dependencies:** `ContainerUpdate`, `ContainerInspect`, polling for `StateExited`.
- **Integration role:** Enforces policy-layer invariants: mutable restart config in normal case, explicit rejection for incompatible container mode.
- **Risks:** Time-based restart-count assertion may be sensitive on slower environments (longer Windows timeout path).
- **Study notes:** Good companion to stop/restart tests; together they define lifecycle-policy consistency boundaries.

### `sources/virtualization-containers/moby/integration/container/wait_test.go`
- **Purpose:** Exhaustively validates `ContainerWait` semantics for exited containers, blocking waits, wait conditions, and restart-induced exits.
- **Important symbols/configuration:**  
  `TestWaitNonBlocked`, `TestWaitBlocked`, `TestWaitConditions`, `TestWaitRestartedContainer`; wait channels (`wait.Error`, `wait.Result`); conditions (`default`, `not-running`, `next-exit`, `removed`).
- **Dependencies:** attach/start/wait/stop/restart APIs, stdin-driven exit flow (`read -r; exit 99`), OS skips for signal/trap differences.
- **Integration role:** Protects contract that wait must resolve with correct status and condition semantics across normal stop and restart transitions.
- **Risks:** Multiple TODOs about flakiness and disabled parallelism; short fixed timeouts (`2s`, `3s`) can fail under load; Windows signal behavior differs materially.
- **Study notes:** Focus on channel race handling patterns here; tests intentionally assert no premature wait result immediately after start/wait setup.

