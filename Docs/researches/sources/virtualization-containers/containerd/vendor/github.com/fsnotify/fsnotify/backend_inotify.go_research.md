# Research: sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/backend_inotify.go

Source group: `group-028857-78e419899cfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/.cirrus.yml`
- **Purpose:** FreeBSD CI task for fsnotify.
- **Important config:** Uses `freebsd-14-2`; installs `go`; runs race-enabled tests as non-root user `cirrus`.
- **Notable env vars:** `FSNOTIFY_BUFFER=4096` and `FSNOTIFY_DEBUG=1` in test runs.
- **Integration role:** Validates FreeBSD/kqueue backend behavior under CI, including debug path.
- **Risks:** Duplicate test invocations may hide intent (looks deliberate but easy to misread as accidental duplication).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/.gitignore`
- **Purpose:** Ignore local build/test artifacts.
- **Important patterns:** `*.test`, `fsnotify` binaries, and temporary kqueue test outputs under `/test`.
- **Integration role:** Keeps vendor tree clean from generated binaries.
- **Risks:** Narrow scope; if new tooling outputs elsewhere, ignore rules may lag.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/.mailmap`
- **Purpose:** Canonicalize contributor identity across emails.
- **Important entries:** Maps alternate emails for core contributors.
- **Integration role:** Affects attribution in `git shortlog`/history analysis.
- **Risks:** Pure metadata; low runtime impact.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/CHANGELOG.md`
- **Purpose:** Full project release and historical change log.
- **Key content:** Backend-specific bugfix history (inotify/kqueue/windows/fen), API additions (`NewBufferedWatcher`, `AddWith`, event helpers).
- **Integration role:** Primary source to understand behavior changes relevant to vendored version.
- **Risks:** Date/version ordering is non-monotonic in places (e.g., `1.9.0` listed before `1.8.0` despite date), so infer chronology carefully.
- **Study note:** Frequent fixes involve races, rename semantics, symlink handling, and queue/overflow behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/CONTRIBUTING.md`
- **Purpose:** Contribution workflow and test authoring guide.
- **Important symbols/config:** Describes script-based integration tests (`testdata` DSL), `go test ./...`, `-short`, and platform selectors (e.g., `windows`, `kqueue`).
- **Integration role:** Explains how cross-platform event expectations are encoded and validated.
- **Risks:** Test DSL has custom semantics; misunderstanding path rewriting/skip conditions can produce fragile tests.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/LICENSE`
- **Purpose:** 3-clause BSD-style license.
- **Important terms:** Allows source/binary redistribution with attribution and non-endorsement clause.
- **Integration role:** Governs legal reuse inside containerd vendor tree.
- **Risks:** Compliance risk only (ensure notices preserved in redistribution).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/README.md`
- **Purpose:** User-facing package overview, support matrix, usage example, FAQ, platform caveats.
- **Important config/docs:** Minimum Go version noted (`1.17+`), unsupported roadmap items (fanotify/FSEvents/polling), Linux sysctl limits, kqueue FD scaling caveat.
- **Integration role:** Operational guidance for consumers integrating watchers.
- **Risks:** Docs can drift from vendored code behavior; validate against actual API in this snapshot when implementing features.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/backend_fen.go`
- **Purpose:** Solaris/illumos FEN backend implementation.
- **Important symbols:** `fen` struct, `newBackend`, `AddWith`, `Remove`, `readEvents`, `handleEvent`, `updateDirectory`, `associateFile`, `WatchList`, `xSupports`.
- **Dependencies:** `golang.org/x/sys/unix` (`EventPort`), shared channel utilities, filesystem/stat APIs.
- **Integration role:** Backend selected by build tag `solaris`; maps FEN events to fsnotify `Event`/`Op`.
- **Risks:** Event re-registration and symlink/stat race windows are explicitly handled but still subtle; unsupported unportable ops are rejected.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/backend_inotify.go`
- **Purpose:** Linux inotify backend implementation.
- **Important symbols:** `inotify` state (`fd`, `watches`, `cookies`), recursive path handling (test-gated), `register`, `remove`, `readEvents`, `handleEvent`, `newEvent`.
- **Dependencies:** `x/sys/unix` inotify syscalls, `unsafe` parsing of raw event buffer, shared send/close coordination.
- **Integration role:** Primary Linux backend; translates kernel masks into fsnotify semantics and manages watch maps.
- **Risks:** Concurrency is complex (watch removal while processing events); cookie LRU is bounded and intentionally lossy for rename correlation; overflow emits `ErrEventOverflow`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/backend_kqueue.go`
- **Purpose:** BSD/macOS/dragonfly backend using `kqueue`.
- **Important symbols:** `kqueue` struct, internal `watches` indexes (`wd`, `path`, `byDir`, `seen`, `byUser`), `newKqueue`, `addWatch`, `dirChange`, `sendCreateIfNew`.
- **Dependencies:** `x/sys/unix` kevent APIs, directory scans (`os.ReadDir`), symlink/path handling.
- **Integration role:** Emulates inotify-like directory create behavior by tracking “seen” entries and auto-watching children.
- **Risks:** Higher FD usage model (per-file descriptors); macOS-specific odd `Ident=0` event handling indicates platform quirks; directory diff logic can be costly on large dirs.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/backend_other.go`
- **Purpose:** Stub backend for unsupported/appengine builds.
- **Important symbols:** `other` type and no-op methods; `newBackend` returns unsupported error.
- **Dependencies:** Minimal (`errors` only).
- **Integration role:** Compile-time fallback via build tags.
- **Risks:** Methods mostly no-op if instantiated, but constructor already fails; consumers must handle backend creation error.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/backend_windows.go`
- **Purpose:** Windows backend using `ReadDirectoryChangesW` + IO completion ports.
- **Important symbols:** `readDirChangesW`, `watchMap`, `inode`, `watch`, `startRead`, `readEvents`, `toWindowsFlags`, `toFSnotifyFlags`.
- **Dependencies:** `golang.org/x/sys/windows`, overlapped I/O, unsafe/reflect buffer decoding.
- **Integration role:** Maps Windows action model into fsnotify ops and manages directory/file watch registration.
- **Risks:** Complex thread-affine I/O loop (`LockOSThread`), rename bookkeeping, and buffer overflow/error paths; minimum `WithBufferSize` enforced (>=4096).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/fsnotify.go`
- **Purpose:** Public API surface and cross-platform abstractions (`Watcher`, `Event`, `Op`, constructors, options).
- **Important symbols/config:** `NewWatcher`, `NewBufferedWatcher`, `Add/AddWith/Remove/Close/WatchList`, `ErrClosed`, `ErrNonExistentWatch`, `ErrEventOverflow`, `FSNOTIFY_DEBUG`, `recursivePath` gate.
- **Dependencies:** Build-tag-selected `newBackend`; per-backend `defaultBufferSize`; shared option plumbing (`withOpts`).
- **Integration role:** Stable interface used by containerd-transitive code; backend differences normalized here.
- **Risks:** Unportable ops are backend-gated; docs mention some option names that are internal in this file snapshot (`withOps`, `withNoFollow`) so verify exported option API elsewhere in package.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/shared.go`
- **Purpose:** Shared close/send coordination used by multiple backends.
- **Important symbols:** `shared.done`, `sendEvent`, `sendError`, `isClosed`, `close`.
- **Dependencies:** `sync.Mutex`, channels.
- **Integration role:** Prevents sends after close and centralizes shutdown signaling.
- **Risks:** Correctness depends on all backends consistently using `shared` helpers; mixed patterns (Windows backend has custom flow) require careful maintenance.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/staticcheck.conf`
- **Purpose:** Staticcheck policy config.
- **Important config:** Enables `all` checks except `U1000` (unused code).
- **Integration role:** Keeps lint strict while allowing intentionally unused functions (often test/build-tag related).
- **Risks:** Disabling `U1000` can hide dead code if not reviewed manually.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/system_bsd.go`
- **Purpose:** BSD-specific open flags constant for kqueue backend.
- **Important symbol:** `openMode = O_NONBLOCK | O_RDONLY | O_CLOEXEC`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Controls file descriptor behavior on BSD family.
- **Risks:** Low; platform-tuned constant.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/system_darwin.go`
- **Purpose:** macOS-specific open flags constant for kqueue backend.
- **Important symbol:** `openMode = O_EVTONLY | O_CLOEXEC`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Uses Darwin event-only open mode to reduce side effects/resource behavior.
- **Risks:** Diverges from BSD mode intentionally; behavior differences should be considered when debugging cross-BSD issues.

