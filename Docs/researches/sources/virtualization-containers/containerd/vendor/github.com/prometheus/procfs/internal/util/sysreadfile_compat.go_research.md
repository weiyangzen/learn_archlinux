# Research: sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/internal/util/sysreadfile_compat.go

Source group: `group-028971-e2cfc0445f66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/internal/util/parse.go`

- **Purpose**
  - Central numeric/bool parsing helpers for procfs/sysfs-style text values and small file reads.
- **Important symbols/configuration**
  - `ParseUint32s`, `ParseUint64s`: parse decimal string slices into typed numeric slices.
  - `ParsePInt64s`, `ParseHexUint64s`: parse into pointer slices (`[]*int64`, `[]*uint64`).
  - `ReadUintFromFile`, `ReadIntFromFile`: `os.ReadFile` + `TrimSpace` + base-10 parse.
  - `ReadHexFromFile`: requires `0x` prefix, then base-16 parse; returns explicit format error if missing prefix.
  - `ParseBool`: only accepts `"enabled"`/`"disabled"`, otherwise `nil`.
- **Dependencies**
  - Standard library: `os`, `strconv`, `strings`, `errors`.
- **Integration role**
  - Shared conversion layer used by higher-level procfs collectors to normalize kernel-exposed string data into Go types.
- **Risks**
  - Pointer-returning slice functions allocate per-iteration locals and return their addresses; valid in Go, but pointer-heavy API may increase heap pressure.
  - Strict boolean vocabulary may silently map unknown states to `nil` if caller forgets nil-check.
  - `ReadHexFromFile` enforces lowercase `0x` prefix only via `HasPrefix`; uppercase `0X` would fail.
- **Study notes**
  - Parsing bases are explicit except in `ValueParser` (separate file), so semantics differ between helper families.
  - File-read helpers assume full-file read is acceptable; no size guard here.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/internal/util/readfile.go`

- **Purpose**
  - Safe-ish whole-file read for `/proc` and `/sys` where `stat` sizes are unreliable.
- **Important symbols/configuration**
  - `ReadFileNoStat(filename string) ([]byte, error)`.
  - Uses `io.LimitReader` with `maxBufferSize = 1024 * 1024` (1 MiB).
- **Dependencies**
  - `os.Open`, `io.LimitReader`, `io.ReadAll`.
- **Integration role**
  - Replaces `os.ReadFile` behavior for pseudo-filesystems to avoid bad size metadata issues.
- **Risks**
  - Silent truncation behavior for files >1 MiB (function comment warns scanner should be used instead).
  - Caller may assume complete file read unless they understand limit policy.
- **Study notes**
  - Explicitly addresses procfs/sysfs quirks; this is reliability infrastructure, not just convenience.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/internal/util/sysreadfile.go`

- **Purpose**
  - Fast, bounded, syscall-level read path to avoid `os.ReadFile` polling issues (notably EAGAIN from some hwmon drivers).
- **Important symbols/configuration**
  - Build tags: `(linux || darwin) && !appengine`.
  - `SysReadFile(file string) (string, error)`: `syscall.Read` into fixed `128`-byte buffer, returns trimmed string.
  - `SysReadUintFromFile`, `SysReadIntFromFile`: parse decimal via `SysReadFile`.
- **Dependencies**
  - `os`, `syscall`, `bytes`, `strconv`, `strings`.
- **Integration role**
  - Specialized low-level read for flaky kernel/driver endpoints where normal higher-level reads can hang/poll indefinitely.
- **Risks**
  - Hard 128-byte cap can truncate unexpectedly for longer values/content.
  - Uses `syscall` package directly (low-level, platform-sensitive).
  - Behavior differs from `ReadFileNoStat`/`os.ReadFile`; callers must choose appropriately.
- **Study notes**
  - This is a targeted operational workaround driven by real node_exporter incident history (linked in comment).

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/internal/util/sysreadfile_compat.go`

- **Purpose**
  - Compatibility stub where syscall-based read path is unavailable/suppressed.
- **Important symbols/configuration**
  - Build tags: `(linux && appengine) || (!linux && !darwin)`.
  - `SysReadFile` returns `"not supported on this platform"` error.
- **Dependencies**
  - `fmt` only.
- **Integration role**
  - Preserves API surface across platforms while forcing explicit failure when unsupported.
- **Risks**
  - Runtime failures if callers assume `SysReadFile` is universally available and don’t handle error/fallback.
- **Study notes**
  - Tag split with `sysreadfile.go` provides compile-time selection and consistent function signature.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/prometheus/procfs/internal/util/valueparser.go`

- **Purpose**
  - Small stateful parser object for parsing one string into multiple numeric forms while accumulating first error.
- **Important symbols/configuration**
  - `ValueParser{v, err}` with constructor `NewValueParser`.
  - Methods: `Int()`, `PInt64()`, internal `int64()`, `PUInt64()`, `Err()`.
  - Uses `base = 0` in parse calls, so prefixes (`0x`, etc.) auto-select numeric base.
  - Error-latching behavior: once `vp.err` is set, later parse methods return zero/nil.
- **Dependencies**
  - `strconv`.
- **Integration role**
  - Reduces repetitive parse+error boilerplate in higher-level procfs record parsers.
- **Risks**
  - `Int()` downcasts `int64` to platform `int`; possible overflow on 32-bit targets.
  - Stateful error model requires disciplined `Err()` check; skipped checks can mask parse failures.
  - `PInt64`/`PUInt64` return pointers to locals (safe escape), but introduces allocation overhead.
- **Study notes**
  - Semantics differ from fixed-base helpers in `parse.go`; here base inference allows broader numeric input formats.
  - TODO comment indicates maintainers consider current `util` placement architectural debt.

