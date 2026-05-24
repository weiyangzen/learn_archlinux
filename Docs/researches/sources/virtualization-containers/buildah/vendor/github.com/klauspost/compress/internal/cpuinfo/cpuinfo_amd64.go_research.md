# Research: sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go

Source group: `group-027721-c6ea68b83551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo.go`

- **Purpose**
  - Defines the public surface of this internal package for querying x86 BMI feature availability at runtime.
  - Provides a test hook to temporarily force-disable BMI2.

- **Important symbols / configuration**
  - `HasBMI1() bool`, `HasBMI2() bool`: read package-level cached flags.
  - `HasBMI() bool`: requires both BMI1 and BMI2.
  - `DisableBMI2() func()`: sets `hasBMI2=false`, returns closure restoring prior state.
  - State variables: `var hasBMI1 bool`, `var hasBMI2 bool`.

- **Dependencies**
  - No imports; depends on initialization from architecture-specific files in same package.

- **Integration role**
  - Acts as the architecture-agnostic API consumed by compression internals to gate BMI-optimized code paths.
  - Keeps feature detection centralized and cheap (single cached booleans).

- **Risks**
  - Global mutable state (`hasBMI2`) is not synchronized; `DisableBMI2` is intended for controlled test scenarios, not concurrent production toggling.
  - Correctness depends on arch-specific init setting flags accurately.

- **Study notes**
  - The API is intentionally minimal versus full CPU capability libraries.
  - `DisableBMI2` implies tests likely verify fallback behavior when BMI2 is unavailable.

---

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go`

- **Purpose**
  - amd64-specific wiring: obtains BMI support bits during package init via assembly helper.

- **Important symbols / configuration**
  - Build constraint: `//go:build amd64 && !appengine && !noasm && gc`.
  - External assembly declaration: `func x86extensions() (bmi1, bmi2 bool)` with `//go:noescape`.
  - `init()` assigns `hasBMI1, hasBMI2 = x86extensions()`.

- **Dependencies**
  - Depends on matching assembly implementation (`cpuinfo_amd64.s`) and Go toolchain mode `gc`.

- **Integration role**
  - Bridge between Go API and low-level CPUID probing, ensuring flags are initialized once before use.

- **Risks**
  - If build tags exclude this file, detection must come from other platform files; otherwise defaults may remain false.
  - Signature/ABI mismatch with assembly would break initialization.

- **Study notes**
  - `noasm` tag is an explicit escape hatch for non-assembly builds.
  - `go:noescape` is mostly ABI/perf metadata; function has no pointer args anyway.

---

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.s`

- **Purpose**
  - Implements CPUID-based BMI1/BMI2 detection for amd64 in assembly.

- **Important symbols / configuration**
  - Build tags: `!appengine`, `gc`, `!noasm` (aligned with Go file).
  - Function: `TEXT ·x86extensions(SB), NOSPLIT, $0`.
  - Logic:
    - CPUID with `EAX=0` to get max leaf.
    - Require max leaf `>=7`; otherwise return both false.
    - CPUID with `EAX=7, ECX=0`; read `EBX` bits:
      - bit 3 => BMI1
      - bit 8 => BMI2
    - Store one-byte bool returns to `bmi1+0(FP)`, `bmi2+1(FP)`.

- **Dependencies**
  - Uses Go assembler headers: `textflag.h`, `funcdata.h`, `go_asm.h`.
  - Relies on x86 `CPUID`, `BTQ`, `SETCS` semantics.

- **Integration role**
  - Low-level detector feeding package-global flags used by higher-level compression feature gating.

- **Risks**
  - Architecture/ABI-specific code is brittle across toolchain or calling-convention changes.
  - Feature probing assumes CPUID availability and correct leaf interpretation.
  - Returns only BMI1/BMI2, so callers must not infer broader CPU capability.

- **Study notes**
  - `NOSPLIT` avoids stack-split overhead in tiny startup probe.
  - Fallback path is explicit and conservative: unsupported leaf => both features disabled.

