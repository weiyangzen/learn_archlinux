# Research: sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go

Source group: `group-033514-3134df73b6e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo.go`

**Purpose**
- Provides a tiny internal runtime feature probe API for x86 BMI instructions (BMI1/BMI2).
- Exposes simple boolean checks used by higher-level compression code to select optimized paths.

**Important symbols / configuration**
- `HasBMI1()`, `HasBMI2()`: public getters over package globals.
- `HasBMI()`: convenience check requiring both BMI1 and BMI2.
- `DisableBMI2() func()`: test hook that forces `hasBMI2=false` and returns a restore closure.
- Package globals: `hasBMI1`, `hasBMI2` (initialized by arch-specific code).

**Dependencies**
- No external imports; relies on same-package arch-specific initialization in `cpuinfo_amd64.go`.
- Behavior depends on build-tag-selected implementation.

**Integration role**
- Acts as stable internal interface for CPU capability gating across the vendored `klauspost/compress` code.
- Hides assembly/platform details behind trivial Go API.

**Risks**
- Mutable global state (`DisableBMI2`) is not synchronized; concurrent tests or runtime toggling could race.
- Only BMI-specific and x86-focused; not a general CPU feature framework.

**Study notes**
- Good example of “API in common file + arch init in tagged file.”
- Test hook pattern is restore-closure based; useful but must be scoped carefully.

---

### `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.go`

**Purpose**
- amd64-specific bridge that initializes BMI flags via assembly CPUID probing.

**Important symbols / configuration**
- Build tags: `amd64 && !appengine && !noasm && gc`.
  - Enabled only on native amd64, non-App Engine, assembly-enabled, gc toolchain.
- Declares assembly function:
  - `func x86extensions() (bmi1, bmi2 bool)` with `//go:noescape`.
- `init()` sets `hasBMI1, hasBMI2 = x86extensions()`.

**Dependencies**
- Depends on `cpuinfo_amd64.s` symbol `·x86extensions`.
- Depends on Go runtime init ordering for early one-time setup.

**Integration role**
- Connects pure-Go API (`cpuinfo.go`) to low-level feature detection at package initialization.

**Risks**
- Build tags can exclude this file; fallback behavior must exist elsewhere in package for other targets.
- Any mismatch between Go signature and asm return layout would break correctness.

**Study notes**
- Clean minimal boundary: one asm call in `init`, then pure Go reads.
- `noescape` is mostly ABI/perf metadata here since no pointers are passed.

---

### `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/internal/cpuinfo/cpuinfo_amd64.s`

**Purpose**
- Implements CPUID-based detection for BMI1/BMI2 support on x86-64.

**Important symbols / configuration**
- Legacy build tags mirror Go file intent: `!appengine`, `gc`, `!noasm`.
- `TEXT ·x86extensions(SB), NOSPLIT, $0`:
  1. Calls `CPUID` with `EAX=0` to get max supported leaf.
  2. Requires leaf `>=7`; otherwise returns unsupported (`false,false`).
  3. Calls `CPUID` with `EAX=7, ECX=0`.
  4. Tests `BX` bit 3 (BMI1) and bit 8 (BMI2) via `BTQ` + `SETCS`.
  5. Writes bytes to return slots `bmi1+0(FP)`, `bmi2+1(FP)`.

**Dependencies**
- Uses Go assembler headers: `textflag.h`, `funcdata.h`, `go_asm.h`.
- Depends on x86 CPUID semantic table (leaf 7 feature bits in EBX).

**Integration role**
- Core hardware probe used once at init; drives all later Go-level feature checks.

**Risks**
- Architecture/ABI sensitive: register/stack slot assumptions must match toolchain expectations.
- CPUID availability and virtualization behavior can vary; code defensively handles missing leaf 7.
- No runtime re-probe; values fixed at init (expected for CPU features).

**Study notes**
- Compact, low-overhead feature probe pattern.
- Bit mapping here is the authoritative source for BMI flags in this package.

