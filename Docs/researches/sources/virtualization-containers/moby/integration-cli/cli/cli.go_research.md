# Research: sources/virtualization-containers/moby/integration-cli/cli/cli.go

Source group: `group-032698-13cf59b8ed59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration-cli/cli/cli.go`

### Purpose
Utility layer for integration tests to run `docker` CLI commands through `gotest.tools/icmd`, with consistent helpers for common operations (`build`, `inspect`, wait-for-state) and composable command modifiers.

### Important symbols and configuration
- `var testEnv *environment.Execution`  
  Global test execution context; set once via `SetTestEnvironment`.
- `type CmdOperator func(*icmd.Cmd) func()`  
  Command mutation hook with optional deferred cleanup.
- Core execution:
  - `Docker(cmd, cmdOperators...)` prepends `testEnv.DockerBinary()`, validates args, runs command.
  - `DockerCmd`, `BuildCmd`, `InspectCmd` are success-asserting wrappers.
- Wait helpers:
  - `WaitRun`, `WaitExited` call `waitForInspectResult`.
  - `waitForInspectResult` polls `docker inspect -f ...` until expected value or timeout.
- Platform guard:
  - `validateArgs` blocks `busybox top` on Windows (`DaemonInfo.OSType == "windows"`).
- Operators:
  - `Format`, `Daemon`, `WithTimeout`, `WithEnvironmentVariables`, `WithFlags`, `InDir`, `WithStdout`, `WithStdin`.
  - `Args(...)` constructs `icmd.Cmd`.

### Dependencies
- Internal:
  - `integration-cli/environment` (docker binary path, daemon OS metadata)
  - `integration-cli/daemon` (daemon socket for `--host`)
- External:
  - `gotest.tools/v3/icmd` (command struct/run/assert)
  - `github.com/pkg/errors`
  - stdlib: `testing`, `time`, `os`, `io`, `strings`, `fmt`

### Integration role
Acts as shared test harness glue between test cases and daemon/environment setup. It standardizes command invocation and reduces repetitive test boilerplate while supporting per-call customization via operators.

### Risks / edge cases
- `testEnv` must be set before use; otherwise dereferences in `Docker`/`validateArgs` can panic.
- `waitForInspectResult` treats inspect errors containing `"no such"` as retryable; other transient failures fail fast.
- Polling intervals (`10ms` for missing container, `100ms` otherwise) and fixed timeouts can cause flaky behavior under heavy CI load.
- Operator ordering matters; each operator mutates `icmd.Cmd` in call order.
- `Format` assumes `cmd.Command[0]` exists (safe only if command initialized properly).

### Study notes
- This file uses a functional-options style with deferred cleanup support, but current built-in operators return `nil` cleanup.
- `Format` injects global CLI flag positioning before subcommand, while `WithFlags` appends trailing args; this distinction matters for Docker CLI parsing.
- Windows-specific command validation encodes historical test portability constraints directly in the command layer.

