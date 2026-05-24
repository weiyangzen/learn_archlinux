# Research: sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/watch/inotify_tracker.go

Source group: `group-035374-dbd8781dae83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/watch/filechanges.go`

- **Purpose:** Defines the `FileChanges` event container used by watchers to signal file state transitions (`Modified`, `Truncated`, `Deleted`) via channels.
- **Important symbols/configuration:**
  - `type FileChanges struct { Modified, Truncated, Deleted chan bool }`
  - `NewFileChanges()` creates each channel with buffer size `1`.
  - `NotifyModified/NotifyTruncated/NotifyDeleted()` call `sendOnlyIfEmpty`.
  - `sendOnlyIfEmpty(ch)` uses non-blocking send (`select { case ch <- true: default: }`) to coalesce repeated events.
- **Dependencies:** Standard Go channels only (no external imports).
- **Integration role:** Shared event primitive returned by `FileWatcher.ChangeEvents`; both inotify and polling implementations emit through this abstraction.
- **Risks:**
  - Event compression drops duplicates by design; high-frequency changes collapse into one unread notification.
  - Channels are not closed here; lifecycle closure responsibility is elsewhere.
- **Study notes:** This is a deliberate “edge-trigger-like” signal model, not a lossless event stream.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/watch/inotify.go`

- **Purpose:** Linux/inotify-backed `FileWatcher` implementation using `fsnotify`.
- **Important symbols/configuration:**
  - `InotifyFileWatcher{Filename, Size}` tracks watched path and last known size.
  - `BlockUntilExists(t)`:
    - Registers create watch via `WatchCreate`.
    - Fast-path `os.Stat` check to avoid missing pre-existing file.
    - Waits on `Events(fw.Filename)` until matching absolute path appears.
  - `ChangeEvents(t, pos)`:
    - Registers `Watch(fw.Filename)`, sets initial `Size=pos`.
    - Goroutine consumes fsnotify events and maps ops:
      - `Remove`/`Rename` -> `NotifyDeleted()` and stop.
      - `Chmod`/`Write` -> `os.Stat`, detect truncate (`prevSize > newSize`) vs modify.
- **Dependencies:**
  - Stdlib: `fmt`, `os`, `filepath`
  - External: `github.com/fsnotify/fsnotify`, `gopkg.in/tomb.v1`, `github.com/nxadm/tail/util`
  - Internal tracker API: `Watch`, `WatchCreate`, `RemoveWatch`, `RemoveWatchCreate`, `Events`
- **Integration role:** Primary event-driven backend for tailing on platforms with inotify/fsnotify; emits `FileChanges` for higher-level tail loop.
- **Risks:**
  - Uses `util.Fatal` on stat errors (process-level fatal behavior in library path).
  - `Chmod` treated as potential delete/write signal (necessary for unlink/open-fd behavior, but can over-trigger checks).
  - One goroutine per `ChangeEvents` call; caller must manage tomb lifecycle.
- **Study notes:** `pos` input is critical for truncation correctness; rename/remove explicitly tears down watch.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/watch/inotify_tracker.go`

- **Purpose:** Global shared inotify tracker multiplexing many file watches onto a single `fsnotify.Watcher`.
- **Important symbols/configuration:**
  - `InotifyTracker` fields:
    - `chans map[string]chan fsnotify.Event` per-file event channels
    - `done map[string]chan bool` cancellation channel per file
    - `watchNums map[string]int` refcount per underlying watched path
    - command channels: `watch`, `remove`, `error`
  - Singleton init:
    - `shared *InotifyTracker`
    - `once.Do(goRun)` ensures one `run()` goroutine/watcher.
  - Public API:
    - `Watch`, `WatchCreate`, `RemoveWatch`, `RemoveWatchCreate`, `Events`, `Cleanup`
  - `addWatch`:
    - For create mode, watches parent dir (`filepath.Dir(fname)`).
    - Refcounted `watcher.Add`.
  - `removeWatch`:
    - Closes per-file channel, decrements refcount, calls `watcher.Remove` when count hits zero.
    - Unlocks before `Remove` to avoid deadlock (fsnotify removal is synchronous).
  - `run` loop:
    - Serializes add/remove requests.
    - Forwards `watcher.Events` via `sendEvent`.
    - Logs non-`EINTR` errors from `watcher.Errors`.
- **Dependencies:**
  - Stdlib: `log`, `os`, `path/filepath`, `sync`, `syscall`
  - External: `github.com/fsnotify/fsnotify`
  - Internal: `github.com/nxadm/tail/util`
- **Integration role:** Core concurrency and resource-sharing layer used by `inotify.go`; avoids one watcher per tailed file.
- **Risks:**
  - Global singleton lifetime means shared mutable state across all tail users in-process.
  - `Events(fname)` assumes tracker already initialized; misuse before `Watch*` can yield nil channel behavior.
  - Errors returned over a single shared `error` channel rely on serialized request handling correctness.
  - Uses `util.Fatal` if watcher creation fails.
- **Study notes:** Refcounting on parent directory for create-watches is key for scale and correctness.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/watch/polling.go`

- **Purpose:** Polling-based `FileWatcher` fallback for environments where inotify-style notifications are unavailable/unwanted.
- **Important symbols/configuration:**
  - `PollingFileWatcher{Filename, Size}`
  - Global `POLL_DURATION` initialized to `250ms` in `init()`.
  - `BlockUntilExists(t)` loops on `os.Stat` + `time.After(POLL_DURATION)` until file exists or tomb dies.
  - `ChangeEvents(t, pos)`:
    - Captures original file info (`origFi`) for identity checks.
    - Goroutine loops with `time.Sleep(POLL_DURATION)`, performs:
      - delete detection (`IsNotExist`, plus Windows permission special case)
      - rename/move detection via `!os.SameFile(origFi, fi)`
      - truncation/size-growth checks via `prevSize` vs `fi.Size()`
      - modtime change fallback (`fi.ModTime()`) -> modified
- **Dependencies:**
  - Stdlib: `os`, `runtime`, `time`
  - External: `gopkg.in/tomb.v1`
  - Internal: `github.com/nxadm/tail/util`
- **Integration role:** Alternative backend implementing same `FileWatcher` interface; provides portability at cost of latency/CPU.
- **Risks:**
  - Polling interval trades responsiveness for overhead.
  - `util.Fatal` on unexpected stat errors can terminate process.
  - Modtime-based detection may emit extra modified signals depending on filesystem timestamp behavior.
- **Study notes:** Includes explicit Windows handle/permission behavior rationale; identity check (`SameFile`) is central to rename detection.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/watch/watch.go`

- **Purpose:** Declares `FileWatcher` interface contract for file change backends.
- **Important symbols/configuration:**
  - `BlockUntilExists(*tomb.Tomb) error`
  - `ChangeEvents(*tomb.Tomb, int64) (*FileChanges, error)` where offset arg enables truncation detection.
  - Comment notes returned channels become unusable after deletion/truncation paths.
- **Dependencies:** `gopkg.in/tomb.v1`.
- **Integration role:** Abstraction boundary allowing tail logic to swap inotify and polling implementations transparently.
- **Risks:**
  - Interface relies on behavioral conventions (channel lifecycle semantics) not enforced by type system.
- **Study notes:** This file is the key seam for testing and backend substitution.

