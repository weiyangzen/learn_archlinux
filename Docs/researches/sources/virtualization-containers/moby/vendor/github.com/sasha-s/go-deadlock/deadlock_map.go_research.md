# Research: sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/deadlock_map.go

Source group: `group-033913-555478c6bc68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/.travis.yml`
- **Purpose:** Legacy CI matrix for the vendored `go-deadlock` module.
- **Important config/symbols:** Go versions `1.9.x` through `1.16.x`, plus `master` and `tip`; architectures `amd64`, `ppc64le`; `script: ./test.sh`; Codecov upload in `after_success`.
- **Dependencies:** Travis CI environment, `golang.org/x/tools/cmd/cover`, network access for `go get` and Codecov bash uploader.
- **Integration role:** Documents upstream test expectations and compatibility targets for this vendored dependency.
- **Risks:** Uses deprecated `go get` behavior and old Travis model; `master/tip` can make CI flaky; remote `curl | bash` upload step is supply-chain sensitive.
- **Study notes:** Useful as historical compatibility signal, not authoritative for modern Go toolchain practices.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/LICENSE`
- **Purpose:** Apache License 2.0 terms for the vendored package.
- **Important config/symbols:** Standard Apache-2.0 grants (copyright + patent), redistribution conditions, disclaimer/limitation.
- **Dependencies:** None (legal text only).
- **Integration role:** Governs legal reuse/modification/distribution of this vendored code in Moby.
- **Risks:** Compliance risk if notices/attributions are dropped in redistribution.
- **Study notes:** Confirms permissive licensing with explicit patent grant; keep license text and notices intact.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/Readme.md`
- **Purpose:** Upstream user guide for runtime deadlock detection wrappers around `sync.Mutex`/`sync.RWMutex`.
- **Important config/symbols:** `deadlock.Mutex`, `deadlock.RWMutex`, and `Opts` fields (`Disable`, `DisableLockOrderDetection`, `DeadlockTimeout`, `OnPotentialDeadlock`, `MaxMapSize`, `PrintAllCurrentGoroutines`, `LogBuf`).
- **Dependencies:** Go runtime stack traces; mutex-based concurrency (explicitly not channel deadlock analysis).
- **Integration role:** Explains semantics and operational knobs used by code in `deadlock.go`.
- **Risks:** Default `OnPotentialDeadlock` exits process (`os.Exit(2)` in code), which is high-impact in production if enabled unintentionally.
- **Study notes:** README’s examples map directly to implemented detection modes: lock-order inversion, recursive/self-locking patterns, long lock wait detection.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/deadlock.go`
- **Purpose:** Core implementation of deadlock-detecting mutex/RWMutex drop-in types.
- **Important config/symbols:**
  - Global `Opts` config and defaults.
  - Wrappers: `Mutex`, `RWMutex`, plus trivial wrappers for `Cond`, `Locker`, `Once`, `Pool`, `WaitGroup`.
  - Detection flow: `lock()` -> `preLock()`/`postLock()` and optional `checkDeadlock()` goroutine when timeout > 0.
  - State holder: `lockOrder` (`cur` map of currently held locks + goroutine IDs, `order` map of observed ordering edges).
  - `header = "POTENTIAL DEADLOCK:"`.
- **Dependencies:** `sync`, `time`, `os`, `fmt`, `bufio`, and external `github.com/petermattis/goid` for goroutine IDs; stack helpers in `stacktraces.go`.
- **Integration role:** Provides behavior consumed by any code replacing stdlib mutexes with this package’s types.
- **Risks:**
  - Global mutable state (`Opts`, `lo`) affects whole process.
  - Per-lock attempt goroutine for timeout detection can add overhead under high lock frequency.
  - Lock-order map reset at `MaxMapSize` trades bounded memory for potential loss of historical ordering evidence.
  - Default callback exits process; false positives become availability risk.
- **Study notes:** Detection is heuristic/runtime-observation-based, not formal proof; lock ordering only tracked within same goroutine at acquisition time.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/deadlock_map.go`
- **Purpose:** Go 1.9+ build-tagged wrapper exposing `sync.Map` as `deadlock.Map`.
- **Important config/symbols:** Build tag `// +build go1.9`; type `Map struct { sync.Map }`.
- **Dependencies:** `sync.Map` availability in Go 1.9+.
- **Integration role:** API parity convenience with sync package; no deadlock instrumentation in this wrapper.
- **Risks:** Naming can imply extra behavior, but it is a plain embed.
- **Study notes:** Thin compatibility shim only.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/stacktraces.go`
- **Purpose:** Stack capture/format utilities for deadlock diagnostics output.
- **Important config/symbols:**
  - `callers(skip)` captures PCs.
  - `printStack()` formats frames, shortens paths, annotates top frame with `<<<<<`.
  - Source snippet cache `fileSources.lines` and `getSourceLines()`.
  - `stacks()` captures all goroutines.
- **Dependencies:** `runtime`, filesystem reads (`ioutil.ReadFile`), OS/user path lookup.
- **Integration role:** Supplies human-readable evidence for reports emitted by `deadlock.go`.
- **Risks:**
  - Reads source files at runtime for code snippets; may fail or be stale in containerized/minimal deploys.
  - Uses deprecated `ioutil` package style (works but legacy).
  - Global cache can grow with many unique file paths.
- **Study notes:** Output quality depends on source availability and frame-to-line mapping assumptions.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/test.sh`
- **Purpose:** Upstream test/coverage script used by CI.
- **Important config/symbols:** Iterates `go list ./...`; runs `go test -bench=. -coverprofile=profile.out -covermode=atomic`; concatenates into `coverage.txt`.
- **Dependencies:** Go toolchain; package list resolution.
- **Integration role:** Validates package behavior and produces coverage artifact for Codecov.
- **Risks:** Running benchmarks in CI can increase runtime/noise; profile concatenation may duplicate mode headers depending on Go output format/version.
- **Study notes:** Script assumes classic GOPATH/module-compatible `go list` and local write permissions.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sasha-s/go-deadlock/trylock.go`
- **Purpose:** Go 1.18+ `TryLock`/`TryRLock` support for deadlock types.
- **Important config/symbols:**
  - Build tag `// +build go1.18`.
  - Methods: `(*Mutex).TryLock`, `(*RWMutex).TryLock`, `(*RWMutex).TryRLock`.
  - Internal `trylock()` calls `preLock`; on success `postLock`, on failure `postUnlock` rollback.
- **Dependencies:** Go 1.18 sync try-lock APIs.
- **Integration role:** Extends wrapper parity with newer stdlib mutex features while preserving lock-order tracking.
- **Risks:** No timeout-based deadlock detection in try paths by design; only ordering bookkeeping occurs.
- **Study notes:** Failed try-lock path intentionally unwinds pre-acquisition state to avoid contaminating lock-order model.

