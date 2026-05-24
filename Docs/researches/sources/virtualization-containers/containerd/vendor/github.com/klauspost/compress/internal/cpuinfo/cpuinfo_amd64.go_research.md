# Research: sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go

Source group: `group-028904-fb6677782c55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo.go`

- **Purpose**
  - Defines the public surface of this internal package for querying x86 BMI capabilities at runtime.
  - Provides a test hook to force-disable BMI2.

- **Important symbols/config**
  - `HasBMI1()`, `HasBMI2()`: read cached feature flags.
  - `HasBMI()`: convenience check requiring both BMI1 and BMI2.
  - `DisableBMI2() func()`: temporarily sets `hasBMI2=false`, returns restore closure.
  - Package globals: `hasBMI1`, `hasBMI2` (initialized elsewhere).

- **Dependencies**
  - Depends on architecture-specific init code (same package) to populate globals.
  - No external imports; pure internal state accessors.

- **Integration role**
  - Acts as feature gate for higher-level compression code paths that may use BMI-dependent asm/algorithms.
  - Keeps call sites simple (`if cpuinfo.HasBMI2() { ... }` style usage).

- **Risks**
  - `DisableBMI2` mutates global state without synchronization; unsafe if used concurrently in tests.
  - Globals are writable inside package, so accidental mutation could affect process-wide behavior.

- **Study notes**
  - This file is API + state holder; real detection logic is platform-specific.
  - Test override pattern is intentional but should be scoped tightly with `defer restore()`.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go`

- **Purpose**
  - amd64-specific bridge that initializes BMI flags via assembly CPUID probing.

- **Important symbols/config**
  - Build tags: `amd64 && !appengine && !noasm && gc`:
    - only for amd64,
    - disabled on App Engine,
    - disabled when `noasm` tag is set,
    - requires standard Go compiler backend (`gc`).
  - `func x86extensions() (bmi1, bmi2 bool)` declared with `//go:noescape`.
  - `init()` assigns `hasBMI1, hasBMI2 = x86extensions()`.

- **Dependencies**
  - Requires companion assembly implementation (`cpuinfo_amd64.s`).
  - Relies on Go init-time execution ordering within package.

- **Integration role**
  - Performs one-time startup detection so runtime checks are just cheap boolean reads.

- **Risks**
  - If build tags exclude this file, behavior depends on alternate files in package (must exist for those configs).
  - Assembly/ABI mismatch would break detection path.

- **Study notes**
  - `noescape` hints no heap pointers escape through asm boundary; performance/GC metadata detail.
  - Initialization is eager (package load), not lazy.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.s`

- **Purpose**
  - Low-level CPUID probe to detect BMI1/BMI2 support on x86_64 CPUs.

- **Important symbols/config**
  - Build constraints mirror non-AppEngine, `gc`, and asm-enabled setup.
  - `TEXT ·x86extensions(SB), NOSPLIT, $0`: no stack growth, tiny leaf routine.
  - Detection flow:
    1. `CPUID` with `EAX=0` to get max supported leaf.
    2. Require leaf `>= 7`; otherwise unsupported.
    3. `CPUID(EAX=7, ECX=0)`, inspect `EBX` bits:
       - bit 3 => BMI1
       - bit 8 => BMI2
    4. Store two bool return bytes on frame (`bmi1`, `bmi2`).

- **Dependencies**
  - CPU `CPUID` instruction semantics (Intel/AMD spec leaf 7 subleaf 0).
  - Go assembler calling convention for returning bools via frame slots.

- **Integration role**
  - Source of truth for amd64 feature flags consumed by `init()` in Go wrapper.

- **Risks**
  - Architecture/compiler-specific assembly is brittle across ABI/toolchain changes.
  - Assumes CPUID availability and expected bit layout; valid for modern x86 but inherently low-level.
  - Incorrect bit handling would silently mis-gate optimized code paths.

- **Study notes**
  - The `unsupported` path explicitly zeros both flags, giving safe fallback.
  - Uses `BTQ` + `SETCS` idiom to materialize feature bits efficiently.

