# Research: sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/backend_windows.go

Source group: `group-033313-3dc7b4ce6264`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/.cirrus.yml`
- **Purpose:** FreeBSD CI job for fsnotify race-tested behavior.
- **Key config/symbols:** `freebsd-14-2`, installs `go`, runs `go test -parallel 1 -race ./...`, sets `FSNOTIFY_BUFFER=4096`, tries a debug run with `FSNOTIFY_DEBUG=1`.
- **Dependencies:** Cirrus CI, FreeBSD `pkg`, `sudo`, `pw`.
- **Integration role:** Validates kqueue/FreeBSD backend in vendor snapshot under non-root user.
- **Risks:** Duplicate identical race test line increases CI time; debug env preservation looks inconsistent (`--preserve-env=FSNOTIFY_BUFFER` but not `FSNOTIFY_DEBUG`).
- **Study notes:** CI intent is deterministic race coverage (`-parallel 1`) plus platform-specific smoke.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/.gitignore`
- **Purpose:** Ignore local test/build artifacts.
- **Key config:** Ignores `*.test`, `fsnotify` binaries, and test helper outputs under `/test`.
- **Dependencies:** Go toolchain output patterns.
- **Integration role:** Keeps vendored tree clean when contributors run local tests.
- **Risks:** Minimal; only relevant if local tooling output paths change.
- **Study notes:** Useful hint about included command/test artifacts (`cmd/fsnotify`, kqueue test binaries).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/.mailmap`
- **Purpose:** Normalize contributor identity aliases.
- **Key config:** Maps old/new emails for Chris Howey and Nathan Youngman.
- **Dependencies:** Git mailmap support.
- **Integration role:** Affects attribution/history readability only.
- **Risks:** None at runtime.
- **Study notes:** Signals long-lived project with maintainer transitions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/CHANGELOG.md`
- **Purpose:** Release history, behavior changes, platform fixes.
- **Key symbols/config:** Adds `FSNOTIFY_DEBUG`, `NewBufferedWatcher`, `AddWith`, `WithBufferSize`, `Event.Has`, backend-specific race and rename fixes.
- **Dependencies:** References upstream PRs/issues and OS APIs (inotify/kqueue/FEN/Windows).
- **Integration role:** Primary source for compatibility/regression expectations in vendored upgrades.
- **Risks:** Behavioral shifts around rename/remove semantics and watch lifecycle can break consumers on upgrade.
- **Study notes:** Focus on 1.6–1.9 entries for current API/runtime guarantees; many fixes target concurrency and symlink edge cases.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/CONTRIBUTING.md`
- **Purpose:** Contributor workflow and test authoring guidance.
- **Key symbols/config:** `go test ./...`, `-short`, script-based integration tests (`watch`, `touch`, `Output:` blocks, platform selectors like `windows:`/`kqueue:`).
- **Dependencies:** Test harness in `testdata`, optional `goon`/Vagrant for multi-OS local runs.
- **Integration role:** Defines how cross-platform behavior is encoded and validated.
- **Risks:** Script DSL complexity can hide platform-specific expectations if misunderstood.
- **Study notes:** Read before touching backend behavior; the script DSL is core to regression coverage.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/LICENSE`
- **Purpose:** BSD-style license terms.
- **Key config:** Redistribution conditions, no endorsement clause, warranty disclaimer.
- **Dependencies:** None (legal metadata).
- **Integration role:** Governs vendoring/redistribution in Moby.
- **Risks:** Compliance risk if notices are omitted downstream.
- **Study notes:** Standard permissive license; low operational impact, high packaging importance.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/README.md`
- **Purpose:** User-facing overview, supported backends, usage and FAQ.
- **Key symbols/config:** `NewWatcher`, `watcher.Events`, `watcher.Errors`, `event.Has(...)`, platform limits (`inotify` sysctls, kqueue FD scaling), unsupported roadmap (fanotify/FSEvents/polling).
- **Dependencies:** Links to `pkg.go.dev`, `cmd/fsnotify`, upstream issue tracker.
- **Integration role:** Operational guidance for consumers embedding fsnotify.
- **Risks:** Mismatch between README claims and vendored code version can mislead integrators.
- **Study notes:** Pay attention to “watch directories, not files” and platform caveats; these explain most user bug reports.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/backend_fen.go`
- **Purpose:** Solaris/illumos backend using event ports (FEN).
- **Key symbols/config:** `fen` struct (`port`, `dirs`, `watches`), `readEvents`, `handleEvent`, `updateDirectory`, `associateFile`, build tag `solaris`.
- **Dependencies:** `golang.org/x/sys/unix` EventPort, `shared` helper, filesystem syscalls.
- **Integration role:** Implements fsnotify backend contract on illumos/Solaris.
- **Risks:** `associateFile` currently hardcodes event bits (`if true { ... } // TODO: implement withOps()`), so op filtering is incomplete; symlink/rename/delete races are actively handled but still complex.
- **Study notes:** Good example of re-register model: every event may require re-association and map cleanup.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/backend_inotify.go`
- **Purpose:** Linux backend over `inotify`.
- **Key symbols/config:** `inotify` struct (`fd`, `inotifyFile`, `watches`, `cookies` LRU), `AddWith` flag mapping, recursive test path support via `recursivePath`, `readEvents` + `handleEvent`.
- **Dependencies:** `x/sys/unix`, `unsafe` event parsing, `shared` send/close logic.
- **Integration role:** Main backend on Linux (`//go:build linux && !appengine`).
- **Risks:** Rename correlation uses small fixed cookie cache (best-effort under heavy churn); recursive rename updates are O(n) over watch map; unsafe buffer parsing demands strict struct-size assumptions.
- **Study notes:** Watch lifecycle details (auto-remove on delete/move-self, parent-delete dedupe) are critical for interpreting event streams.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/backend_kqueue.go`
- **Purpose:** BSD/macOS backend over `kqueue`.
- **Key symbols/config:** `kqueue` struct (`kq`, `closepipe`, `watches`), `addWatch`, `watchDirectoryFiles`, `dirChange`, `newEvent`, `noteAllEvents`.
- **Dependencies:** `x/sys/unix`, `runtime` (darwin Ident=0 workaround), per-file `openMode` from system-specific files.
- **Integration role:** Implements fsnotify semantics on FreeBSD/OpenBSD/NetBSD/DragonFly/macOS, including directory diffing to emulate create behavior.
- **Risks:** High FD usage by design (one FD per file+dir); some historical branches marked effectively untested in comments; symlink and internal vs user watch bookkeeping is subtle.
- **Study notes:** Understand `byUser` vs internal watches and `seen` map; they drive duplicate suppression and create synthesis.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/backend_other.go`
- **Purpose:** Stub backend for unsupported platforms/appengine.
- **Key symbols/config:** `newBackend` returns `errors.New("fsnotify not supported...")`; no-op methods on `other`.
- **Dependencies:** Build tags for unsupported GOOS set.
- **Integration role:** Fails fast at watcher creation while preserving interface shape.
- **Risks:** Consumers must handle `NewWatcher` errors on unsupported targets.
- **Study notes:** The `other` type is mostly structural; runtime path is immediate constructor error.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/backend_windows.go`
- **Purpose:** Windows backend using async `ReadDirectoryChangesW` + I/O completion port.
- **Key symbols/config:** `readDirChangesW` struct (`port`, `input`, `done`, `watches`), `watchMap` by volume/index inode identity, `startRead`, `readEvents`, `WithBufferSize` validation (`>=4096`).
- **Dependencies:** `golang.org/x/sys/windows`, overlapped I/O, `unsafe`/`reflect` for buffer parsing.
- **Integration role:** Implements Windows watcher semantics and rename tracking.
- **Risks:** Complex concurrency and state transitions; overflow/partial packet handling is best-effort (`ErrEventOverflow`); recursive rename path rewrites can be expensive in large watch sets.
- **Study notes:** Distinguish directory-level mask vs per-name masks; both are merged into Windows notify flags.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/fsnotify.go`
- **Purpose:** Public core API/types/options and backend abstraction.
- **Key symbols/config:** `Watcher`, `Event`, `Op` bitmask, errors (`ErrClosed`, `ErrNonExistentWatch`, `ErrEventOverflow`), constructors (`NewWatcher`, `NewBufferedWatcher`), options machinery (`withOpts`, `getOptions`, buffer size), debug env `FSNOTIFY_DEBUG=="1"`.
- **Dependencies:** backend interface implemented by platform files; standard libs only.
- **Integration role:** Stable surface consumed by Moby code; delegates all platform behavior.
- **Risks:** Comment/API naming drift is visible (`WithOps`/`WithNoFollow`/`Watcher.Support` referenced in docs while code exposes lowercased/internal variants like `withOps`, `withNoFollow`, `xSupports`), which can confuse maintainers reading only docs.
- **Study notes:** `enableRecurse` is disabled outside tests; recursive `/...` behavior is not generally active.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/shared.go`
- **Purpose:** Shared close/send synchronization logic reused by backends.
- **Key symbols/config:** `shared{done, mu}`, `sendEvent`, `sendError`, `isClosed`, `close`.
- **Dependencies:** `sync`.
- **Integration role:** Standardizes shutdown semantics and channel send cancellation across backends.
- **Risks:** Event/error sends are blocking unless channel has capacity and receiver progress; expected contract is that consumer drains channels.
- **Study notes:** Backends embedding `*shared` reduce duplicated close-race logic.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/staticcheck.conf`
- **Purpose:** Staticcheck policy.
- **Key config:** Enables `all` checks except `U1000` (unused code allowed).
- **Dependencies:** Staticcheck tooling.
- **Integration role:** Permits platform/build-tag-specific helpers that appear unused per target.
- **Risks:** Disabling `U1000` can hide dead code accumulation.
- **Study notes:** Sensible for multi-backend code where many symbols are build-conditional.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/system_bsd.go`
- **Purpose:** BSD-specific file open flags for kqueue backend.
- **Key symbols/config:** `openMode = O_NONBLOCK | O_RDONLY | O_CLOEXEC`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Injects platform-appropriate open semantics into `backend_kqueue.go`.
- **Risks:** Flag choice affects event fidelity and FD inheritance behavior.
- **Study notes:** `O_CLOEXEC` aligns with changelog focus on preventing FD leaks to child processes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/system_darwin.go`
- **Purpose:** macOS-specific open mode for kqueue watcher handles.
- **Key symbols/config:** `openMode = O_EVTONLY | O_CLOEXEC`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Keeps Darwin behavior separate from BSD generic mode.
- **Risks:** `O_EVTONLY` is Darwin-specific; portability relies on build tags staying correct.
- **Study notes:** This split explains why kqueue code compiles across BSD variants with one shared backend file.

