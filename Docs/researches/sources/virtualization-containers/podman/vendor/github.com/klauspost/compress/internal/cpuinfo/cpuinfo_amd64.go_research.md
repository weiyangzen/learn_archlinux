# Research: sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go

Source group: `group-035303-f575c1abb0c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo.go`

**Purpose**
- Provides a tiny internal API for querying x86 BMI feature availability (`BMI1`, `BMI2`) at runtime.

**Important symbols / configuration**
- `HasBMI1()`, `HasBMI2()`, `HasBMI()`: public query helpers for this internal package.
- `DisableBMI2() func()`: test-oriented override; temporarily forces `hasBMI2=false` and returns a restore closure.
- Package globals: `hasBMI1`, `hasBMI2` (mutable booleans set elsewhere).

**Dependencies**
- No imports; depends on platform-specific initialization in companion files.

**Integration role**
- Acts as a low-level capability gate so higher-level compression code can choose BMI-optimized vs fallback paths.

**Risks**
- Global mutable state (`hasBMI2`) is not synchronized; concurrent use of `DisableBMI2` can be race-prone in tests.
- `DisableBMI2` only affects BMI2, so `HasBMI()` behavior changes indirectly and may surprise if tests forget to restore.

**Study notes**
- This file is API/state only; actual hardware detection is delegated to amd64-specific init logic.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go`

**Purpose**
- Wires amd64 runtime detection into package initialization.

**Important symbols / configuration**
- Build tag: `//go:build amd64 && !appengine && !noasm && gc`
  - Only included for amd64, standard Go compiler, asm enabled, non-App Engine.
- Declares assembly function `x86extensions() (bmi1, bmi2 bool)`.
- `init()` sets globals: `hasBMI1, hasBMI2 = x86extensions()`.

**Dependencies**
- Direct dependency on the assembly implementation in `cpuinfo_amd64.s`.

**Integration role**
- Single initialization point that populates capability flags before callers use query functions.

**Risks**
- Entire detection path is build-tag gated; non-matching builds rely on alternate files (not shown here).
- Correctness depends on ABI/contract match with assembly return layout.

**Study notes**
- This is the bridge layer: no detection logic itself, only startup assignment.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.s`

**Purpose**
- Implements low-level CPUID probing for BMI1/BMI2 on amd64.

**Important symbols / configuration**
- Build constraints mirror amd64 asm path (`!appengine`, `gc`, `!noasm`).
- `TEXT ·x86extensions(SB), NOSPLIT, $0`:
  1. Calls `CPUID` with `EAX=0` to get max supported leaf.
  2. Requires leaf `>=7`; otherwise marks unsupported.
  3. Calls `CPUID` with `EAX=7, ECX=0`.
  4. Tests `EBX` bit 3 (BMI1) and bit 8 (BMI2) via `BTQ` + `SETCS`.
  5. Writes byte return values to `bmi1+0(FP)`, `bmi2+1(FP)`.

**Dependencies**
- Go assembler headers: `textflag.h`, `funcdata.h`, `go_asm.h`.
- Consumed by `cpuinfo_amd64.go` through `x86extensions()` declaration.

**Integration role**
- Source of truth for feature detection used by higher-level runtime gating.

**Risks**
- Assembly is architecture/compiler specific and harder to maintain/review than Go.
- Any mismatch in expected CPUID semantics or calling convention would silently misreport capabilities.
- Returns false/false for unsupported leaf 7, which is safe but may hide nuanced CPU feature contexts.

**Study notes**
- Detection targets only BMI1/BMI2; no broader feature matrix here by design.

