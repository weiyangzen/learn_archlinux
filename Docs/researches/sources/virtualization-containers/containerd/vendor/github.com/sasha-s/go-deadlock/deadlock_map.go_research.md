# Research: sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/deadlock_map.go

Source group: `group-028973-210c530262e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/.travis.yml`
- **Purpose:** Legacy CI matrix for the upstream `go-deadlock` project (multi-arch + multi-Go-version testing, coverage upload).
- **Important config/symbols:** `arch: amd64/ppc64le`, Go versions `1.9.x` through `1.16.x` plus `master`/`tip`; `script: ./test.sh`; `after_success` uploads to Codecov via curl/bash.
- **Dependencies:** Travis CI runtime, `golang.org/x/tools/cmd/cover`, network access for `go get` and Codecov uploader.
- **Integration role:** Upstream quality gate; in this vendored context it is mostly metadata/history and usually not executed by containerd’s own CI.
- **Risks:** Obsolete CI assumptions (`go get` workflow, Travis-specific setup, old Go versions, remote script execution via `curl | bash`).
- **Study notes:** Useful for understanding original compatibility targets and how coverage was collected (`test.sh` + aggregated profiles).

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/LICENSE`
- **Purpose:** Apache License 2.0 terms for the vendored dependency.
- **Important config/symbols:** Standard Apache-2.0 grants (copyright + patent), redistribution conditions, warranty/liability disclaimers.
- **Dependencies:** Legal compliance process (include license text/attribution when redistributing).
- **Integration role:** Governs how containerd can vendor, modify, and redistribute this package.
- **Risks:** Compliance risk if attribution/notice obligations are missed in downstream redistribution.
- **Study notes:** Check whether any `NOTICE` file exists in the broader vendored package tree when auditing license obligations.

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/Readme.md`
- **Purpose:** Functional overview and usage guide for deadlock-detecting `Mutex`/`RWMutex` drop-in replacements.
- **Important symbols/configuration:** Documents `Opts` knobs: `Disable`, `DisableLockOrderDetection`, `DeadlockTimeout`, `OnPotentialDeadlock`, `MaxMapSize`, `PrintAllCurrentGoroutines`, `LogBuf`.
- **Dependencies:** Go runtime synchronization primitives; package consumers swap imports/types from `sync` to `deadlock`.
- **Integration role:** Primary operator/developer documentation for enabling/disabling behavior and interpreting diagnostics.
- **Risks:** Detection is mutex-centric (not channel deadlocks), cross-goroutine lock-order patterns can evade detection, default callback exits process.
- **Study notes:** Sample outputs map directly to logic in `deadlock.go` + `stacktraces.go`; README clarifies intended scope and false-negative boundaries.

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/deadlock.go`
- **Purpose:** Core implementation of deadlock-aware `Mutex`/`RWMutex`, lock-order tracking, timeout-based detection, and reporting.
- **Important symbols/configuration:** Global `Opts`; wrappers `Mutex`, `RWMutex`, `rlocker`; central state `lockOrder` (`cur`, `order` maps); key functions `lock`, `checkDeadlock`, `preLock`, `postLock`, `postUnlock`, `other`.
- **Dependencies:** `sync`, `time`, `os`, `io`, `bufio`, `bytes`, and external `github.com/petermattis/goid` for goroutine IDs.
- **Integration role:** Runtime instrumentation layer replacing direct `sync` mutex usage in callers; emits diagnostics and triggers `Opts.OnPotentialDeadlock`.
- **Risks:** Global mutable state (`Opts`, `lo`) can affect process-wide behavior; default `OnPotentialDeadlock` calls `os.Exit(2)`; added goroutines/timers on lock path when timeout detection enabled; diagnostics/stack extraction can be expensive and noisy.
- **Study notes:** Lock-order detection is same-goroutine “happens-before” relation tracking; map is bounded by `MaxMapSize` via reset (trades memory for potential history loss).

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/deadlock_map.go`
- **Purpose:** Go 1.9+ build-tagged wrapper exposing `deadlock.Map` as embedded `sync.Map`.
- **Important symbols/configuration:** Build tag `// +build go1.9`; type `Map struct { sync.Map }`.
- **Dependencies:** Standard library `sync.Map` availability from Go 1.9 onward.
- **Integration role:** API parity convenience within this package namespace; no extra deadlock logic.
- **Risks:** Minimal; purely alias/wrapper behavior.
- **Study notes:** Confirms package strategy of mirroring `sync` surface area, not just mutexes.

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/stacktraces.go`
- **Purpose:** Stack capture/formatting utilities used in deadlock reports.
- **Important symbols/configuration:** `callers`, `printStack`, `stacks`, `code`; source-line cache `fileSources.lines` guarded by mutex.
- **Dependencies:** `runtime` stack APIs, filesystem reads for source snippets, user/home/cwd path shortening.
- **Integration role:** Converts raw stack PCs into readable, contextual deadlock diagnostics including source code line snippets.
- **Risks:** Reads source files at runtime (I/O overhead, possible stale/missing files yielding `???`); formatting assumes available symbol info; line offset logic (`line-1` display and `line-2` code fetch) is subtle.
- **Study notes:** Report readability features (path shortening, highlighting current lock line with `<<<<<`) explain README sample output structure.

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/test.sh`
- **Purpose:** Runs tests/benchmarks package-by-package and aggregates coverage into `coverage.txt`.
- **Important symbols/configuration:** `go test -bench=. -coverprofile=profile.out -covermode=atomic`; loop over `go list ./...`; append/remove per-package profiles.
- **Dependencies:** Go toolchain with module/package resolution; shell environment.
- **Integration role:** Invoked by `.travis.yml` as upstream CI test driver.
- **Risks:** Running `-bench=.` in CI can increase runtime variability/cost; simple concatenation of coverage profiles may include repeated mode headers depending on Go behavior/tooling expectations.
- **Study notes:** Demonstrates historical upstream test strategy; may not reflect current best-practice CI for vendored usage.

### `sources/virtualization-containers/containerd/vendor/github.com/sasha-s/go-deadlock/trylock.go`
- **Purpose:** Go 1.18+ `TryLock`/`TryRLock` support for deadlock wrappers.
- **Important symbols/configuration:** Build tag `// +build go1.18`; methods on `Mutex`/`RWMutex`; helper `trylock`.
- **Dependencies:** Go 1.18 `sync.Mutex.TryLock` / `sync.RWMutex.TryLock` / `TryRLock`.
- **Integration role:** Extends API compatibility with newer `sync` features while keeping lock-order instrumentation.
- **Risks:** `trylock` intentionally skips wait-time deadlock detection; behavior relies on `preLock` + `postLock`/`postUnlock` bookkeeping correctness on failed attempts.
- **Study notes:** Design explicitly treats try-lock as non-blocking (thus no timeout deadlock check) but still participates in lock-order graph updates.

