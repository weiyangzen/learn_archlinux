# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/shim/io_unix.go

Source group: `group-028341-2ddebafd5ced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/shim/io_unix.go`

**Purpose**
Implements Unix-side stdio FIFO wiring for `ctr shim exec --attach` workflows: connects local `os.Stdin/Stdout/Stderr` to shim FIFOs and returns a `WaitGroup` for output-drain completion.

**Important symbols/config**
- `//go:build !windows`: Unix-only implementation.
- `bufPool`: `sync.Pool` of 32 KiB buffers used by stdin copy path.
- `prepareStdio(stdin, stdout, stderr string, console bool)`: opens three FIFOs with `fifo.OpenFifo` using `unix.O_*` flags and spawns copy goroutines.
- FIFO perms/flags: mode `0700`, nonblocking open (`O_NONBLOCK`), stdin write-only, stdout/stderr read-only.
- `console` controls stderr handling: when `true`, stderr goroutine is skipped.

**Dependencies**
- External: `github.com/containerd/fifo`, `golang.org/x/sys/unix`.
- Stdlib: `context`, `io`, `os`, `sync`.

**Integration role**
Called by shim `exec` command before RPC `Exec/Start`, so attached sessions can stream process I/O through shim-managed FIFOs.

**Risks / caveats**
- No copy error propagation/logging (`io.Copy*` return values ignored).
- stdin goroutine is not tracked in returned `WaitGroup`; caller only waits for output drains.
- Nonblocking FIFO semantics can be tricky if peer endpoints are late/unavailable.
- If `console=true`, stderr is intentionally not drained here; behavior depends on TTY/consumer side assumptions.

**Study notes**
Focus on why stdout/stderr are waited but stdin is fire-and-forget, and how this matches lifecycle of attached exec sessions.

---

### FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/shim/pprof.go`

**Purpose**
Adds `ctr shim pprof` subcommands to fetch runtime profiling data from `containerd-shim` over its Unix socket HTTP pprof endpoint.

**Important symbols/config**
- `pprofCommand` with subcommands: `block`, `goroutines`, `heap`, `profile`, `threadcreate`, `trace`.
- Per-command flags:
- `debug` (`uint`): profile output format selector.
- `seconds` (`Duration`) for CPU profile/trace collection windows.
- `getPProfClient(cliContext)`: constructs `http.Client` with custom `Transport.Dial` to shim Unix socket.
- Requires `--id`; returns error if missing.

**Dependencies**
- Internal: `cmd/ctr/commands/pprof` helpers, `pkg/namespaces`, `pkg/shim`.
- External: `urfave/cli/v2`.
- Stdlib: `net`, `net/http`, `strings`, `time`, `context`, `errors`.

**Integration role**
Bridges generic ctr pprof request code with shim-specific socket discovery (`shim.SocketAddress`) and namespace scoping.

**Risks / caveats**
- `shim.SocketAddress` error is ignored (`s, _ := ...`), which can hide address-resolution failures until dial time.
- Hard dependency on correct `id`/namespace/address context.
- Uses Unix-socket HTTP transport only; no fallback path here.

**Study notes**
Trace call flow: CLI action -> `pprof.*Profile` helper -> provided `getPProfClient` -> Unix socket dial into shim pprof handler.

---

### FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/shim/shim.go`

**Purpose**
Defines `ctr shim` command surface for direct shim/task interaction: `start`, `delete`, `shutdown`, `state`, `exec`, and pprof integration.

**Important symbols/config**
- Root command flags: `--id`, `--shim-address`.
- Shared FIFO flags: `--stdin`, `--stdout`, `--stderr`, `--tty/-t`.
- `shutdown`/`state` support `--api-version {2,3}` with validation.
- `exec` adds `--attach`, `--env`, `--cwd`, `--spec`; uses `prepareStdio`, sends `ExecProcessRequest`, then `Start`.
- TTY attach path:
- sets current terminal raw mode (`console.Current().SetRaw()`),
- resizes shim PTY via `ResizePtyRequest`,
- waits on output `WaitGroup`.

**Dependencies**
- Runtime APIs: task v3 (`api/runtime/task/v3`) and task v2 compatibility.
- RPC/transport: `ttrpc`, Unix `net.Dial`.
- Shim/socket discovery: `pkg/shim`, `pkg/namespaces`.
- OCI/protobuf packing: `specs-go`, `typeurl`, `pkg/protobuf/types`.
- CLI/logging/console: `urfave/cli/v2`, `containerd/log`, `containerd/console`.

**Integration role**
Acts as low-level operator/debug interface bypassing higher-level ctr container commands, directly invoking shim task RPCs and socket resolution logic.

**Risks / caveats**
- `getTTRPCClient` has explicit TODO noting connection leak (client lifecycle/close not handled).
- Socket probing order and mixed formats (`unix://` trim, abstract `"\x00"+path`) can complicate troubleshooting.
- In `exec`, flags `--env` and `--cwd` are declared but not applied directly in this code path; behavior depends on provided spec payload.
- Several RPCs use `context.Background()` without timeout/cancellation controls.

**Study notes**
Key area is compatibility and discovery logic in `getTTRPCClient`: explicit socket override, new shim socket address, and legacy fallback path.

