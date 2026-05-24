# Research: sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/backend_inotify.go

Source group: `group-035246-362134ea7400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/.gitignore`
- **Purpose**: Excludes local build/test artifacts from the fsnotify repo (`*.test`, built `fsnotify` binaries, test temp executables).
- **Important config**: Patterns for `go test -c`, `go build ./cmd/fsnotify`, and backend test outputs.
- **Dependencies**: Go toolchain output conventions.
- **Integration role**: Hygiene for upstream development; irrelevant at runtime in vendored Podman tree.
- **Risks**: Minimal; if patterns drift from actual output names, contributors may accidentally commit binaries.
- **Study notes**: Confirms `cmd/fsnotify` utility and backend test binaries exist upstream.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/.mailmap`
- **Purpose**: Canonicalizes contributor identities across email aliases.
- **Important symbols/config**: Mappings for Chris Howey and Nathan Youngman addresses.
- **Dependencies**: Git’s `.mailmap` support.
- **Integration role**: Affects git shortlog/blame attribution, not library behavior.
- **Risks**: Low; stale mappings only affect reporting.
- **Study notes**: Indicates long-running maintenance and identity consolidation.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/CHANGELOG.md`
- **Purpose**: Release history and behavior changes across platforms/backends.
- **Important config/symbols**: Recent versions `1.10.1` (2026-05-04), `1.10.0` (Go 1.23 requirement), platform-specific fixes (inotify/kqueue/windows/FEN).
- **Dependencies**: GitHub PR/issue references.
- **Integration role**: Primary source for regression tracking and upgrade impact in vendored consumers like Podman.
- **Risks**: Cross-platform behavioral changes can subtly alter event streams; mixed formatting/chronology in older entries increases audit effort.
- **Study notes**: Key recent fixes target sibling-path prefix handling, fd leaks, race conditions, and recursive rename behavior.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/CONTRIBUTING.md`
- **Purpose**: Contribution and test-authoring workflow for fsnotify.
- **Important symbols/config**: `go test ./...`, `-short`, script-based integration test DSL (`watch`, `unwatch`, `touch`, `mv`, `Output:` blocks, platform selectors like `windows:` / `kqueue:`).
- **Dependencies**: Go test runner; optional `goon`/Vagrant for multi-platform testing.
- **Integration role**: Maintainer guidance; useful when patching vendored copy and upstreaming fixes.
- **Risks**: Cross-platform constraints are strict; changes can pass locally but fail on other OS backends.
- **Study notes**: The script DSL is central for reproducing backend-specific event semantics.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/LICENSE`
- **Purpose**: BSD-3-Clause-style license terms.
- **Important config**: Redistribution conditions and warranty disclaimer; non-endorsement clause referencing Google/contributors.
- **Dependencies**: None.
- **Integration role**: Legal basis for vendoring into Podman.
- **Risks**: Compliance risk if notices are not preserved in redistribution.
- **Study notes**: Dual copyright line (`Go Authors` + `fsnotify Authors`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/README.md`
- **Purpose**: User-facing overview, platform matrix, usage example, FAQs, and OS caveats.
- **Important symbols/config**: Go `1.23+`; `NewWatcher`, `Add`, `Events`/`Errors`; unsupported roadmap items (`fanotify`, `FSEvents`, polling).
- **Dependencies**: Underlying OS notification APIs and `x/sys` capabilities.
- **Integration role**: Canonical runtime behavior guidance for downstream users.
- **Risks**: Semantics differ by backend (e.g., Linux remove/chmod quirks, Windows recursive internal behavior); misuse of single-file watches leads to missed updates.
- **Study notes**: Documents key operational limits (`fs.inotify.*`, kqueue fd pressure) and practical filtering advice.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/backend_fen.go`
- **Purpose**: Solaris/illumos FEN backend implementation (`//go:build solaris`).
- **Important symbols/config**: `fen` struct, `newBackend`, `readEvents`, `handleEvent`, `updateDirectory`, `associateFile`, `dissociateFile`, `dirs` vs `watches` maps, `xSupports`.
- **Dependencies**: `golang.org/x/sys/unix` EventPort APIs, `internal.IgnoringEINTR`, filesystem syscalls.
- **Integration role**: Provides fsnotify backend parity on illumos/Solaris family.
- **Risks**: Complex re-registration/state sync may race with fast delete/rename; symlink/stat edge paths intentionally suppress some errors and can hide timing issues.
- **Study notes**: Explicitly emulates inotify-like remove behavior for `FILE_RENAME_TO`; uses mutex to guard `PathIsWatched` + associate/dissociate correctness.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/backend_inotify.go`
- **Purpose**: Linux backend using inotify (`//go:build linux && !appengine`).
- **Important symbols/config**: `inotify` struct, `watches` maps (`wd↔path`), recursive path handling (test-gated), `register/remove/readEvents/handleEvent/newEvent`, cookie ring (`[10]koekje`) for rename pairing, `IN_*` mask mapping.
- **Dependencies**: `golang.org/x/sys/unix` inotify syscalls, unsafe parsing of raw event buffer, `internal.Debug`.
- **Integration role**: Primary Linux event source for most Podman deployments.
- **Risks**: High event volume can overflow queue (`ErrEventOverflow`); rename correlation is best-effort (bounded cookie cache); concurrent remove/add timing can drop events.
- **Study notes**: Uses `IN_NONBLOCK` + file close to unblock reads; recursive support exists but disabled via global flag except tests.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/backend_kqueue.go`
- **Purpose**: BSD/macOS backend via kqueue.
- **Important symbols/config**: `kqueue` struct, closepipe wake mechanism, `watches` indexes (`wd`, `path`, `byDir`, `seen`, `byUser`), `addWatch/remove/readEvents/dirChange/watchDirectoryFiles`.
- **Dependencies**: `golang.org/x/sys/unix` kqueue/kevent/open, platform-specific `openMode`.
- **Integration role**: Delivers event parity on BSD/macOS by mixing vnode events with directory scans for create detection.
- **Risks**: FD-heavy model (one per file/dir) can hit limits; directory diff logic may miss transient files; symlink and unreadable-entry handling has nuanced branches.
- **Study notes**: Recent `Close()` path explicitly drops all watches to prevent fd leaks in watcher recycling scenarios.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/backend_other.go`
- **Purpose**: Stub backend for unsupported targets / appengine.
- **Important symbols/config**: Build tag excludes known supported OSes; `newBackend` returns unsupported error; no-op methods.
- **Dependencies**: None beyond standard `errors`.
- **Integration role**: Compile-time fallback to keep package buildable where notifications are unavailable.
- **Risks**: Consumer code may compile but receive runtime “not supported” on watcher creation.
- **Study notes**: `xSupports` always false; channels present on struct but backend is never instantiated due to constructor error.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/backend_windows.go`
- **Purpose**: Windows backend using `ReadDirectoryChangesW` + IO completion ports.
- **Important symbols/config**: `readDirChangesW` struct, IO thread (`readEvents`), `watchMap` keyed by volume/index inode identity, `addWatch/remWatch/startRead/deleteWatch`, custom `sysFS*` mask constants, buffer size validation (`>=4096`), default buffered Events channel (`defaultBufferSize = 50`).
- **Dependencies**: `golang.org/x/sys/windows`, overlapped I/O, completion port APIs, unsafe buffer decoding.
- **Integration role**: Enables stable async notifications on Windows and maps raw actions to fsnotify ops.
- **Risks**: Buffer overflow / `ERROR_MORE_DATA` scenarios can lose fidelity; rename handling/state mutation is complex; recursive behavior exists internally but API-gated.
- **Study notes**: Uses dedicated locked OS thread; proactively wakes reader through posted completions for add/remove/close control flow.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/fsnotify.go`
- **Purpose**: Public API surface and cross-platform contract.
- **Important symbols/config**: `Watcher`, `Event`, `Op` bitmask (`Create/Write/Remove/Rename/Chmod` + unportable ops), constructors (`NewWatcher`, `NewBufferedWatcher`), options (`WithBufferSize`, internal `withOps`, `withCreate`), errors (`ErrClosed`, `ErrNonExistentWatch`, `ErrEventOverflow`), debug env `FSNOTIFY_DEBUG`.
- **Dependencies**: Backend interface implementations selected by build tags.
- **Integration role**: Central abstraction consumed by downstream code; normalizes backend-specific events.
- **Risks**: Semantics differ by OS despite common API; recursive support flag is intentionally disabled by default; unportable op support requires backend checks.
- **Study notes**: `withOps` is internal (lowercase), suggesting curated public API despite richer backend capability.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/shared.go`
- **Purpose**: Shared channel/close-state utilities for backends.
- **Important symbols/config**: `shared` struct (`Events`, `Errors`, `done`, mutex), `sendEvent`, `sendError`, `isClosed`, `close`.
- **Dependencies**: `sync`.
- **Integration role**: Avoids duplicated shutdown and send-on-closed-channel logic across backends.
- **Risks**: Correctness depends on all backends honoring `done` checks before sends/closes.
- **Study notes**: `sendEvent` drops zero-op events by design.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/staticcheck.conf`
- **Purpose**: Staticcheck configuration.
- **Important symbols/config**: Enables `all` checks, disables `U1000` (unused code warning).
- **Dependencies**: `staticcheck`.
- **Integration role**: Keeps strict linting while allowing platform/build-tag-specific unused helpers.
- **Risks**: Disabling `U1000` may hide genuinely dead code.
- **Study notes**: Reasonable for multi-backend, build-constrained codebases.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/system_bsd.go`
- **Purpose**: BSD-specific file open flags for kqueue backend.
- **Important symbols/config**: `openMode = O_NONBLOCK | O_RDONLY | O_CLOEXEC`.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Platform-tuned descriptor behavior (nonblocking + close-on-exec).
- **Risks**: Incorrect flags here would affect event delivery or fd inheritance.
- **Study notes**: Build-tagged to FreeBSD/OpenBSD/NetBSD/DragonFly only.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/system_darwin.go`
- **Purpose**: macOS-specific file open flags for kqueue backend.
- **Important symbols/config**: `openMode = O_EVTONLY | O_CLOEXEC`.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Uses Darwin event-only open mode to reduce side effects vs generic read mode.
- **Risks**: Divergence from BSD open semantics is intentional; portability assumptions should not reuse BSD constant blindly.
- **Study notes**: Explicit comment notes `O_EVTONLY` is Darwin-only.

