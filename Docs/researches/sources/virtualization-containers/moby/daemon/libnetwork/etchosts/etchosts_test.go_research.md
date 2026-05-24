# Research: sources/virtualization-containers/moby/daemon/libnetwork/etchosts/etchosts_test.go

Source group: `group-032547-5722aadb76fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/etchosts/etchosts.go`

**Purpose**
Manages `/etc/hosts`-style files for libnetwork: create baseline content, append records, delete exact records, and update IPs for matching hostnames.

**Important symbols / configuration**
- `type Record { Hosts string; IP netip.Addr }`: canonical host entry.
- `Record.WriteTo(io.Writer)`: serializes as `IP<TAB>Hosts\n`.
- `defaultContentIPv4` / `defaultContentIPv6`: built-in localhost entries.
- `Build(path, extraContent)`: writes default IPv4+IPv6+extras (overwrite file).
- `BuildNoIPv6(path, extraContent)`: strips IPv6 extras and writes IPv4-only baseline.
- `Add(path, recs)`: append-only write.
- `Delete(path, recs)`: removes lines only when both parsed IP and full `Hosts` suffix match.
- `Update(path, IP, hostname)`: regex-based in-place IP replacement.
- `pathMap` + `pathMutex` + `pathLock(path)`: per-path mutexing for concurrent writers.
- `Drop(path)`: removes lock entry from cache.

**Dependencies**
- Standard library only in production code: `bufio`, `bytes`, `fmt`, `io`, `net/netip`, `os`, `regexp`, `strings`, `sync`.

**Integration role**
This package is the low-level hostfile mutator used by daemon networking code. It provides deterministic formatting and per-file synchronization to prevent concurrent corruption during container/network lifecycle operations.

**Risks / edge cases**
- `pathMap` can grow for many unique paths unless callers use `Drop`; potential long-lived daemon memory growth.
- `Delete` requires exact `"\t"+Hosts` suffix and exact IP parse match; user-edited formatting/order/extra spaces can prevent deletion.
- `Update` uses regex text replacement, not parse/AST logic; behavior depends on line shape and matching pattern `(\S*)(\t<hostname>)(\s|\.)`.
- `Add` opens with `O_APPEND|O_WRONLY`; fails if file does not exist (caller must build/create first).
- Full-file rewrite in `Build/Delete/Update` is non-atomic w.r.t. crashes (no temp+rename pattern).

**Study notes**
- Concurrency design is file-path scoped, not global file-locking at OS level.
- Format normalization is strict: tab-separated output from `WriteTo` is assumed by delete/update logic.
- `BuildNoIPv6` is a functional filter, useful for daemon modes/nodes without IPv6 support.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/etchosts/etchosts_test.go`

**Purpose**
Validates correctness, regression safety, and concurrency behavior of hostfile operations.

**Important symbols / coverage**
- `TestBuildDefault`: checks deterministic ordering/content across repeated builds.
- `TestBuildNoIPv6`: verifies IPv6 extras are dropped.
- `TestUpdate`: ensures target hostname IP replacement works.
- `TestUpdateIgnoresPrefixedHostname` + `TestDeleteIgnoresPrefixedHostname`: regression for hostname-prefix bug (`prefix` should not touch `prefixAndMore`), referencing issue `#603`.
- `TestAdd*`, `TestDelete*`: empty input, newline file, multi-delete behavior.
- `TestConcurrentWrites`: uses `errgroup` with repeated `Add/Delete` loops to validate path lock behavior.
- `BenchmarkDelete`: perf path for large delete sets.

**Dependencies**
- Test libs: `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`, `golang.org/x/sync/errgroup`.
- Standard temp-file and filesystem utilities.

**Integration role**
Acts as executable specification for exact text behavior and race-safe semantics expected by higher-level networking code.

**Risks / gaps**
- Tests focus on single-process concurrency; no cross-process locking validation.
- No explicit test for `Drop(path)` lifecycle.
- Benchmark helper appears odd: `toDelete = append(records, record)` (likely unintended slice source), so benchmark shape may not reflect intended delete workload.
- Limited validation of unusual whitespace/comment formatting for `Delete`/`Update`.

**Study notes**
- Prefix-regression tests are key for understanding regex/suffix matching guarantees.
- Concurrency test confirms package-level path mutex strategy, not kernel file lock semantics.
- Expected strings in tests define the canonical hostfile formatting contract.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/etchosts/fuzz_test.go`

**Purpose**
Fuzzes `Add` with arbitrary file contents and generated `Record` data to catch panics/crashes on malformed inputs.

**Important symbols / behavior**
- `FuzzAdd`: consumes bytes via `github.com/AdaLogics/go-fuzz-headers`.
- Randomizes:
  - initial file bytes,
  - record count (`noOfRecords % 40`),
  - generated `Record` structs.
- Writes a temp file, then calls `_ = Add(testFile, recs)` ignoring returned error.

**Dependencies**
- `go-fuzz-headers` for structured fuzz input generation.
- Standard temp directory/file APIs.

**Integration role**
Hardens append path against malformed inputs and weird file states, complementing deterministic unit tests.

**Risks / gaps**
- Only fuzzes `Add`; `Delete` and `Update` parsing/regex paths are not fuzz-covered here.
- Error is intentionally ignored, so oracle is panic/crash resistance rather than semantic correctness.

**Study notes**
- Good example of robustness-first fuzzing: accepts operational errors, asserts process stability.
- Extending fuzzing to `Delete`/`Update` could uncover parser/regex edge cases in hostile hostfile content.

