# Research: sources/virtualization-containers/moby/daemon/internal/platform/platform_linux_test.go

Source group: `group-032480-1fd2c816eb61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/platform/platform.go`

- **Purpose**
  - Defines cross-platform entry points:
    - `Architecture() string`: cached runtime machine architecture.
    - `PossibleCPU() []int`: host “possible CPU set” with fallback.

- **Important symbols / behavior**
  - `arch` + `onceArch sync.Once`: one-time architecture detection.
  - `Architecture()` calls OS-specific `runtimeArchitecture()` once; logs on error and returns cached `arch` (possibly empty string).
  - `PossibleCPU()` delegates to OS-specific `possibleCPUs()`.
  - Fallback builds `0..runtime.NumCPU()` **inclusive** (`<=`), which yields `NumCPU()+1` entries (likely off-by-one vs intended CPU IDs `0..NumCPU()-1`).

- **Dependencies**
  - Stdlib: `context`, `runtime`, `sync`.
  - External: `github.com/containerd/log`.

- **Integration role**
  - Shared abstraction layer used by daemon internals to avoid directly coupling callers to Linux/Windows platform APIs.

- **Risks**
  - `Architecture()` caches failure permanently due to `sync.Once`; no retry path.
  - Error path only logs (with `context.TODO()`), caller cannot detect failure.
  - Fallback CPU list likely includes one invalid index.

- **Study notes**
  - Verify whether fallback should use `< ncpu`.
  - Find call sites that assume non-empty architecture and valid CPU IDs.

---

### `sources/virtualization-containers/moby/daemon/internal/platform/platform_linux.go`

- **Purpose**
  - Linux implementations for architecture discovery and possible CPU parsing.

- **Important symbols / behavior**
  - `possibleCPUs = sync.OnceValue(func() []int { ... })`: lazily reads `/sys/devices/system/cpu/possible` once.
  - `parsePossibleCPUs(content string) []int`:
    - Supports entries like `"0"`, `"0-3"`, `"0-2,4,6-7"`.
    - Returns `nil` on any parse error.
    - Expands ranges inclusively.
  - `runtimeArchitecture()` uses `unix.Uname` and `utsname.Machine`.

- **Dependencies**
  - Stdlib: `os`, `strconv`, `strings`, `sync`.
  - External: `golang.org/x/sys/unix`.

- **Integration role**
  - Supplies Linux-specific implementations consumed by generic wrappers in `platform.go`.

- **Risks**
  - Any malformed segment invalidates entire CPU set (no partial tolerance).
  - Empty content returns `nil`, pushing callers to fallback behavior.
  - Reads sysfs once; runtime CPU topology changes are not reflected after first call.

- **Study notes**
  - Check whether strict “all-or-nothing” parse failure is desired.
  - Confirm `sync.OnceValue` minimum Go version expectations in this repo.

---

### `sources/virtualization-containers/moby/daemon/internal/platform/platform_linux_test.go`

- **Purpose**
  - Unit tests for `parsePossibleCPUs`.

- **Important symbols / coverage**
  - Table-driven `TestParsePossibleCPUs` cases:
    - Continuous range, non-continuous mixed list, single CPU.
    - Empty input, invalid token, malformed range -> expect `nil`.
  - Uses `gotest.tools/v3/assert` and `cmp.DeepEqual`.

- **Dependencies**
  - `testing`, `gotest.tools/v3`.

- **Integration role**
  - Locks parser semantics, especially strict failure behavior.

- **Risks / gaps**
  - No tests for whitespace handling (parser itself doesn’t trim; caller does).
  - No tests for descending ranges (`"3-1"`), duplicates, very large values, negative numbers.
  - No test covering fallback logic in `platform.go`.

- **Study notes**
  - Add focused tests for boundary/range anomalies and parser input normalization assumptions.

---

### `sources/virtualization-containers/moby/daemon/internal/platform/platform_windows.go`

- **Purpose**
  - Windows implementations for runtime architecture and processor count; CPU-set discovery stubbed.

- **Important symbols / behavior**
  - Dynamically loads `kernel32.dll` and `GetSystemInfo`.
  - `systeminfo` struct mirrors Win32 `SYSTEM_INFO`.
  - Architecture constants map Windows codes to strings:
    - `x86_64`, `i686`, `arm`, `arm64`.
  - `runtimeArchitecture()` uses `GetSystemInfo`, returns error on unknown code.
  - `NumProcs()` returns `dwNumberOfProcessors`.
  - `possibleCPUs()` currently unimplemented (`nil`), forcing generic fallback.

- **Dependencies**
  - Stdlib: `fmt`, `syscall`, `unsafe`.
  - External: `golang.org/x/sys/windows`.

- **Integration role**
  - Platform backend for Windows in the same abstraction used by `platform.go`.

- **Risks**
  - Known TODO: `GetSystemInfo` may be inaccurate under WOW64; should use `GetNativeSystemInfo`.
  - Unimplemented `possibleCPUs()` means Windows always uses fallback path (and inherits fallback off-by-one risk).
  - Low-level syscall usage has ABI fragility if struct mapping drifts.

- **Study notes**
  - Prioritize switching to `GetNativeSystemInfo`.
  - Consider implementing Windows CPU-set enumeration to match Linux semantics.

