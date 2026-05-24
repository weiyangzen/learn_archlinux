# Research: sources/virtualization-containers/moby/daemon/logger/journald/internal/sdjournal/sdjournal.go

Source group: `group-032616-3d3d0dc23056`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/logger/journald/internal/sdjournal/doc.go`

**Purpose**
- Package-level doc stub: declares `sdjournal` as a Go wrapper over systemd journal read APIs (`libsystemd`).

**Important symbols/configuration**
- Only `package sdjournal` plus package comment.
- No runtime logic; this file establishes intent and scope (read API wrapper).

**Dependencies**
- Conceptual dependency on `libsystemd`/journald, implemented in companion files.

**Integration role**
- Serves as entry-point documentation for the internal journald adapter package used by Moby’s journald logger internals.

**Risks**
- None in code behavior; risk is documentation drift if implementation scope changes.

**Study notes**
- Treat as package contract summary; real behavior is entirely in `sdjournal.go`.

---

## `sources/virtualization-containers/moby/daemon/logger/journald/internal/sdjournal/sdjournal.go`

**Purpose**
- CGO-backed Linux-only binding around `sd-journal` read APIs.
- Provides journal open/close, cursor movement, filtering, waiting, timestamp, and entry field retrieval for Docker/Moby journald integration.

**Important symbols/configuration**
- Build tag: `linux && cgo && !static_build && journald` (hard gates platform/build mode/feature).
- `#cgo pkg-config: libsystemd` and C includes: links to `libsystemd`.
- `type Journal struct { j *C.sd_journal; noCopy noCopy }`: native handle with anti-copy marker.
- `Status` + constants `StatusNOP/APPEND/INVALIDATE`: maps systemd wait/process status.
- `ErrInvalidReadPointer = syscall.EADDRNOTAVAIL`: exported sentinel for invalid pointer state handling.
- Open APIs: `Open`, `OpenDir` + finalizer assignment.
- Traversal APIs: `Next`, `Previous`, `PreviousSkip`, `SeekHead`, `SeekTail`, `SeekRealtime`.
- Event APIs: `Process`, `InitializeInotify`, `Wait`.
- Data APIs: `Realtime`, `Data`, `SetDataThreshold`.
- `Data()` deliberately enumerates all fields once (O(N+M) lookup strategy) instead of repeated `get_data` linear scans.
- `noCopy` lock/unlock stubs support `go vet -copylocks` style detection.

**Dependencies**
- External: `libsystemd` (`sd_journal_*` functions), Linux journald runtime.
- Go stdlib: `runtime` (finalizers), `syscall` (errno wrapping), `time`, `unsafe`, `strings`, `fmt`.
- Uses Go+C string bridge (`C.CString`, custom C helper `add_match`, `C.GoStringN`).

**Integration role**
- Internal foundation for journald log reading in Moby daemon logger path.
- Encapsulates C API error codes into Go `error`s and normalizes status handling for higher-level log tail/follow logic.
- Enables filtering (`AddMatch`) and blocking updates (`Wait`/`Process`) needed for streaming container logs from journald.

**Risks**
- Thread affinity requirement is critical: docs state same OS thread required; misuse without `runtime.LockOSThread` can cause undefined behavior.
- Finalizer-based cleanup is non-deterministic; callers should explicitly `Close()`.
- `SeekHead`/`SeekTail` known upstream behavior bugs are documented and can affect edge traversal correctness.
- `PreviousSkip(0)` ambiguity (upstream behavior) can hide pointer resolution failures.
- `Data()` splits on first `=`; unusual fields without `=` become empty value mapping.
- Build constraints exclude static builds and non-CGO paths; portability limitations by design.
- Potential large memory use if entries have many/large fields, though `SetDataThreshold` mitigates payload size.

**Study notes**
- Understand libsystemd return convention: negative errno-style values converted via `syscall.Errno(-rc)`.
- Review caller patterns to ensure explicit thread locking and close discipline.
- Examine higher-level journald reader code for handling of `StatusINVALIDATE` and pointer-invalid errors.
- If reliability issues appear around seeking, correlate with linked systemd issues in comments before patching wrapper logic.

