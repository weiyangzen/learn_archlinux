# Research: sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/tracefs/probetype_string.go

Source group: `group-028712-a89015ce30e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/tracefs/kprobe.go`

**Purpose**
- Core tracefs probe/event lifecycle layer for eBPF internals: validates inputs, resolves tracefs mount, creates kprobe/uprobe trace events, reads event IDs, and removes events.

**Important symbols / configuration**
- `ProbeType` (`Kprobe`, `Uprobe`) plus `eventsFile()` mapping to `kprobe_events` / `uprobe_events`.
- Errors: `ErrInvalidInput`, `ErrInvalidMaxActive`.
- `ProbeArgs`: shared config for both probe types (`Symbol`, `Group`, `Path`, `Offset`, `Ret`, `RetprobeMaxActive`, etc.).
- `RandomGroup(prefix)` enforces tracefs naming limits and 63-char kernel group max.
- `validIdentifier`, `sanitizeIdentifier`: strict identifier check vs lossy sanitization for event names.
- `sanitizeTracefsPath` + `getTracefsPath` (`sync.OnceValues`) enforce mount-path confinement and one-time mount detection.
- `EventID(group, name)` reads `/events/<group>/<name>/id`.
- `NewEvent(args)` performs duplicate detection, writes probe definition, normalizes kernel errno behaviors, handles old-kernel `maxactive` incompatibility, and installs finalizer.
- `Event.Close()` removes tracefs event and prevents double-close via `id==0`.
- `KprobeToken(args)` builds `SYM[+offs]`.

**Dependencies**
- Stdlib: file/path/error/runtime/finalizer/sync/syscall/rand/string formatting.
- Internal packages: `internal.FSType`, `internal.ReadUint64FromFile`, `internal.ErrNotSupported`, `internal/unix` fs magic constants.
- Kernel tracefs/debugfs behavior and version-specific errno semantics.

**Integration role**
- This is the vendorized low-level bridge between higher eBPF attach logic and Linux tracefs probe APIs. Other layers likely call `NewEvent` and consume `Event.ID()` for perf/event tracing wiring.

**Risks / edge cases**
- `sanitizeTracefsPath` uses `HasPrefix` on joined paths; generally safe with current controlled inputs but path-prefix checks can be brittle if base canonicalization differs.
- Finalizer-based cleanup is best-effort; relying on GC for kernel resource cleanup is nondeterministic.
- Duplicate check is read-before-write; races are still possible under concurrent creators.
- Old-kernel compatibility paths are heuristic and depend on symbol/offset naming assumptions.
- Identifier sanitization can collapse distinct symbols to same event name, increasing collision chance.

**Study notes**
- Compare with upstream cilium/ebpf for kernel-version handling changes.
- Validate where `ProbeArgs.Group` is sourced; this file assumes caller provides valid group/name-safe values.
- Review callers for explicit `Close()` discipline instead of GC finalizer reliance.

---

### `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/tracefs/probetype_string.go`

**Purpose**
- Generated `String()` implementation for `ProbeType` used by `eventsFile()` and formatting paths (`kprobe_events`, `uprobe_events`).

**Important symbols / configuration**
- Generated constants `_ProbeType_name`, `_ProbeType_index`.
- Compile-time guard `_ = x[Kprobe-0]`, `_ = x[Uprobe-1]` to detect enum drift.
- `String()` fallback returns `ProbeType(<n>)` for unknown values.

**Dependencies**
- Only `strconv` from stdlib.

**Integration role**
- Critical for stable mapping from enum values to tracefs file naming; wrong enum ordering would break runtime file targeting.

**Risks / edge cases**
- If `ProbeType` constants change without regenerating, compile guard catches it (good).
- Unknown probe types degrade gracefully to numeric string but would likely fail later when used as filename stem.

**Study notes**
- Regeneration command is declared in `kprobe.go` via `go:generate stringer -linecomment`; line comments define string values.

---

### `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/internal/tracefs/uprobe.go`

**Purpose**
- Builds uprobe token syntax for tracefs event creation: `PATH:OFFSET` plus optional `(REF_CTR_OFFSET)`.

**Important symbols / configuration**
- `UprobeToken(args ProbeArgs) string`.
- Uses hex formatting (`%#x`) for offsets.
- Adds undocumented but kernel-supported reference counter offset when `RefCtrOffset != 0`.

**Dependencies**
- Stdlib `fmt`.
- `ProbeArgs` from same package.

**Integration role**
- Called by `NewEvent` when `ProbeType == Uprobe`; directly influences kernel parser acceptance of uprobe event definitions.

**Risks / edge cases**
- No local validation of `Path` or offset ranges; malformed values fail downstream at tracefs write time.
- Reliance on undocumented syntax for `RefCtrOffset` may vary with kernel versions.

**Study notes**
- If portability issues arise, test kernels with and without `RefCtrOffset` support and gate at higher layers if needed.

