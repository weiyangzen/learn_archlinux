# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/cpuid_unsupported.go

Source group: `group-034014-263f2092d181`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/cpuid.go`
- **Purpose:** Defines a portable bitflag type (`CpuFeatureFlags`) and common feature flag constants.
- **Important symbols/config:** `CpuFeatureFlags`, `Has`, `Raw`, amd64 flags (`SSE4_1`, `BMI1`, `ABM`), arm64 flag (`Atomic`).
- **Dependencies:** None external in this file.
- **Integration role:** Shared base for arch-specific CPU detection files.
- **Risks/study notes:** Separate `const` blocks reset `iota`, so amd64 and arm64 flags reuse bit positions; safe when interpreted per-arch, but ambiguous if raw values are persisted cross-arch.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/cpuid_amd64.go`
- **Purpose:** Detects amd64 CPU capabilities at startup.
- **Important symbols/config:** `CpuFeatures` (package global), `loadCpuFeatureFlags`, ABM heuristic (`BMI1 && BMI2 && POPCNT`).
- **Dependencies:** `golang.org/x/sys/cpu` (`cpu.X86.*` feature probes).
- **Integration role:** Gates compiler support and feature-sensitive code paths on amd64.
- **Risks/study notes:** ABM is inferred, not directly probed; virtualized/nonstandard CPUs could report combinations that make inference imperfect.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/cpuid_arm64.go`
- **Purpose:** Detects arm64 atomic instruction support with OS-specific handling.
- **Important symbols/config:** `CpuFeatures`, `loadCpuFeatureFlags`, `runtime.GOOS` switch; unconditional atomic enable on `darwin`/`windows`.
- **Dependencies:** `runtime`, `golang.org/x/sys/cpu` (`cpu.ARM64.HasATOMICS`).
- **Integration role:** Enables/disables thread-related compiler features on arm64.
- **Risks/study notes:** Assumes OS baselines imply atomics support; if platform policy changes, logic may need updates.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/cpuid_unsupported.go`
- **Purpose:** Fallback for non-`amd64`/`arm64`.
- **Important symbols/config:** Build tag `!(amd64 || arm64)`, `const CpuFeatures = 0`.
- **Dependencies:** None.
- **Integration role:** Ensures package compiles on unsupported architectures with no detected CPU features.
- **Risks/study notes:** Feature checks always fail, so higher-level compiler support will be restricted.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/crypto.go`
- **Purpose:** Provides deterministic pseudo-random source for testing/non-crypto scenarios.
- **Important symbols/config:** Fixed `seed = 42`, `NewFakeRandSource()`.
- **Dependencies:** `math/rand`, `io`.
- **Integration role:** Supplies reproducible randomness for deterministic behavior.
- **Risks/study notes:** Not cryptographically secure; predictable by design.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/mmap_linux.go`
- **Purpose:** Linux code-segment allocation with huge-page optimization.
- **Important symbols/config:** `hugePagesConfigs`, `hugePagesConfig.match`, `init()` scans `/sys/kernel/mm/hugepages`, computes `MAP_HUGETLB` flags via `MAP_HUGE_SHIFT`, `mmapCodeSegment`.
- **Dependencies:** `os`, `sort`, `strconv`, `strings`, `math/bits`, `golang.org/x/sys/unix`.
- **Integration role:** Allocates executable candidate memory, preferring largest matching huge page size and falling back to normal anonymous private mmap.
- **Risks/study notes:** Silent fallback on parse/map failures may hide tuning issues; relies on sysfs naming conventions and kernel hugepage support.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/mmap_other.go`
- **Purpose:** Unix (non-Linux) mmap implementation without huge-page logic.
- **Important symbols/config:** Build tag `unix && !linux`, `mmapCodeSegment`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Cross-platform allocator path for BSD/macOS/etc.
- **Risks/study notes:** No huge-page attempt; behavior/perf may differ from Linux path.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/mmap_unix.go`
- **Purpose:** Shared Unix unmap and permission-change helpers.
- **Important symbols/config:** `munmapCodeSegment`, `MprotectCodeSegment` (`PROT_READ|PROT_EXEC`).
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Finalizes code memory from writable to executable and releases it later.
- **Risks/study notes:** Enforces W^X transition pattern (write then exec), which is critical for JIT safety/compliance.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/mmap_unsupported.go`
- **Purpose:** Explicit unsupported fallback for non-`unix` and non-`windows`.
- **Important symbols/config:** Build tag `!(unix || windows)`, `errUnsupported`, panic in mmap/munmap/mprotect functions.
- **Dependencies:** `fmt`, `runtime`.
- **Integration role:** Hard-fails runtime compilation path on unsupported OSes.
- **Risks/study notes:** Panics are intentional; caller must choose interpreter path.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/mmap_windows.go`
- **Purpose:** Windows memory allocation/protection for code segments.
- **Important symbols/config:** `VirtualAlloc` (`MEM_COMMIT`, `PAGE_READWRITE`), `VirtualFree` (`MEM_RELEASE`, size 0), `VirtualProtect` to `PAGE_EXECUTE_READ`, package var `old`.
- **Dependencies:** `golang.org/x/sys/windows`, `unsafe`.
- **Integration role:** Windows equivalent of mmap/mprotect/munmap used by compiler backend.
- **Risks/study notes:** Uses shared `old` variable for `VirtualProtect` output, which may be race-prone under concurrent calls.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/path.go`
- **Purpose:** Non-Windows path normalization no-op.
- **Important symbols/config:** Build tag `!windows`, `ToPosixPath(in string) string { return in }`.
- **Dependencies:** None.
- **Integration role:** Keeps call sites platform-agnostic.
- **Risks/study notes:** Assumes non-Windows inputs already use `/`.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/path_windows.go`
- **Purpose:** Windows path separator normalization to POSIX style.
- **Important symbols/config:** `ToPosixPath`, `windowsToPosixSeparator`, `strings.Map`.
- **Dependencies:** `strings`.
- **Integration role:** Normalizes paths so shared logic can use `/` consistently.
- **Risks/study notes:** Only separator conversion; does not canonicalize drive letters/UNC semantics.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/platform.go`
- **Purpose:** Central platform capability checks and mmap wrappers.
- **Important symbols/config:** `CompilerSupported`, `CompilerSupports(features)`, OS/arch switch, thread feature gate via `experimental.CoreFeaturesThreads` and `CpuFeatureArm64Atomic`, amd64 gate on `CpuFeatureAmd64SSE4_1`, `MmapCodeSegment`, `MunmapCodeSegment`.
- **Dependencies:** `runtime`, `github.com/tetratelabs/wazero/api`, `github.com/tetratelabs/wazero/experimental`, plus platform-specific mmap/cpuid files.
- **Integration role:** Main admission control for compiled execution and safe memory mapping API.
- **Risks/study notes:** Strict feature gating may disable compiler on borderline platforms; zero-length mmap/munmap intentionally panic as internal bug guards.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/time.go`
- **Purpose:** Real and fake time primitives for runtime/sys integration.
- **Important symbols/config:** `FakeEpochNanos`, `NewFakeWalltime`, `NewFakeNanotime` (both +1ms per call via `atomic.AddInt64`), `FakeNanosleep`, `FakeOsyield`, `Walltime`, `nanoBase`, `nanotimePortable`, `Nanotime`, `Nanosleep`.
- **Dependencies:** `time`, `sync/atomic`, `github.com/tetratelabs/wazero/sys`.
- **Integration role:** Provides deterministic test clocks and production wall/nano time implementations.
- **Risks/study notes:** Fake clocks are deterministic but unrealistic; portable nanotime fallback is slower than runtime intrinsic.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/time_notwindows.go`
- **Purpose:** Non-Windows high-performance nanotime binding.
- **Important symbols/config:** Build tag `!windows`, `//go:linkname nanotime runtime.nanotime`.
- **Dependencies:** `unsafe` import for linkname directive.
- **Integration role:** Supplies fast monotonic nanosecond clock for `Nanotime()`.
- **Risks/study notes:** Relies on unexported runtime symbol; potentially brittle across Go runtime/toolchain changes.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/platform/time_windows.go`
- **Purpose:** Windows-specific high-precision nanotime via Query Performance Counter.
- **Important symbols/config:** Lazy-loaded `kernel32` procs, `qpcfreq` init via `QueryPerformanceFrequency`, `nanotime()` uses `bits.Mul64/Div64` to scale counter to nanoseconds.
- **Dependencies:** `syscall`, `unsafe`, `math/bits`, `time`.
- **Integration role:** Replaces lower-precision default clock path on Windows.
- **Risks/study notes:** Return values from QPC/QPF calls are ignored; if frequency acquisition fails, division behavior depends on `qpcfreq` validity.

