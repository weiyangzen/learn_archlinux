# Research: sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/amd64variant_unsupported.go

Source group: `group-034041-3b5381d7507d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/.golangci.yml`
- **Purpose:** Lint policy for the vendored `go-archvariant` module.
- **Important symbols/configuration:**
  - `run.timeout: 10m`
  - `skip-files: .*\.pb\.go$` (ignore generated protobuf Go files)
  - `disable-all: true` with explicit allowlist of linters (`gofmt`, `govet`, `staticcheck`, `typecheck`, etc.)
- **Dependencies:** `golangci-lint` with listed linter plugins enabled.
- **Integration role:** Maintains code quality consistency for upstream module; mostly relevant when updating vendor snapshot or developing upstream.
- **Risks:** Linter set includes some deprecated linters (`deadcode`, `varcheck`, `structcheck`) in modern toolchains; could cause noise or incompatibility if run with newer `golangci-lint`.
- **Study notes:** Verify effective linter behavior against the module’s pinned Go version (`1.17`) before modernizing.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/Dockerfile`
- **Purpose:** Multi-stage build for static `amd64variant` binary, cross-platform aware via `tonistiigi/xx`.
- **Important symbols/configuration:**
  - `ARG GO_VERSION=1.17`
  - Build stages: `xx` helper -> `golang:${GO_VERSION}-alpine` build -> `scratch` runtime
  - Uses `xx-go build` and `xx-verify --static`
  - `ARG TARGETPLATFORM` passed into build command
- **Dependencies:** `tonistiigi/xx`, Alpine `git`, Go toolchain.
- **Integration role:** Upstream packaging/release path for standalone utility; not directly required by runtime library usage inside Moby vendor tree.
- **Risks:** Old Go baseline (`1.17`) may limit compatibility/security posture if used as-is in modern build environments.
- **Study notes:** `xx` usage indicates this repo is designed for reproducible cross-compilation flows used in container ecosystems.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/LICENSE`
- **Purpose:** MIT license grant for the vendored module.
- **Important symbols/configuration:** Standard MIT terms (permission + warranty disclaimer).
- **Dependencies:** None.
- **Integration role:** Governs redistribution/compliance in Moby vendor bundle.
- **Risks:** Compliance risk only if notice is removed from distributions.
- **Study notes:** Safe permissive license for vendoring.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/README.md`
- **Purpose:** Defines module scope: detect max compatible architecture variant, mainly for container platform metadata.
- **Important symbols/configuration:**
  - Maps x86-64 microarchitecture levels (`v1`..`v4`) to compatibility concept.
  - Notes alignment with `GOAMD64` (Go 1.18+) and compiler tuning in LLVM/GCC.
  - Explicitly limits scope vs richer CPU-feature libraries.
- **Dependencies:** References containerd platform definitions and Go runtime startup checks conceptually.
- **Integration role:** Explains why Moby vendors this package: normalized variant tagging for image/platform workflows.
- **Risks:** README links to specific historic versions; context may drift vs latest ecosystems.
- **Study notes:** Critical to treat this as compatibility-level detector, not full feature-detection framework.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/amd64variant.go`
- **Purpose:** Core amd64 variant detection logic (`v1`..`v4`) using CPUID/XGETBV and OS support checks.
- **Important symbols/configuration:**
  - `detectVersion() int` orchestrates staged downgrades from `v4`.
  - Bitmask constants for required feature sets:
    - `v2Features`, `v3Features` (CPUID leaf `1`, ECX)
    - `v3ExtFeaturesBX`, `v4ExtFeaturesBX` (CPUID leaf `7`, EBX)
    - `v2ExtFeatureCX`, `v3ExtFeatureCX` (leaf `0x80000001`, ECX)
    - `v3OSSupport`, `v4OSSupport` (XCR0 bits)
  - `AMD64Variant()` caches result via `sync.Once`.
- **Dependencies:** Assembly functions `cpuid`, `xgetbv`; OS-specific `osAVX512Supported`.
- **Integration role:** Primary API exposed to consumers; expected stable output string like `"v2"`.
- **Risks:**
  - Hardware/OS edge cases can misclassify on unusual virtualization/hypervisor setups.
  - Assumes CPUID leaf availability checks are sufficient; future CPU feature model changes may require updates.
- **Study notes:** Logic mirrors Go runtime style checks; thread-safe caching avoids repeated privileged-ish probes.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/amd64variant.s`
- **Purpose:** Low-level amd64 assembly wrappers for `CPUID` and `XGETBV`.
- **Important symbols/configuration:**
  - `TEXT ·cpuid(SB),NOSPLIT,$0-24` returns `eax, ebx, ecx, edx`.
  - `TEXT ·xgetbv(SB),NOSPLIT,$0-8` reads XCR0 (with `CX=0`).
- **Dependencies:** Go assembler (`textflag.h`), amd64 ISA support.
- **Integration role:** Provides primitives unavailable in pure Go for precise CPU capability probing.
- **Risks:** Assembly portability/maintenance burden; tightly architecture-specific.
- **Study notes:** `NOSPLIT` appropriate for tiny leaf routines with no stack growth requirements.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/amd64variant_darwin.go`
- **Purpose:** Darwin-specific AVX512 OS-support policy hook.
- **Important symbols/configuration:**
  - Declares `darwinSupportsAVX512()` (assembly impl).
  - `osAVX512Supported(ax)` requires both `v3OSSupport` XCR0 bits and Darwin-specific signal/kernel capability check.
- **Dependencies:** `amd64variant_darwin.s`.
- **Integration role:** Prevents false-positive `v4` classification on macOS where AVX512 runtime viability is nuanced.
- **Risks:** macOS behavior changes can invalidate hardcoded heuristics.
- **Study notes:** Distinguishes CPU support vs OS-runtime support, which is key for safe variant tagging.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/amd64variant_darwin.s`
- **Purpose:** Reads Darwin commpage capability bits to decide AVX512 availability.
- **Important symbols/configuration:**
  - Checks commpage version at `0x00007fffffe00000 + 0x01E`.
  - Reads `cpu_capabilities64` at `+0x010`, tests `hasAVX512F` bit.
  - Returns boolean for `darwinSupportsAVX512`.
- **Dependencies:** Stable Darwin commpage layout assumptions; Go asm.
- **Integration role:** Darwin guardrail for `osAVX512Supported`.
- **Risks:**
  - Hardcoded memory offsets/version thresholds are OS-internals dependent.
  - Upstream comments note known Go/darwin AVX512 signal-handling caveats.
- **Study notes:** This is the most platform-fragile part; revalidate against new macOS kernel generations when upgrading vendor code.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/amd64variant_nodarwin.go`
- **Purpose:** Non-Darwin OS check for AVX512 readiness.
- **Important symbols/configuration:**
  - `osAVX512Supported(ax uint32) bool { return ax&v4OSSupport == v4OSSupport }`
- **Dependencies:** XCR0 bitmask constants from `amd64variant.go`.
- **Integration role:** Simplifies Linux/other amd64 path by trusting XCR0 AVX512-enablement bits.
- **Risks:** OSes with atypical AVX512 handling beyond XCR0 may still be misdetected.
- **Study notes:** Clear separation from Darwin keeps non-mac path straightforward.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/amd64variant_unsupported.go`
- **Purpose:** Fallback implementation for non-amd64 builds.
- **Important symbols/configuration:**
  - Build tag `!amd64`
  - `AMD64Variant()` always returns `"v1"`.
- **Dependencies:** None.
- **Integration role:** Ensures package compiles cross-arch with deterministic conservative default.
- **Risks:** Consumers might overinterpret `"v1"` as probed result on non-amd64; it is a compatibility stub.
- **Study notes:** Useful for uniform API surface across architectures.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-archvariant/docker-bake.hcl`
- **Purpose:** Buildx bake targets for local binary output and multi-platform builds.
- **Important symbols/configuration:**
  - `variable GO_VERSION` default `1.17`
  - `_base` target propagates `GO_VERSION` arg
  - `binary` target: `platforms = ["local"]`, `output = ["bin"]`
  - `all-arch` target includes Linux/Windows/Darwin across several arches
- **Dependencies:** Docker Buildx bake, Dockerfile ARG contract.
- **Integration role:** Release/CI build orchestration for upstream project artifacts.
- **Risks:** Platform list may outpace actual runtime/test coverage; false confidence if some targets only compile but are not validated.
- **Study notes:** Good indicator this module is intended to be built/tested broadly despite amd64-focused core logic.

