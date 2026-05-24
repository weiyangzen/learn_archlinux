# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/tracefs/probetype_string.go

Source group: `group-037086-a3f4b2c860e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `kprobe.go`
- **Purpose:** Core tracefs probe/event lifecycle for cilium/ebpf internals: validates identifiers, locates tracefs mount, creates kprobe/uprobe trace events, resolves event IDs, and removes events.
- **Important symbols/configuration:**
  - `ProbeType` (`Kprobe`, `Uprobe`) with `eventsFile()` selecting `<type>_events`.
  - Errors: `ErrInvalidInput`, `ErrInvalidMaxActive`.
  - `ProbeArgs`: carries probe type, symbol/path, offsets, pid/cookie, return-probe flags, and `RetprobeMaxActive`.
  - `RandomGroup`, `validIdentifier`, `sanitizeIdentifier`: enforce/normalize tracefs naming constraints.
  - `getTracefsPath` (`sync.OnceValues`): probes `/sys/kernel/tracing` and `/sys/kernel/debug/tracing` against `TRACEFS_MAGIC`/`DEBUGFS_MAGIC`.
  - `EventID(group,name)`: reads `events/<group>/<name>/id`.
  - `NewEvent(args)`: duplicate pre-check, syntax emission to tracefs, errno normalization, maxactive compatibility handling, finalizer registration.
  - `Event.Close`, `removeEvent`, `Event.ID`, `Event.Group`.
  - `KprobeToken(args)`: emits `SYM[+offs]`.
- **Dependencies:**
  - Stdlib: `os`, `filepath`, `strings`, `runtime`, `syscall`, `sync`, `crypto/rand`.
  - Internal packages: `internal` (OS support checks, file parse helpers, not-supported errors), `internal/linux` (filesystem type detection), `internal/unix` (fs magic constants / errno types).
- **Integration role:** This is the main internal adapter between eBPF probe setup logic and kernel tracefs text protocol (`kprobe_events` / `uprobe_events`), with compatibility logic for older kernels and cleanup behavior.
- **Risks/edge cases:**
  - `sanitizeTracefsPath` uses `HasPrefix` on joined paths; correctness depends on trusted `getTracefsPath` and expected path shapes.
  - `Event` is mutable and not synchronized; `Close()`/`ID()` concurrent access could race in caller misuse.
  - Runtime finalizer is best-effort; relying on GC for cleanup may delay or skip event removal under process lifetime constraints.
  - Kernel-version-specific errno behavior is normalized but still architecture/version dependent (e.g., `EILSEQ`, `ERANGE`, old maxactive behavior).
  - Duplicate detection depends on `EventID` read-before-write for old kernels; TOCTOU remains possible under concurrent creators.
- **Study notes:**
  - Read alongside kernel docs for `[k,u]probe_events` syntax and compatibility comments referenced in code.
  - Focus on why `RetprobeMaxActive` is constrained and how fallback cleanup handles old kernels.
  - Understand naming pipeline: `Symbol` -> `sanitizeIdentifier` for event name, but raw symbol/path used in probe tokens.

### `probetype_string.go`
- **Purpose:** Generated `String()` mapping for `ProbeType` enum values.
- **Important symbols/configuration:**
  - `_ProbeType_name = "kprobeuprobe"` and `_ProbeType_index` table.
  - Compile-time guard function validates enum ordinal stability.
  - `String()` returns friendly names or fallback `ProbeType(<n>)`.
- **Dependencies:** `strconv` only.
- **Integration role:** Enables `ProbeType.eventsFile()` in `kprobe.go` to derive filenames (`kprobe_events`, `uprobe_events`) via `pt.String()`.
- **Risks/edge cases:**
  - If enum constants change without regenerating, compile-time guard fails (intended).
  - Unknown enum values degrade to numeric string; callers must still validate semantic support.
- **Study notes:** Regeneration command is embedded in `kprobe.go` (`stringer -type=ProbeType -linecomment`), so enum/string drift is controlled via codegen workflow.

### `uprobe.go`
- **Purpose:** Builds tracefs uprobe token string in `PATH:OFFSET(REF_CTR_OFFSET)` form.
- **Important symbols/configuration:**
  - `UprobeToken(args ProbeArgs)` formats `args.Path` + hex `args.Offset`.
  - Optional `args.RefCtrOffset` appended as `(<hex>)` when non-zero.
- **Dependencies:** `fmt`.
- **Integration role:** Called by `NewEvent` (in `kprobe.go`) when `ProbeType == Uprobe` to emit tracefs command payload.
- **Risks/edge cases:**
  - No local validation of `Path`/offset semantics; kernel write path is authoritative for errors.
  - `RefCtrOffset` support is noted as under-documented; behavior may vary by kernel version.
- **Study notes:** Pair with `NewEvent` error handling to see how malformed/unsupported tokens surface back to callers.

