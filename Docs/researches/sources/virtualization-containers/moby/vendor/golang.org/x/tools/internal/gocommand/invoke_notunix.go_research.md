# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gocommand/invoke_notunix.go

Source group: `group-034361-8fb5449f5220`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gocommand/invoke.go`
- **Purpose:** Core execution layer for `go` subprocesses: builds arguments, manages environment/working dir, runs commands with cancellation behavior, and retries serially on `go.mod` concurrency conflicts.
- **Important symbols/configuration:**
  - `Runner` with `inFlight` (bounded concurrency, `maxInFlight=10`) and `serialized` (single serial lane).
  - `Run`, `RunRaw`, `RunPiped`, `runConcurrent`, `runPiped`.
  - `modConcurrencyError` regex triggers serial retry after concurrent failure.
  - `Invocation` fields (`Verb`, `Args`, `BuildFlags`, `ModFlag`, `ModFile`, `Overlay`, `Env`, `CleanEnv`, `WorkingDir`).
  - `runCmdContext` sends `os.Interrupt` then `Kill`, sets `WaitDelay=30s`, and manually pipes stdout to stop copying promptly on cancellation.
  - `DebugHangingGoCommands` + `handleHangingGoCommand` diagnostics path.
  - `WriteOverlays` creates temp files + `overlay.json` for `go list -overlay`.
- **Dependencies:** stdlib (`os/exec`, `context`, `sync`, `time`, `regexp`, `encoding/json`, etc.) and `golang.org/x/tools/internal/event` telemetry keys/labels.
- **Integration role:** Foundational utility used by higher-level package helpers (e.g., vendoring/version detection) to run all `go` invocations consistently with logging, cancellation, and error normalization.
- **Risks:**
  - Error wrapping includes full `stderr`; can be large/noisy and may expose sensitive text from tool output.
  - `runPiped` drains all worker slots before serial run; safe by design but can add latency under heavy parallel usage.
  - Overlay temp files persist until caller executes returned cleanup; leak risk if cleanup omitted.
- **Study notes:** Argument ordering differs by verb (`mod` subverb before flags, `get` handling differs, default path for `list/build`). `PWD` injection preserves symlink-sensitive cwd behavior.

### `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gocommand/invoke_notunix.go`
- **Purpose:** Non-Unix build variant defining stuck-process signal behavior.
- **Important symbols/configuration:** `//go:build !unix`; `sigStuckProcess = os.Kill`.
- **Dependencies:** stdlib `os`.
- **Integration role:** Consumed by hanging-command diagnostics in `invoke.go` to choose platform-appropriate termination signal.
- **Risks:** No SIGQUIT-style stack dump capability on non-Unix; debugging fidelity is lower.
- **Study notes:** Minimal OS-specific shim; complements `invoke_unix.go`.

### `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gocommand/invoke_unix.go`
- **Purpose:** Unix build variant for stuck-process signal selection.
- **Important symbols/configuration:** `//go:build unix`; `sigStuckProcess = syscall.SIGQUIT`.
- **Dependencies:** stdlib `syscall`.
- **Integration role:** Enables `invoke.go` hang handling to request subprocess stack traces before forced exit.
- **Risks:** SIGQUIT behavior is Unix-specific; downstream expectations must remain build-tag aware.
- **Study notes:** Comment typo (`Sigstuckprocess`) is cosmetic; exported API unaffected.

### `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gocommand/vendor.go`
- **Purpose:** Detects whether module/workspace vendoring should be considered enabled based on `GOFLAGS`, module metadata, Go version semantics, and vendor directory presence.
- **Important symbols/configuration:**
  - `ModuleJSON` (subset of `go list -m` metadata representation).
  - `VendorEnabled`, `WorkspaceVendorEnabled`.
  - Helpers: `getMainModuleAnd114`, `getWorkspaceMainModules`.
  - `modFlagRegexp` parses `-mod` from `GOFLAGS`.
  - Uses `semver.Compare("v"+GoVersion, "v1.14")` for auto-vendor rule.
- **Dependencies:** `Runner.Run` from this package, stdlib FS/path/text packages, `golang.org/x/mod/semver`.
- **Integration role:** Policy helper for callers that need to decide if `-mod=vendor` behavior should be assumed/activated.
- **Risks:**
  - `modFlagRegexp` is simple and may miss edge formatting/quoting in complex `GOFLAGS`.
  - `getWorkspaceMainModules` assumes output lines are grouped in 4; malformed output with non-multiple-of-4 lines can panic on indexing.
  - `WorkspaceVendorEnabled` treats vendor dir near `GOWORK` as sufficient without per-module Go version gating.
- **Study notes:** Logic intentionally mirrors Go command defaults (“setDefaultBuildMod” inspiration), so behavior tracks Go toolchain conventions rather than custom heuristics.

### `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/gocommand/version.go`
- **Purpose:** Queries and parses Go tool version information from the `go` command.
- **Important symbols/configuration:**
  - `GoVersion`: runs `go list -e -f {{context.ReleaseTags}} -- unsafe`, strips build-mod flags, appends `GO111MODULE=off`, returns highest `go1.X` minor.
  - `GoVersionOutput`: returns raw `go version` output.
  - `ParseGoVersionOutput`: regex extraction of `go...` or `devel ...`.
- **Dependencies:** `Runner.Run`, stdlib `regexp`, `strings`, `slices`, `fmt`.
- **Integration role:** Supplies version gating inputs for other logic that must adapt to toolchain capabilities/behavior.
- **Risks:**
  - Depends on output shape (`[go1.1 ...]`) and bracket slicing; unexpected format can fail parse.
  - `GO111MODULE=off` workaround is intentionally imperfect for Go 1.21+ toolchain directive cases (called out in comment).
- **Study notes:** `slices.Backward(tags)` is used to find highest tag efficiently assuming release tags are ordered ascending.

