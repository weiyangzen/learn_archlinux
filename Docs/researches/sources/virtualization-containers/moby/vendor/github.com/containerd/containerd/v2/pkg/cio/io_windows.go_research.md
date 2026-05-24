# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/cio/io_windows.go

Source group: `group-033181-2c2b575865c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/cio/io.go`

**Purpose**
- Defines the core `cio` abstraction for container/task stdio wiring: configuration (`Config`), lifecycle contract (`IO`), factory types (`Creator`, `Attach`), stream options (`Streams`, `Opt`), and logging-URI based pseudo-IO (`logURI`).
- Provides platform-agnostic logic for option handling and URI generation; platform-specific FIFO/pipe I/O is delegated to `copyIO` and `NewFIFOSetInDir` in OS files.

**Important symbols / configuration**
- `Config`: `Terminal`, `Stdin`, `Stdout`, `Stderr` path/URI fields.
- `IO` interface: `Config()`, `Cancel()`, `Wait()`, `Close()`.
- `NewCreator(opts...)`: builds new FIFO set per task id; defaults `FIFODir` to `defaults.DefaultFIFODir`.
- `NewAttach(opts...)`: binds stream readers/writers to existing FIFO set.
- `NullIO`: no-op IO sink (`&cio{}`).
- `LogURI`, `BinaryIO`, `LogFile`, `LogURIGenerator`: construct URI-backed stdout/stderr config without copy loops.
- `LogURIGenerator`: enforces absolute path, normalizes slashes, adds Windows `file:///`-style leading slash handling.
- `Load(set)`: loads IO metadata/closer for cleanup without starting copy goroutines.
- `bufPool`: shared 32 KiB buffers for copy routines (used by OS-specific code).

**Dependencies**
- Standard libs: `context`, `io`, `net/url`, `os`, `path/filepath`, `strings`, `sync`, `errors`, `fmt`.
- External: `github.com/containerd/containerd/v2/defaults` (default FIFO directory).

**Integration role**
- Serves as the API and lifecycle center for higher layers creating/attaching process IO.
- Expects OS-specific implementations of FIFO opening/copying while keeping calling pattern stable across Unix/Windows.
- URI-based creators integrate with logging drivers without direct stream copying.

**Risks / edge cases**
- `NewAttach` mutates provided `FIFOSet` fields (blanking streams when caller omits writers/readers); reuse of same `FIFOSet` across attach attempts could be surprising.
- `logURI` is intentionally no-op for `Cancel/Wait/Close`; callers expecting active stream resources may mis-assume behavior.
- Absolute-path enforcement in `LogURIGenerator` can fail for relative paths; expected but operationally strict.

**Study notes**
- `DirectIO` embeds both raw `pipes` and `cio`, enabling external stream handling with `IO` lifecycle methods.
- `IO.Wait()` semantics depend on whether copy goroutines are created (platform and stream presence).

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/cio/io_unix.go`

**Purpose**
- Unix (`//go:build !windows`) implementation of FIFO-backed stdio creation, opening, copy loops, and direct IO exposure.

**Important symbols / configuration**
- `NewFIFOSetInDir(root, id, terminal)`: creates temp dir under `root`, builds `id-stdin/stdout/stderr` paths, returns cleanup closer (`RemoveAll`).
- `copyIO(fifos, ioset)`: opens FIFOs, spawns goroutines:
  - stdin: `ioset.Stdin -> pipe stdin`
  - stdout/stderr: `pipe -> ioset.Stdout/Stderr`
  - stderr skipped when `Terminal=true`.
- `openFifos(ctx, fifos)`: uses `fifo.OpenFifo` with `O_CREAT|O_NONBLOCK` and proper read/write flags.
- `NewDirectIO(ctx, fifos)`: returns `DirectIO` with opened FIFO handles; no copy loops.
- `TerminalLogURI` / `TerminalBinaryIO`: logging URI creators that set `Terminal=true`.

**Dependencies**
- External: `github.com/containerd/fifo` for FIFO open semantics.
- Standard libs: `context`, `os`, `syscall`, `sync`, `io`, `path/filepath`, `net/url`, `fmt`.

**Integration role**
- Executes actual stream transport for non-Windows runtimes.
- Couples with core `io.go` factories (`NewCreator`, `NewAttach`) via shared function names/signatures.
- Ensures FIFO lifecycle cleanup on setup failures and on `cio.Cancel()`/`Close()`.

**Risks / edge cases**
- Copy goroutines ignore `io.CopyBuffer` errors; failures become silent aside from truncated streams.
- `Wait()` tracks stdout/stderr only (stdin copy not in waitgroup), so wait completion does not imply stdin goroutine ended.
- `cancel` closes pipes aggressively; concurrent closes are tolerated but may surface close errors on shutdown paths.
- Temporary FIFO directory permissions are `0700`; any unexpected permission model differences can block cross-user interaction.

**Study notes**
- Defer cleanup patterns in `openFifos` are careful: partial-open failures close opened ends and remove FIFO set directory.
- Terminal mode unifies output stream behavior by suppressing separate stderr FIFO handling.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/cio/io_windows.go`

**Purpose**
- Windows implementation of named-pipe based stdio instead of Unix FIFOs, including terminal-specific stderr behavior required by HCSShim.

**Important symbols / configuration**
- `pipeRoot = \\.\pipe`.
- `NewFIFOSetInDir(_, id, terminal)`: maps stdio to `\\.\pipe\ctr-<id>-{stdin|stdout|stderr}`; omits stderr pipe when terminal.
- `copyIO`: for each configured stream, `winio.ListenPipe` + goroutine `Accept()` one connection then copy and close.
- `NewDirectIO(stdin, stdout, stderr, terminal)`: direct wrapper around externally managed handles.
- `NewDirectIOFromFIFOSet(ctx, ..., fifos)`: direct wrapper with `fifos.Config`, closers, and cancel function.
- `TerminalLogURI` / `TerminalBinaryIO`: set `Terminal=true`, `Stdout=uri`, and enforce `Stderr=""` for HCSShim compatibility.

**Dependencies**
- External:
  - `github.com/Microsoft/go-winio` for named pipe listeners.
  - `github.com/containerd/log` for accept failure logging.
- Standard libs: `context`, `io`, `net/url`, `fmt`.

**Integration role**
- Mirrors Unix API shape so higher-level containerd/moby code uses same `cio` abstractions cross-platform.
- Encodes Windows runtime constraints (single terminal stream semantics, HCSShim stderr requirement).

**Risks / edge cases**
- `Accept()` errors are logged but not propagated to caller after `copyIO` returns; runtime connection failures can be easy to miss.
- One-accept-per-stream behavior assumes expected single endpoint connection pattern.
- Like Unix path, `io.CopyBuffer` errors are ignored; stream interruption may be silent.
- Terminal mode’s forced empty `Stderr` is mandatory on Windows but diverges from Unix expectations.

**Study notes**
- Unlike Unix, no waitgroup is used in `copyIO`; `cio.Wait()` is effectively no-op unless set elsewhere.
- Windows direct constructors separate concerns: one minimal (`NewDirectIO`), one lifecycle-attached to `FIFOSet` (`NewDirectIOFromFIFOSet`).

