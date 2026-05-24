# Research: sources/security/libcap/goapps/captrace/captrace.go

Source group: `group-026762-1fc9df3219a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/libcap/goapps/captrace/captrace.go`

**Purpose**
- CLI tracer that observes kernel `cap_capable` checks via `bpftrace` and logs capability-check attempts plus outcomes.
- Can trace:
  - all processes (`-pid=-1` default),
  - one existing PID (`-pid=<n>`),
  - or a launched child command (`captrace <command ...>`).

**Important symbols / configuration**
- Flags:
  - `-bpftrace` (path/command name for tracer binary, default `bpftrace`)
  - `-debug` (extra parse/drop diagnostics)
  - `-pid` (target PID, `-1` means no PID filter)
- Types/state:
  - `thread{PPID, Datum, Value, Token}` stores begin/end event context.
  - `tids map[int]int`: tracked process/thread IDs to follow.
  - `cache map[int]*thread`: in-flight `cap_capable` entry events keyed by TID.
  - `mu sync.Mutex`: protects both maps and also gates startup sequencing.
- Core functions:
  - `tracer()`: starts `bpftrace` with embedded kprobe/kretprobe program.
  - `tailTrace(...)`: parses tracer output lines (`CB` begin, `CE` end).
  - `event(add, tid, th)`: correlates begin/end, applies PID/thread filtering, formats final log line.

**Dependencies**
- Standard library: process control, parsing, sync, logging, syscall error formatting, timing.
- External: `kernel.org/pub/linux/libs/security/libcap/cap` for `cap.Value` representation.
- Runtime/system: requires working `bpftrace` and kernel support for kprobe/kretprobe on `cap_capable`.

**Integration role**
- Lives as a standalone Go app under libcap `goapps`, complementing capability tooling with observability/debug behavior.
- Bridges kernel probe events to user-readable capability decision logs, useful for diagnosing why processes need specific effective capabilities.

**Risks / caveats**
- Startup synchronization is fragile:
  - `mu.Lock()` in `tracer()` is only unlocked after first parseable output line in `tailTrace`; if no output arrives, main can block at `mu.Lock()`.
- Event correlation keyed only by TID; assumes begin/end pairing order is reliable enough for this probe stream.
- Uses scanner split-by-space and joins tail for `comm`; unusual output formatting could break parsing.
- Child-command mode uses fixed `1s` sleep before killing tracer, explicitly acknowledged as racy; may miss late events or delay unnecessarily.
- Requires elevated privileges/capabilities typically needed for BPF tracing tools.

**Study notes**
- Probe payload mapping:
  - `CB`: `pid tid arg2 arg3 comm` at entry
  - `CE`: `pid tid retval` at return
- Output semantics:
  - `-> 0` indicates allowed capability check.
  - Negative return shown with decoded `syscall.Errno`.
  - `opt=` corresponds to kernel auditing/context argument (`arg3` here).
- Good candidate for improvement: explicit readiness signal/channel instead of mutex-unlock-on-first-event, and cleaner tracer lifecycle shutdown.

---

### FILE: `sources/security/libcap/goapps/captrace/go.mod`

**Purpose**
- Defines module boundaries and versioning for the `captrace` Go app.

**Important symbols / configuration**
- `module captrace`
- `go 1.16`
- Requires `kernel.org/pub/linux/libs/security/libcap/cap v1.2.78`.

**Dependencies**
- Single direct external dependency: libcap Go package for capability value typing/formatting.

**Integration role**
- Pins `captrace` to a specific libcap API version, helping reproducible builds within the broader repository.

**Risks / caveats**
- `go 1.16` baseline is old; modern toolchains may still build it, but ecosystem/tooling expectations may drift.
- Dependency pin may lag security/bugfix updates unless maintained.

**Study notes**
- Minimal module file suggests intentionally small app surface; dependency footprint is narrow and auditable.

