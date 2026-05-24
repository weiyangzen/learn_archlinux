# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/backend_inotify.go

Source group: `group-034891-7d7b3da98445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/.cirrus.yml`
- **Purpose**: FreeBSD CI task definition for this vendored `fsnotify` snapshot.
- **Important config**: Uses `freebsd-14-2`; installs Go via `pkg`; runs `go test -parallel 1 -race ./...` as non-root user `cirrus`; sets `FSNOTIFY_BUFFER=4096`; final run enables `FSNOTIFY_DEBUG=1` and `-v`.
- **Dependencies**: Cirrus CI runtime, FreeBSD package manager, Go toolchain, `sudo`, `pw`.
- **Integration role**: Verifies kqueue/FreeBSD behavior and race-safety in upstream CI assumptions.
- **Risks**: Duplicate `go test` line appears intentional for flake/race exposure but increases CI time; env preservation only lists `FSNOTIFY_BUFFER` even when `FSNOTIFY_DEBUG` is set.
- **Study notes**: Good reference for reproducing FreeBSD-specific issues locally (non-root + race + serialized tests).

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/.gitignore`
- **Purpose**: Ignore test/build artifacts.
- **Important config**: Ignores `*.test`, `*.test.exe`, `fsnotify` binaries, and test helper outputs (`/test/kqueue`, `/test/a.out`).
- **Dependencies**: Go tool output conventions.
- **Integration role**: Keeps vendor tree clean during local test/build runs.
- **Risks**: Minimal; narrow patterns reduce accidental masking.
- **Study notes**: Indicates project includes command binaries (`cmd/fsnotify`) and platform test helpers.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/.mailmap`
- **Purpose**: Canonicalize contributor identities.
- **Important symbols/config**: Maps old/new emails for maintainers.
- **Dependencies**: Git tooling that honors `.mailmap`.
- **Integration role**: Affects attribution in logs/shortlog.
- **Risks**: None runtime; only metadata quality.
- **Study notes**: Confirms active maintainer continuity across email changes.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/CHANGELOG.md`
- **Purpose**: Release history and behavioral changes across backends.
- **Important config/symbols**: Notes `FSNOTIFY_DEBUG`, `NewBufferedWatcher`, `AddWith`, backend fixes (inotify/kqueue/windows/fen), and Go version floors.
- **Dependencies**: Tied to GitHub issues/PRs and backend OS APIs.
- **Integration role**: Primary source for compatibility/regression expectations in vendored consumers.
- **Risks**: Header ordering is non-monotonic (`1.9.0` listed before `1.8.0`), so readers should not assume strict chronology from position alone.
- **Study notes**: Highlights repeated themes: rename/delete edge cases, race fixes, symlink semantics, overflow handling.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/CONTRIBUTING.md`
- **Purpose**: Contributor process + test script DSL documentation.
- **Important symbols/config**: `go test ./...`; `-short`; script commands (`watch`, `unwatch`, fs ops, `require/skip`, platform blocks like `windows:` and `kqueue:`); debug via `FSNOTIFY_DEBUG`.
- **Dependencies**: Integration tests and `testdata` script harness.
- **Integration role**: Defines how backend-parity tests are authored and validated.
- **Risks**: Script behavior assumptions (path rewriting, quoting rules, no `\` continuation) can surprise contributors.
- **Study notes**: Crucial for understanding expected cross-platform event normalization.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/LICENSE`
- **Purpose**: BSD-3-Clause style license terms.
- **Important config**: Redistribution allowed with notice retention; no endorsement using Google/contributor names; warranty disclaimer.
- **Dependencies**: Legal compliance in downstream redistribution.
- **Integration role**: Enables vendoring in Podman test tooling.
- **Risks**: Compliance risk only if notices are removed.
- **Study notes**: Mentions both Go Authors and fsnotify Authors.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/README.md`
- **Purpose**: User-facing overview, API usage, platform matrix, FAQ.
- **Important symbols/config**: `NewWatcher`, `Events`/`Errors` loop, `Add`, backend support table, Linux/sysctl limits, kqueue fd-cost, unsupported roadmap (fanotify/FSEvents/USN/polling).
- **Dependencies**: OS-native notification mechanisms and `golang.org/x/sys`.
- **Integration role**: Contract-level behavior guide for consumers.
- **Risks**: Some statements are intentionally high-level; backend-specific caveats in code may be stricter.
- **Study notes**: Reiterates directory-vs-file watching guidance and noisy `Chmod` expectations.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/backend_fen.go`
- **Purpose**: Solaris/illumos FEN backend implementation.
- **Important symbols/config**: `fen` struct (`port`, `dirs`, `watches`), `newBackend`, `AddWith`, `Remove`, `readEvents`, `handleEvent`, `updateDirectory`, `associateFile`; `defaultBufferSize=0`.
- **Dependencies**: `golang.org/x/sys/unix` EventPort API, `internal.Debug`, filesystem stat/read calls.
- **Integration role**: Provides fsnotify semantics for `//go:build solaris`.
- **Risks**: `associateFile` contains `TODO: implement withOps()` and currently hardcodes modified/attrib watches; possible semantic mismatch with `WithOps`. Racy filesystem churn paths are handled best-effort.
- **Study notes**: Tracks explicitly watched dirs/files separately; suppresses some noisy writes/removals; re-association logic is central for correctness.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/backend_inotify.go`
- **Purpose**: Linux inotify backend with optional recursive mode (test-gated).
- **Important symbols/config**: `inotify` struct (`fd`, `inotifyFile`, `watches`, cookie ring), `AddWith` op→mask mapping, `register/remove`, `readEvents`, `handleEvent`, `newEvent`, `ErrEventOverflow` on `IN_Q_OVERFLOW`.
- **Dependencies**: `unix.Inotify*` syscalls, unsafe parsing of event buffer, shared close/event helpers.
- **Integration role**: Primary Linux path for fsnotify consumers.
- **Risks**: Complex rename/move semantics and recursive path updates can be edge-case heavy; concurrent remove vs event handling intentionally skips missing watches.
- **Study notes**: Cookie ring buffer (fixed 10) avoids unbounded rename-cookie growth and is a key design detail.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/backend_kqueue.go`
- **Purpose**: BSD/macOS/dragonfly backend using `kqueue`.
- **Important symbols/config**: `kqueue` struct (`kq`, `closepipe`, `watches`), `newKqueue`, `addWatch`, `watchDirectoryFiles`, `dirChange`, `newEvent`; `noteAllEvents`; ignores Darwin `Ident=0` anomalies.
- **Dependencies**: `unix.Kqueue/Kevent/Open`, per-file descriptors, `internal.Debug`.
- **Integration role**: Emulates inotify-like behavior on kqueue systems (including synthetic create tracking).
- **Risks**: FD-heavy model scales poorly on large trees; directory diffing for create detection can be expensive and race-prone under heavy churn.
- **Study notes**: Symlink handling (`linkName`) ensures emitted paths match user-added paths where possible.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/backend_other.go`
- **Purpose**: Stub backend for unsupported/appengine targets.
- **Important symbols/config**: Build tags exclude supported OSes; `newBackend` returns unsupported error; methods are no-op placeholders.
- **Dependencies**: None beyond stdlib `errors`.
- **Integration role**: Keeps package compilable on unsupported platforms with explicit failure at watcher creation.
- **Risks**: Methods returning nil/no-op could mask misuse if called on `other`, but `newBackend` already returns error.
- **Study notes**: Matches changelog note about easier unsupported-platform builds.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/backend_windows.go`
- **Purpose**: Windows backend built on `ReadDirectoryChangesW` + IO completion port.
- **Important symbols/config**: `readDirChangesW` struct (`port`, `input`, `done`, `watches`), `defaultBufferSize=50`, `WithBufferSize` minimum enforced at 4096 in `AddWith`, `watchMap` keyed by volume+inode, `startRead/readEvents`, rename handling with old/new name pairing.
- **Dependencies**: `golang.org/x/sys/windows`, overlapped I/O, unsafe buffer decoding.
- **Integration role**: Implements Windows semantics and buffer-overflow behavior mapped to `ErrEventOverflow`.
- **Risks**: Complex state machine (completion port + provisional flags + rename rebasing) is correctness-sensitive; buffer sizing directly impacts missed events.
- **Study notes**: Internal `sysFS*` mask layer is legacy compatibility glue and a likely cleanup candidate.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/fsnotify.go`
- **Purpose**: Public API and cross-platform contract for fsnotify.
- **Important symbols/config**: `Watcher`, `Event`, `Op` constants, `NewWatcher`, `NewBufferedWatcher`, `Add/AddWith/Remove/Close/WatchList`, options (`WithBufferSize`, internal `withOps`, `withNoFollow`, `withCreate`), errors (`ErrClosed`, `ErrNonExistentWatch`, `ErrEventOverflow`), `FSNOTIFY_DEBUG`.
- **Dependencies**: Delegates to backend interface selected by build tags.
- **Integration role**: Single abstraction layer Podman tooling uses; behavior documentation lives here and README.
- **Risks**: Option helpers `withOps/withNoFollow` are unexported in this snapshot, so external configurability appears limited despite docs mentioning `WithOps`; verify against version intent.
- **Study notes**: `recursivePath` feature is disabled globally (`enableRecurse=false`) outside tests.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/shared.go`
- **Purpose**: Shared lifecycle/event-send primitives for backends.
- **Important symbols/config**: `shared` struct (`done`, mutex), `sendEvent`, `sendError`, `isClosed`, `close`.
- **Dependencies**: Go channels + mutex only.
- **Integration role**: Centralizes close signaling and non-blocking close-aware channel sends.
- **Risks**: Correctness depends on all backends consistently honoring `shared` semantics; Windows backend has custom closure logic instead.
- **Study notes**: `close()` is idempotent and guards double-close races.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/staticcheck.conf`
- **Purpose**: Staticcheck policy.
- **Important config**: Enables `all` checks but disables `U1000` (unused functions).
- **Dependencies**: `staticcheck` tooling.
- **Integration role**: Keeps lint strict while allowing dead/internal helpers.
- **Risks**: Disabling `U1000` can hide stale code accumulation.
- **Study notes**: Consistent with backend-specific helper depth and build-tagged code paths.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/system_bsd.go`
- **Purpose**: BSD-specific `openMode` constant for kqueue backend.
- **Important symbols/config**: `openMode = O_NONBLOCK | O_RDONLY | O_CLOEXEC`.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Platform-tuned file open flags used by `backend_kqueue.go`.
- **Risks**: Wrong flag composition would impact event delivery or fd leakage; current flags align with nonblocking + CLOEXEC goals.
- **Study notes**: Split from Darwin due to differing flag availability/behavior.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/system_darwin.go`
- **Purpose**: Darwin-specific `openMode` constant.
- **Important symbols/config**: `openMode = O_EVTONLY | O_CLOEXEC`; comment notes `O_EVTONLY` absent on BSD.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: Reduces unnecessary read permissions while enabling vnode event observation on macOS.
- **Risks**: macOS-specific semantics; portability relies on build tags.
- **Study notes**: Complements BSD variant to keep kqueue open behavior correct per OS.

