# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/tracefs/probetype_string.go

Source group: `group-033066-8581310766ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/tracefs/kprobe.go`

**Purpose**
- Core tracefs probe lifecycle for cilium/ebpf internals: validates identifiers, discovers tracefs mount, creates kprobe/uprobe events, resolves event IDs, and removes events.

**Important symbols / configuration**
- `ProbeType` (`Kprobe`, `Uprobe`) with `eventsFile()` routing to `<type>_events`.
- `ProbeArgs`: shared probe configuration (`Symbol`, `Group`, `Path`, `Offset`, `Ret`, `RetprobeMaxActive`, etc.).
- Validation/sanitization:
  - `validIdentifier()` enforces `^[A-Za-z_][A-Za-z0-9_]*$`.
  - `sanitizeIdentifier()` normalizes unsafe chars to `_` (collapsing runs).
  - `sanitizeTracefsPath()` guards path escape from tracefs base.
- Tracefs discovery:
  - `getTracefsPath` (memoized with `sync.OnceValues`) checks `/sys/kernel/tracing` then debugfs fallback with fs type checks.
- Event operations:
  - `EventID(group,name)` reads `events/<group>/<name>/id`.
  - `NewEvent(args)` writes probe spec into `kprobe_events`/`uprobe_events`, maps kernel errors, then fetches ID.
  - `Event.Close()` and `removeEvent()` remove via `-:<group>/<event>`.
- Error contracts:
  - `ErrInvalidInput`, `ErrInvalidMaxActive`, wrapped `os.ErrExist`, `os.ErrNotExist`, `internal.ErrNotSupported`.

**Dependencies**
- Stdlib: `os`, `filepath`, `runtime`, `sync`, `syscall`, etc.
- Internal packages:
  - `internal` (`OnLinux`, `ErrNotSupportedOnOS`, file uint parsing).
  - `internal/linux` (`FSType`).
  - `internal/unix` (fs magic constants).
- Kernel tracefs/debugfs behavior and version-specific errno semantics.

**Integration role**
- Acts as the low-level bridge from eBPF library logic to kernel trace event plumbing.
- Produces stable event metadata (`Event.ID`, `Event.Group`) for higher-level attach/link flows.
- Supports both kprobe and uprobe through shared API and type-specific token builders.

**Risks**
- `sanitizeIdentifier(Symbol)` can cause name collisions across different symbols that normalize to same string.
- `runtime.SetFinalizer` cleanup is best-effort; relying on GC timing can leak events until collection.
- Tracefs path prefix check uses string prefix semantics; generally safe with `filepath.Join(base, rel)` but worth scrutinizing for edge path canonicalization assumptions.
- Kernel-version-dependent errno handling may miss uncommon arch/kernel variants.
- `RetprobeMaxActive` fallback cleanup path is specific to older-kernel naming behavior.

**Study notes**
- Tracefs event syntax (`p`, `r`, `r<maxactive>`, `-:`) is encoded directly in `NewEvent`.
- Error translation around `EILSEQ`, `ERANGE`, `ENOENT` documents historical kernel behavior changes; good anchor for compatibility debugging.
- `RandomGroup()` is constrained by kernel’s 63-char group-name limit.

---

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/tracefs/probetype_string.go`

**Purpose**
- Generated `String()` implementation for `ProbeType`, used to map enum values to tracefs file prefixes (`kprobe`, `uprobe`).

**Important symbols / configuration**
- Generated constants:
  - `_ProbeType_name = "kprobeuprobe"`
  - `_ProbeType_index = {0,6,12}`
- `String()` returns enum text or fallback `ProbeType(<n>)` for out-of-range values.
- Compile-time guard `_ = x[Kprobe-0]`, `_ = x[Uprobe-1]` detects enum drift.

**Dependencies**
- Only `strconv` from stdlib.

**Integration role**
- Critical for `ProbeType.eventsFile()` path construction (`<type>_events`) in `kprobe.go`.
- Keeps string mapping centralized and resilient to unknown enum values.

**Risks**
- If `ProbeType` constants change without regenerating, compile-time guard fails (intentional hard stop).
- Out-of-range values degrade to fallback string, which would likely fail later in file path usage.

**Study notes**
- Regeneration command is documented in source via `go:generate` in `kprobe.go` (`stringer -type=ProbeType -linecomment`).

---

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/tracefs/uprobe.go`

**Purpose**
- Builds uprobe token text for tracefs API in `PATH:OFFSET(REF_CTR_OFFSET)` format.

**Important symbols / configuration**
- `UprobeToken(args ProbeArgs)`:
  - Base: `fmt.Sprintf("%s:%#x", args.Path, args.Offset)`.
  - Optional ref-counter suffix when `RefCtrOffset != 0`: `(%#x)`.

**Dependencies**
- Stdlib `fmt`.
- Consumes `ProbeArgs` declared in `kprobe.go`.

**Integration role**
- Called by `NewEvent` for `ProbeType == Uprobe` to generate probe definition written into `uprobe_events`.

**Risks**
- No local validation of `args.Path` or `args.Offset`; validity/error handling is deferred to kernel response in `NewEvent`.
- Reference counter syntax is noted as undocumented in standard kernel docs, so behavior may vary by kernel vintage.

**Study notes**
- Source comment points to kernel implementation for `RefCtrOffset` behavior, indicating this is intentionally supported beyond official doc coverage.

