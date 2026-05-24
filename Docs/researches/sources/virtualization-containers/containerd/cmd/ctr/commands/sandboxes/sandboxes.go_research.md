# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/sandboxes/sandboxes.go

Source group: `group-028340-8f2b06f5a858`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/sandboxes/sandboxes.go`

### Purpose
Defines the `ctr sandboxes` CLI command group for containerd, including lifecycle and inspection operations for sandbox-capable runtimes:
- `run` (create + start)
- `list`
- `remove`
- `info`

It is a user-facing command adapter over containerd sandbox APIs.

### Important Symbols / Configuration
- `Command`: top-level CLI command (`sandboxes`, aliases: `sandbox`, `sb`, `s`).
- `runCommand`:
  - Args: `<pod-config.json> <sandbox-id>`
  - Flag: `--runtime` (default `defaults.DefaultRuntime`)
  - Reads OCI spec JSON, unmarshals into `oci.Spec`, calls `client.NewSandbox(...)`, then `sandbox.Start(ctx)`.
- `listCommand`:
  - Flag: `--filters` (`StringSlice`)
  - Calls `client.SandboxStore().List(ctx, filters...)`
  - Prints table: `ID`, `CREATED`, `RUNTIME`.
- `removeCommand`:
  - Args: one or more IDs
  - Flag: `--force/-f` (ignore stop errors)
  - For each sandbox: `LoadSandbox` → `Stop` → `Shutdown`; logs failures and continues per item.
- `infoCommand`:
  - Arg: `<sandbox id>`
  - Validates non-empty id; prints `sandbox.Metadata()` as JSON via `commands.PrintAsJSON`.

### Key Dependencies
- `github.com/urfave/cli/v2`: command/flag wiring.
- `github.com/containerd/containerd/v2/client`: sandbox creation/load/store APIs and options (`WithSandboxRuntime`, `WithSandboxSpec`).
- `github.com/containerd/containerd/v2/cmd/ctr/commands`: shared `NewClient`, JSON output helper.
- `github.com/containerd/containerd/v2/pkg/oci`: OCI spec type for sandbox config.
- `github.com/containerd/containerd/v2/defaults`: default runtime value.
- `github.com/containerd/log`: contextual logging.
- `github.com/containerd/errdefs`: standardized invalid-argument error wrapping.

### Integration Role
This file is the CLI integration layer between `ctr` and containerd’s sandbox subsystem. It:
- Parses user input/flags,
- Converts JSON config into OCI spec,
- Invokes sandbox operations on the containerd client,
- Formats output/logging for operators.

It does not implement sandbox internals; it orchestrates API calls and UX behavior.

### Risks / Behavior Notes
- `run` assumes input JSON matches `oci.Spec`; malformed or mismatched config fails early.
- `remove` is best-effort and non-atomic across IDs; failures are logged but command overall returns `nil`.
- `--force` only bypasses `Stop` failure; `Shutdown` failure still blocks deletion of that item.
- `info` load error message omits wrapped underlying error (`fmt.Errorf("failed to load sandbox %s", id)`), reducing diagnosability compared with other paths.
- `list` flush errors are ignored in deferred flush (`_ = writer.Flush()`), though write errors during row output are handled.

### Study Notes
- Compare sandbox lifecycle here (`NewSandbox`/`Start`/`Stop`/`Shutdown`) with container lifecycle commands in `ctr` to understand semantic differences.
- Track how `filters` syntax is defined by containerd store query semantics (not defined in this file).
- Confirm whether `Shutdown` implies metadata deletion vs runtime teardown only in lower-level containerd sandbox implementation.

