# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/util/util.go

Source group: `group-035657-7b572211943f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/util/util.go`

**Purpose**
- Provides small utility helpers used across vendored Podman common code:
  - Regex-slice string matching (`StringMatchRegexSlice`)
  - Waiting for file creation with event + polling fallback (`WaitForFile`)

**Important symbols / behavior**
- `StringMatchRegexSlice(s string, re []string) bool`
  - Iterates regex patterns and uses `regexp.MatchString`.
  - Returns `true` on first successful match.
  - Silently ignores regex compile/match errors (`err != nil` is skipped).
- `WaitForFile(path string, chWait chan error, timeout time.Duration) (bool, error)`
  - Returns `(true, e)` if external wait channel `chWait` fires first.
  - Returns `(false, nil)` when target file exists.
  - Returns `(false, err)` for non-`IsNotExist` filesystem errors.
  - Returns timeout error if `timeout` elapses (`timeout==0` means no timeout).
  - Uses `fsnotify` watcher on `filepath.Dir(path)` when possible.
  - Always also polls every `25ms` via `time.After(...)` to avoid hangs/missed events.

**Dependencies**
- Stdlib: `fmt`, `os`, `filepath`, `regexp`, `time`
- External:
  - `github.com/fsnotify/fsnotify` for directory watch events
  - `go.podman.io/storage/pkg/fileutils` for existence checks
  - `github.com/sirupsen/logrus` for watcher close error logging

**Integration role**
- `WaitForFile` is a synchronization primitive for startup/IPC/runtime-file readiness flows in container tooling.
- Dual strategy (inotify + polling) improves robustness across environments where watcher setup fails or notifications are missed.
- Vendored location indicates this is shared utility imported by higher-level Podman components rather than app-specific logic.

**Risks / edge cases**
- `StringMatchRegexSlice` hides invalid regex patterns; config mistakes can fail silently.
- `WaitForFile` uses `time.After(25ms)` inside loop, creating a new timer each iteration (simple but allocation-heavy under long waits).
- `inotifyEvents` can be `nil` if watcher setup fails; select-case on nil channel is disabled, so polling becomes sole path (intentional).
- `chWait` is unidirectional signal input; caller must ensure it is driven/closed appropriately to avoid leaked waits when timeout is zero.

**Study notes**
- Compare with call sites to understand meaning of the boolean return (`true` = exited due to `chWait`, `false` = file/timeout/error path).
- If tuning for scale, inspect whether 25ms polling cadence impacts CPU in large fan-out waits.
- If regex validation matters at config-load time, consider precompiling patterns elsewhere instead of relying on this helper.

