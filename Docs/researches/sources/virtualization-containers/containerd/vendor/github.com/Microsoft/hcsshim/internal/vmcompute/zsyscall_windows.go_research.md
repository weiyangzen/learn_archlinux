# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/vmcompute/zsyscall_windows.go

Source group: `group-028680-78f97f727447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/vmcompute/doc.go`

### Purpose
Minimal package declaration file for `vmcompute`; effectively a placeholder with no package docs yet.

### Important symbols/configuration
- Only `package vmcompute`.
- No build tags, types, or comments.

### Dependencies
- None directly.

### Integration role
- Keeps package structure consistent; may exist to host docs in other revisions.

### Risks
- No embedded documentation means discoverability is low for this package’s contract and Windows/HCS assumptions.

### Study notes
- Treat as non-functional; all behavior is in sibling files.

---

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/vmcompute/vmcompute.go`

### Purpose
High-level Windows-only Go wrappers around `vmcompute.dll` (Host Compute Service APIs), adding:
- Context/deadline enforcement (`execute`)
- Operation-specific timeout selection
- OpenCensus tracing/span status
- String marshalling cleanup from COM task memory

### Important symbols/configuration
- Build gate: `//go:build windows`.
- `//go:generate ... mkwinsyscall` drives generation of low-level syscall bindings.
- Core handles/types:
  - `HcsSystem`, `HcsProcess`, `HcsCallback` (`syscall.Handle` aliases)
  - `HcsProcessInformation` (PID + stdio handles)
- Async HRESULT sentinel:
  - `errVmcomputeOperationPending = 0xC0370103`
  - Some methods intentionally do not mark this as span error.
- `execute(ctx, timeout, f)`:
  - Applies timeout with `context.WithTimeout`.
  - Runs syscall wrapper in goroutine, races against `ctx.Done()`.
  - Logs warning on deadline exceeded via `log.G(ctx)` + `logfields.Timeout`.
- Timeout policy comes from `internal/timeout`:
  - e.g. `SystemCreate`, `SystemStart`, `SystemPause`, `SystemResume`, otherwise `SyscallWatcher`.
- All public `Hcs*` methods wrap corresponding `hcs*` generated call and convert returned UTF-16 result buffers with `interop.ConvertAndFreeCoTaskMemString`.

### Dependencies
- Internal: `interop`, `log`, `logfields`, `oc`, `timeout`.
- External: `logrus`, OpenCensus `trace`.
- Low-level bindings provided by generated `zsyscall_windows.go`.

### Integration role
- This is the safety/observability boundary between higher-level hcsshim/containerd logic and raw HCS DLL calls.
- Normalizes HCS invocation shape: trace span start/end, args tagging, timeout behavior, memory cleanup, and returned diagnostic JSON/result strings.

### Risks
- `execute` does not cancel/abort the underlying syscall; on timeout it returns while goroutine may remain blocked until syscall returns (potential goroutine accumulation under persistent hangs).
- Several spans record full `configuration/options/settings/propertyQuery`; may include sensitive/runtime-specific JSON payloads (partially mitigated only for process parameters via scrubber).
- Timeout mismatches can cause false timeout signals if outer context deadline is shorter than desired operation timeout.
- HRESULT handling depends on special-case pending semantics; callers must correctly handle pending operations.

### Study notes
- Follow call pattern: public `HcsX` -> `execute` -> generated `hcsX` -> `vmcompute.dll`.
- For troubleshooting, inspect `result` strings first; they often carry structured HCS failure detail.
- Compare timeout choice per API; lifecycle operations have custom timeout constants while many others share watchdog timeout.

---

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/vmcompute/zsyscall_windows.go`

### Purpose
Auto-generated syscall bridge to `vmcompute.dll` exports (`Hcs*`), handling UTF-16 conversion and raw `SyscallN` invocation.

### Important symbols/configuration
- Build gate: `//go:build windows`.
- Generated notice: do not edit manually.
- DLL/proc resolution:
  - `modvmcompute = windows.NewLazySystemDLL("vmcompute.dll")`
  - `procHcs... = modvmcompute.NewProc(...)` for each API.
- Per-function pattern:
  - Optional Go string -> UTF-16 ptr conversion wrapper.
  - Internal `_hcs...` performs `proc.Find()` then `syscall.SyscallN`.
  - Negative HRESULT normalization; facility mapping (`0x00070000` path) truncates to Win32 code when needed.
- `errnoErr` helper exists for common boxed errnos; mostly standard generator boilerplate.

### Dependencies
- `syscall`, `unsafe`, `golang.org/x/sys/windows`.
- Consumed by `vmcompute.go` higher-level wrappers.

### Integration role
- Mechanical ABI layer only; no tracing/timeouts/logging.
- Decouples handwritten wrapper logic from Windows calling convention details.

### Risks
- Regeneration drift risk: handwritten signatures in `vmcompute.go` `//sys` directives must match DLL exports and struct layouts.
- `proc.Find()` checked on every call; functional but can add overhead vs eager resolution.
- Raw handle/pointer calls are unsafe by nature; correctness depends on exact struct packing and argument order.

### Study notes
- Never patch this file directly; edit `vmcompute.go` `//sys` declarations and rerun `go generate`.
- When debugging call failures, inspect both generated wrapper conversion and HRESULT mapping behavior before blaming higher-level logic.

