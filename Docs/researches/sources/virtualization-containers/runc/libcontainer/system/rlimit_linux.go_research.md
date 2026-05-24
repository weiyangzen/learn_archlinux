# Research: sources/virtualization-containers/runc/libcontainer/system/rlimit_linux.go

Source group: `group-037048-998c9c24ad44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/libcontainer/system/doc.go`
- **Purpose:** Declares `system` package scope as Linux system-operation wrappers for `libcontainer`.
- **Important symbols/config:** Package doc only; no runtime behavior.
- **Dependencies:** None in file.
- **Integration role:** Entry-point documentation for helpers implemented in sibling files (`linux.go`, `proc.go`, `rlimit_linux.go`).
- **Risks:** Low; stale docs are the only realistic risk.
- **Study notes:** Use this as the semantic contract anchor: package is intentionally thin wrappers around kernel/syscall behavior.

### `sources/virtualization-containers/runc/libcontainer/system/linux.go`
- **Purpose:** Linux-only syscall utilities for process attributes, terminal handling, memfd executable creation, optimized copying, and personality/pty operations.
- **Important symbols/config:**
  - `ParentDeathSignal` with `Set/Restore` and `Get/SetParentDeathSignal` (`PR_SET/GET_PDEATHSIG`).
  - `SetKeepCaps` / `ClearKeepCaps` (`PR_SET_KEEPCAPS`).
  - `SetSubreaper` / `GetSubreaper` (`PR_SET/GET_CHILD_SUBREAPER`).
  - `ExecutableMemfd(comment, flags)` tries `MFD_EXEC`, retries on `EINVAL`, logs on `EACCES`.
  - `Copy(dst, src)` prefers `sendfile` for `*os.File` pairs with fallback to `io.Copy`.
  - `SetLinuxPersonality` via raw `SYS_PERSONALITY`.
  - `GetPtyPeer` uses `TIOCGPTPEER`, forcing `O_NOCTTY|O_CLOEXEC`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `io`, `unsafe`, `fmt`, and `logrus`.
- **Integration role:** Core low-level substrate likely reused during container init/stage setup to control process lifecycle and security-sensitive fd behavior.
- **Risks:**
  - Kernel-version and sysctl-dependent memfd semantics (`vm.memfd_noexec` edge cases).
  - `Copy` partial-sendfile path intentionally errors to avoid silent corruption; callers must handle.
  - `unsafe` pointer usage in prctl getters requires ABI assumptions.
- **Study notes:** This file encodes many “policy via syscall details” decisions; trace callers when reviewing container security posture.

### `sources/virtualization-containers/runc/libcontainer/system/proc.go`
- **Purpose:** Reads/parses `/proc/[pid]/stat` into a compact `Stat_t` (name, state, start time).
- **Important symbols/config:**
  - `State` rune enum and `String()` mapping for Linux process states.
  - `Stat_t` struct with `Name`, `State`, `StartTime`.
  - `Stat(pid)` opens via `pathrs.ProcPidOpen(pid, "stat", os.O_RDONLY)` then `parseStat`.
  - `parseStat` robustly handles command names containing spaces/parentheses by first `(` and last `)`, then field-position logic for start time.
- **Dependencies:** `pathrs` internal package, plus `io`, `os`, `strings`, `strconv`, `fmt`.
- **Integration role:** Provides stable process identity/state metadata, likely for pid reuse checks and lifecycle synchronization.
- **Risks:**
  - Parser depends on Linux `/proc` field ordering assumptions.
  - Races with process exit are expected in procfs access paths.
  - Minimal validation beyond required fields; malformed inputs return explicit errors.
- **Study notes:** Start time (`field 22`) is usually the anti-pid-reuse anchor; verify downstream code uses it as such.

### `sources/virtualization-containers/runc/libcontainer/system/proc_test.go`
- **Purpose:** Validates correctness and resilience of `parseStat`, and benchmarks synthetic + real `/proc` parsing.
- **Important symbols/config:**
  - `procdata` fixtures include tricky names (`spaces`, nested parentheses, empty name) and minimal viable input.
  - `TestParseStat` checks expected struct equality.
  - `TestParseStatBadInput` covers malformed bracket placement, short lines, missing trailing space after start time, negative start time.
  - `BenchmarkParseStat` and `BenchmarkParseRealStat` measure parser and end-to-end proc scanning.
- **Dependencies:** `testing`, `reflect`, `os`, `strconv`, `math/bits`, `errors`.
- **Integration role:** Safety net preventing parser regressions on edge-case `/proc` formats.
- **Risks:**
  - Real benchmark can be noisy/environment-dependent.
  - Error assertions are coarse (expects any error, not specific class/message).
- **Study notes:** Fixture design reveals exact parser invariants; use these when modifying field-skip logic.

### `sources/virtualization-containers/runc/libcontainer/system/rlimit_linux.go`
- **Purpose:** Clears Go runtime’s cached `RLIMIT_NOFILE` state by calling `syscall.Setrlimit`.
- **Important symbols/config:**
  - `ClearRlimitNofileCache(lim *syscall.Rlimit)`.
  - Comment references Go change `go.dev/cl/588076`; function intentionally ignores return values.
- **Dependencies:** `syscall`.
- **Integration role:** Coordination shim between runtime cache behavior and external limit-setting path (notably `unix.Prlimit` elsewhere).
- **Risks:**
  - Relies on Go runtime implementation details and specific upstream behavior.
  - Ignoring return values is intentional but could mask unexpected platform anomalies.
- **Study notes:** Treat this as compatibility glue; revisit when upgrading Go toolchain or changing rlimit management flow.

