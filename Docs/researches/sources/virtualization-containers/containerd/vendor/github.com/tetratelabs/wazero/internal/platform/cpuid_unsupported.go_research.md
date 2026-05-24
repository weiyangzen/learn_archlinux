# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/platform/cpuid_unsupported.go

Source group: `group-029009-edd121336394`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../platform/cpuid.go`
- **Purpose:** Defines a compact, cross-file CPU feature flag type (`CpuFeatureFlags`) and common helpers.
- **Important symbols/config:**  
  - `CpuFeatureAmd64SSE4_1`, `CpuFeatureAmd64BMI1`, `CpuFeatureAmd64ABM`  
  - `CpuFeatureArm64Atomic`  
  - Methods: `Has(...)`, `Raw()`.
- **Dependencies:** None beyond language primitives.
- **Integration role:** Base contract used by arch-specific loaders (`cpuid_amd64.go`, `cpuid_arm64.go`) and feature gating in `platform.go`.
- **Risks:** Flag-space is shared by architecture-specific constants; future additions must avoid semantic overlap mistakes.
- **Study notes:** `Has` is bitmask-based; callers should treat flags as capability hints, not strict ISA completeness.

## FILE: `.../platform/cpuid_amd64.go`
- **Purpose:** Populates `CpuFeatures` for amd64 using `x/sys/cpu`.
- **Important symbols/config:**  
  - Global `CpuFeatures` initialized at package load.  
  - `loadCpuFeatureFlags()` sets SSE4.1, BMI1, and inferred ABM.
- **Dependencies:** `golang.org/x/sys/cpu` (`cpu.X86.*` fields).
- **Integration role:** Enables compiler support checks (`CompilerSupports`) to reject unsupported x86 CPUs.
- **Risks:** ABM is inferred (`BMI1 && BMI2 && POPCNT`) because `x/sys/cpu` lacks explicit ABM/LZCNT flag; possible false negatives/positives on edge CPUs.
- **Study notes:** Capability detection happens once at init, so no runtime recomputation overhead.

## FILE: `.../platform/cpuid_arm64.go`
- **Purpose:** Populates arm64 CPU atomic capability with OS-specific handling.
- **Important symbols/config:**  
  - For `darwin`/`windows`, unconditionally sets `CpuFeatureArm64Atomic`.  
  - Else uses `cpu.ARM64.HasATOMICS`.
- **Dependencies:** `runtime.GOOS`, `golang.org/x/sys/cpu`.
- **Integration role:** Threading feature gate in `CompilerSupports(features)` depends on this flag.
- **Risks:** OS-based assumption may age poorly if platform requirements change; relies on policy docs rather than direct register read on some OSes.
- **Study notes:** Explicitly compensates for userland register access limitations.

## FILE: `.../platform/cpuid_unsupported.go`
- **Purpose:** Fallback for non-`amd64`/`arm64` builds.
- **Important symbols/config:** `const CpuFeatures CpuFeatureFlags = 0`.
- **Dependencies:** Build tag only.
- **Integration role:** Forces feature checks to fail cleanly on unsupported architectures.
- **Risks:** None significant; intentionally conservative.
- **Study notes:** Keeps cross-file references compiling without per-arch guards elsewhere.

## FILE: `.../platform/crypto.go`
- **Purpose:** Provides deterministic pseudo-random source for tests/reproducibility.
- **Important symbols/config:** `seed = 42`, `NewFakeRandSource() io.Reader`.
- **Dependencies:** `math/rand`, `io`.
- **Integration role:** Used where deterministic random bytes are preferable to cryptographic randomness.
- **Risks:** Not secure randomness; misuse in production security paths would be a bug.
- **Study notes:** Returns `*rand.Rand` as `io.Reader`, giving repeatable byte stream.

## FILE: `.../platform/mmap_linux.go`
- **Purpose:** Linux executable-memory allocation with hugepage preference.
- **Important symbols/config:**  
  - Global `hugePagesConfigs []hugePagesConfig` initialized from `/sys/kernel/mm/hugepages/`.  
  - `match(size)` requires allocation size aligned to hugepage size.  
  - `mmapCodeSegment(size)` tries hugepage flags first, then normal anonymous private mapping.
- **Dependencies:** `os`, `strings`, `strconv`, `math/bits`, `sort`, `golang.org/x/sys/unix`.
- **Integration role:** Backend for `MmapCodeSegment` used by JIT/compiler memory provisioning.
- **Risks:**  
  - Silent fallback may hide hugepage misconfiguration.  
  - `int` conversion of page sizes could overflow on unusual 32-bit targets.  
  - Hugepage match policy is strict alignment, so many sizes won’t use hugepages.
- **Study notes:** Sorts configs descending, preferring larger hugepages first.

## FILE: `.../platform/mmap_other.go`
- **Purpose:** Non-Linux Unix mmap implementation without hugepage logic.
- **Important symbols/config:** `mmapCodeSegment(size)` with `PROT_READ|PROT_WRITE`, `MAP_ANON|MAP_PRIVATE`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Simplified Unix path for executable-region staging before `MprotectCodeSegment`.
- **Risks:** No hugepage optimization; otherwise straightforward.
- **Study notes:** Separated by build tags to keep Linux-specific complexity isolated.

## FILE: `.../platform/mmap_unix.go`
- **Purpose:** Unix common primitives for unmap and RX permission flip.
- **Important symbols/config:** `munmapCodeSegment`, `MprotectCodeSegment` (`PROT_READ|PROT_EXEC`).
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Completes W^X workflow: allocate RW, write code, then set RX.
- **Risks:** Caller must avoid writing after RX transition; no local enforcement.
- **Study notes:** Build-tagged `unix`, shared by Linux and other Unix mmap allocators.

## FILE: `.../platform/mmap_unsupported.go`
- **Purpose:** Hard fail path for non-Unix/non-Windows.
- **Important symbols/config:** `errUnsupported`, functions panic with message recommending interpreter mode.
- **Dependencies:** `fmt`, `runtime`.
- **Integration role:** Makes unsupported platforms fail loudly and early.
- **Risks:** Panics (not returned errors) if these paths are invoked.
- **Study notes:** Error includes `GOOS` for diagnostics.

## FILE: `.../platform/mmap_windows.go`
- **Purpose:** Windows virtual memory allocation/protection for code segments.
- **Important symbols/config:**  
  - `VirtualAlloc(..., MEM_COMMIT, PAGE_READWRITE)`  
  - `VirtualProtect(..., PAGE_EXECUTE_READ, &old)`  
  - `VirtualFree(..., MEM_RELEASE)` in `munmapCodeSegment`.
- **Dependencies:** `golang.org/x/sys/windows`, `unsafe`.
- **Integration role:** Windows equivalent of RW allocate -> RX protect -> release lifecycle.
- **Risks:**  
  - Uses `&code[0]` / `&b[0]`; zero-length slices would panic (guarded by public wrappers).  
  - Package-global `old` protection variable can race under concurrent `MprotectCodeSegment` calls.
- **Study notes:** `VirtualFree` requires size `0` with `MEM_RELEASE`, correctly handled.

## FILE: `.../platform/path.go`
- **Purpose:** Non-Windows no-op path normalization.
- **Important symbols/config:** `ToPosixPath(in string) string { return in }`.
- **Dependencies:** None.
- **Integration role:** Keeps callsites portable while only transforming on Windows.
- **Risks:** None.
- **Study notes:** Build tag ensures minimal overhead where separators already POSIX-style.

## FILE: `.../platform/path_windows.go`
- **Purpose:** Converts Windows path separators to POSIX-style slashes.
- **Important symbols/config:** `ToPosixPath`, helper `windowsToPosixSeparator`.
- **Dependencies:** `strings.Map`.
- **Integration role:** Normalizes path handling for cross-platform logic expecting `/`.
- **Risks:** Only separator substitution; does not canonicalize drive letters, UNC semantics, or casing.
- **Study notes:** `strings.Map` allocates only if replacements occur.

## FILE: `.../platform/platform.go`
- **Purpose:** Central platform capability gates and exported mmap wrappers.
- **Important symbols/config:**  
  - `CompilerSupported()`, `CompilerSupports(features api.CoreFeatures)`  
  - OS/arch matrix with SSE4.1 requirement on amd64 and atomic requirement for arm64 threads.  
  - `MmapCodeSegment`, `MunmapCodeSegment` enforce non-zero lengths.
- **Dependencies:** `runtime`, wazero `api`, wazero `experimental`, local `CpuFeatures`.
- **Integration role:** Entry point used by compiler/JIT decision logic and executable memory lifecycle.
- **Risks:** Capability policy is tightly coupled to runtime/ISA assumptions; future OS/feature shifts require updates.
- **Study notes:** Thread support on arm64 is conditionally gated by `experimental.CoreFeaturesThreads`.

## FILE: `.../platform/time.go`
- **Purpose:** Real and fake time primitives implementing wazero `sys` interfaces.
- **Important symbols/config:**  
  - Fake constants: `FakeEpochNanos`.  
  - `NewFakeWalltime`, `NewFakeNanotime` (atomic +1ms per call).  
  - `FakeNanosleep`, `FakeOsyield` no-ops.  
  - Real: `Walltime`, `Nanotime`, `Nanosleep`.
- **Dependencies:** `time`, `sync/atomic`, `github.com/tetratelabs/wazero/sys`.
- **Integration role:** Provides deterministic timing for tests and production time sources for runtime behavior.
- **Risks:** Fake clocks advance per read, not real elapsed time; can mask timing-sensitive bugs.
- **Study notes:** `Nanotime()` dispatches to platform-specific `nanotime()` symbol.

## FILE: `.../platform/time_notwindows.go`
- **Purpose:** Non-Windows high-performance nanotime binding.
- **Important symbols/config:** `//go:linkname nanotime runtime.nanotime`.
- **Dependencies:** `unsafe` import for linkname directive, Go runtime symbol stability.
- **Integration role:** Fast monotonic nanoseconds backend for `time.go`.
- **Risks:** `go:linkname` is fragile across runtime/toolchain changes and bypasses normal API guarantees.
- **Study notes:** Chosen for speed versus `time.Since` fallback approach.

## FILE: `.../platform/time_windows.go`
- **Purpose:** Windows-specific high-precision monotonic nanotime via QPC.
- **Important symbols/config:**  
  - Lazy DLL proc lookups for `QueryPerformanceCounter/Frequency`.  
  - Global `qpcfreq` initialized in `init()`.  
  - `nanotime()` computes `counter * 1s / qpcfreq` with 128-bit math (`bits.Mul64/Div64`).
- **Dependencies:** `syscall`, `unsafe`, `math/bits`, `time`.
- **Integration role:** Avoids lower precision of default Windows time paths; backs `Nanotime()`.
- **Risks:** No explicit error handling for API call failures; `qpcfreq==0` would break division (unlikely but unchecked).
- **Study notes:** Commentary ties design to known Go/Windows precision limitations and runtime implementation details.

