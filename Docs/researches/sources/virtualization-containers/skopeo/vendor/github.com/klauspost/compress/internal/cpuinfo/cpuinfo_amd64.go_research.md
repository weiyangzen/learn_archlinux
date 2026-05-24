# Research: sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go

Source group: `group-037325-1b2e83bc07b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo.go`

- **Purpose**
  - Minimal internal CPU feature API for BMI detection (x86 BMI1/BMI2), exposed as small helper functions.
- **Important symbols/configuration**
  - `HasBMI1()`, `HasBMI2()`, `HasBMI()` are read-only query helpers.
  - `DisableBMI2()` temporarily forces `hasBMI2=false` and returns a restore closure (explicitly test-oriented).
  - Package state: `var hasBMI1 bool`, `var hasBMI2 bool`.
- **Dependencies**
  - No imports; depends on platform-specific initialization in other files of same package.
- **Integration role**
  - Central feature gate for callers inside `klauspost/compress` internals to decide BMI-enabled code paths.
- **Risks**
  - Global mutable state (`DisableBMI2`) is not synchronized; concurrent tests/code could observe transient state.
  - Behavior correctness depends entirely on init-time population of `hasBMI1/hasBMI2`.
- **Study notes**
  - This file defines the public surface of the internal package; actual detection logic is elsewhere.
  - `HasBMI()` composes both flags, making BMI2 disablement also disable combined BMI checks.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go`

- **Purpose**
  - amd64-specific bridge that initializes BMI flags via assembly CPUID probing.
- **Important symbols/configuration**
  - Build constraint: `amd64 && !appengine && !noasm && gc`.
  - `func x86extensions() (bmi1, bmi2 bool)` declared with `// go:noescape`, implemented in `.s`.
  - `init()` assigns `hasBMI1, hasBMI2 = x86extensions()`.
- **Dependencies**
  - Depends on matching symbol in `cpuinfo_amd64.s`.
  - Depends on Go compiler/assembler path (`gc`) and non-App Engine/non-`noasm` builds.
- **Integration role**
  - Provides runtime feature discovery only for eligible amd64 builds; other build variants must rely on alternate files (not shown here).
- **Risks**
  - If build tags exclude this file, initialization path differs; behavior depends on fallback implementations in package.
  - Tight coupling to assembly ABI/return layout.
- **Study notes**
  - The file is intentionally tiny: build gating + init wiring only.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.s`

- **Purpose**
  - Low-level CPUID probe for BMI1/BMI2 support on x86-64.
- **Important symbols/configuration**
  - Build tags: `!appengine`, `gc`, `!noasm`.
  - `TEXT ·x86extensions(SB), NOSPLIT, $0`:
    - Calls `CPUID` with `EAX=0` to get max supported leaf.
    - Requires `EAX >= 7`; otherwise returns both false.
    - Calls `CPUID` with `EAX=7, ECX=0`.
    - Tests `EBX` bit 3 (`BMI1`) and bit 8 (`BMI2`) via `BTQ` + `SETCS`.
    - Writes results to return slots `bmi1+0(FP)`, `bmi2+1(FP)`.
- **Dependencies**
  - Includes `textflag.h`, `funcdata.h`, `go_asm.h`.
  - Consumed by Go declaration in `cpuinfo_amd64.go`.
- **Integration role**
  - Source of truth for feature flags used by package-global state during init.
- **Risks**
  - Assembly portability/maintenance risk (ABI or assembler syntax changes).
  - Assumes CPUID semantics for leaf 7 feature bits; incorrect bit mapping would silently mis-detect capabilities.
- **Study notes**
  - Defensive unsupported path is explicit and safe (zeros both flags).
  - `NOSPLIT` and tiny stack frame are appropriate for simple probe routine.

