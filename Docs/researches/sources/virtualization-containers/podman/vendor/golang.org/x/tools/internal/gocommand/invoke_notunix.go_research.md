# Research: sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/gocommand/invoke_notunix.go

Source group: `group-035914-76d2739f1cff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/gocommand/invoke.go`

- **Purpose:** Core execution layer for `go` subprocesses with concurrency control, cancellation behavior, friendly error wrapping, overlay-file support, and hang diagnostics.
- **Important symbols/config:**
  - `Runner` with `inFlight` (max `10`) and `serialized` channels.
  - `Run`, `RunRaw`, `RunPiped`, `runConcurrent`, `runPiped`.
  - `modConcurrencyError` regexp: detects `go.mod ... contents have changed` and triggers serialized retry.
  - `Invocation` fields: `Verb`, `Args`, `BuildFlags`, `ModFlag`, `ModFile`, `Overlay`, `Env`, `CleanEnv`, `WorkingDir`, `Logf`.
  - `runCmdContext`: sends `os.Interrupt`, waits, then `Kill`; sets `WaitDelay=30s`; manually handles stdout pipe to avoid unbounded copy after cancellation.
  - `DebugHangingGoCommands` + `handleHangingGoCommand`: test/debug path that dumps `ps`/`lsof`/`fstat`, signals stuck child, then `log.Fatalf`.
  - `WriteOverlays`: materializes in-memory overlays to temp files + `overlay.json` for `go list -overlay`.
- **Dependencies:** stdlib process/filesystem/time packages; `golang.org/x/tools/internal/event` + `keys` + `label` for telemetry.
- **Integration role:** This is the package’s control plane; all higher-level helpers (`vendor.go`, `version.go`) depend on `Runner`/`Invocation` semantics for robust `go` command execution.
- **Risks/edge cases:**
  - `modFlagRegexp`-style detection in other file is simplistic; here retry trigger also relies on error text matching.
  - `runPiped` drains all worker slots before serialized run; correct but can increase latency under heavy concurrency.
  - Friendly errors always append full stderr; useful but potentially noisy/large.
  - Hang-debug path intentionally exits process (`log.Fatalf`) when enabled.
- **Study notes:** Focus on cancellation lifecycle (`Start`/`Wait` goroutine + interrupt/kill escalation), and why `PWD` is injected to preserve path identity on Darwin/module workflows.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/gocommand/invoke_notunix.go`

- **Purpose:** Non-Unix build variant for stuck-process signal constant.
- **Important symbols/config:** `//go:build !unix`; `sigStuckProcess = os.Kill`.
- **Dependencies:** `os`.
- **Integration role:** Used by `handleHangingGoCommand` in `invoke.go` when trying to terminate/debug a hanging `go` subprocess.
- **Risks:** Non-Unix lacks `SIGQUIT` stack-dump behavior, so diagnostics are weaker than Unix.
- **Study notes:** This file exists purely for build-tag split; behavior parity is intentionally limited by platform signaling primitives.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/gocommand/invoke_unix.go`

- **Purpose:** Unix build variant selecting a diagnostic-friendly signal for stuck subprocesses.
- **Important symbols/config:** `//go:build unix`; `sigStuckProcess = syscall.SIGQUIT`.
- **Dependencies:** `syscall`.
- **Integration role:** Enables `handleHangingGoCommand` to request goroutine/process dump behavior before forced termination.
- **Risks:** Signal semantics are OS-dependent, but guarded by Unix build tag.
- **Study notes:** Tiny file, but operationally important for postmortem quality in CI/test hangs.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/gocommand/vendor.go`

- **Purpose:** Detect whether module/workspace vendoring should be considered enabled using `go` command state plus filesystem checks.
- **Important symbols/config:**
  - `ModuleJSON` (subset of `go list -m` metadata).
  - `VendorEnabled`: checks `GOFLAGS` for `-mod=...`; explicit `vendor` wins; explicit non-vendor disables; otherwise applies Go 1.14 auto-vendor rule if `vendor/` exists and module `GoVersion >= 1.14`.
  - `WorkspaceVendorEnabled`: checks `GOWORK`, then `vendor/` beside workspace file.
  - `getMainModuleAnd114`, `getWorkspaceMainModules`: parse multiline formatted `go list -m -f` output.
  - `modFlagRegexp = -mod[ =](\w+)`.
- **Dependencies:** stdlib (`os`, `filepath`, `regexp`, `strings`, `time`, etc.), `golang.org/x/mod/semver`, and local `Runner`.
- **Integration role:** Policy helper for callers deciding default module download behavior (`vendor` vs module cache/network).
- **Risks/edge cases:**
  - `modFlagRegexp` may miss more complex `GOFLAGS` quoting/escaping patterns.
  - Parsers rely on strict line-count/layout from `go list -f`; format drift would break parsing.
  - `WorkspaceVendorEnabled` assumes non-empty `GOWORK` path when statting sibling `vendor/`.
- **Study notes:** Good file to understand “implicit vs explicit” vendoring decisions and how tool behavior mirrors Go command defaults.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/gocommand/version.go`

- **Purpose:** Utilities to query and parse Go toolchain version information from `go` command output.
- **Important symbols/config:**
  - `GoVersion`: runs `go list -e -f {{context.ReleaseTags}} -- unsafe`, parses highest `go1.X` minor.
  - Clears build/mod flags and appends `GO111MODULE=off` to reduce dependency on broken `go.mod/go.work`.
  - `GoVersionOutput`: raw `go version` output.
  - `ParseGoVersionOutput`: regex `^go version (go\S+|devel \S+)`.
- **Dependencies:** stdlib (`fmt`, `regexp`, `strings`, `context`) + local `Runner`.
- **Integration role:** Version gating/helper for higher-level tooling that must adapt behavior to Go command capabilities.
- **Risks/edge cases:**
  - Comment notes known tradeoff: `GO111MODULE=off` can affect Go 1.21+ toolchain directive/release tags.
  - Parsing expects bracketed tag list shape; malformed output fails.
  - `ParseGoVersionOutput` intentionally strict; unrecognized formats return empty string.
- **Study notes:** Distinguish two version sources: capability tags (`GoVersion`) vs human-readable binary string (`GoVersionOutput`/parser).

