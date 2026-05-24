# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/pkg/platform/platform_matcher.go

Source group: `group-035683-8e85a21286cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/pkg/platform/platform_matcher.go`

**Purpose**
- Implements platform selection/matching logic for multi-arch image resolution.
- Detects ARM CPU variant (mostly on Linux via `/proc/cpuinfo`) and builds an ordered list of compatible platform candidates.
- Provides exact platform match check used against manifest descriptors.

**Important Symbols / Configuration**
- `getCPUInfo(pattern string)`: Linux-only parser for `/proc/cpuinfo`; returns first matching key’s value.
- `getCPUVariantDarwinWindows(arch string)`: hardcoded mapping (`arm64 -> v8`, `arm -> v7`) for Darwin/Windows.
- `getCPUVariantArm()`: normalizes Linux ARM architecture strings into OCI-like variants (`v8`, `v7`, `v6`, etc.), including Raspberry Pi Zero corner-case handling via `"model name"`.
- `getCPUVariant(os, arch string)`: dispatches variant detection by OS/arch.
- `compatibility` map:
  - `arm: [v8, v7, v6, v5]`
  - `arm64: [v8]`
  Ordered from most capable to least.
- `WantedPlatforms(ctx *types.SystemContext) []imgspecv1.Platform`:
  - Applies `ArchitectureChoice`, `OSChoice`, `VariantChoice` overrides.
  - If variant specified: includes downgrade-compatible variants + empty variant fallback.
  - If variant unspecified: starts with empty variant, then known variants for arch.
- `MatchesPlatform(image, wanted imgspecv1.Platform) bool`: strict equality on `Architecture`, `OS`, `Variant`.

**Dependencies**
- Standard lib: `bufio`, `fmt`, `os`, `runtime`, `slices`, `strings`.
- External:
  - `github.com/opencontainers/image-spec/specs-go/v1` (`Platform` struct)
  - `go.podman.io/image/v5/types` (`SystemContext`)
  - `github.com/sirupsen/logrus` (error/debug logging)

**Integration Role**
- Sits in internal platform resolution path for image pulls/selections from multi-arch manifests.
- Converts runtime/system-context preferences into a deterministic candidate list ordered by compatibility.
- Supports vendor behavior aligned with Docker/containerd heritage for ARM variant quirks.

**Risks / Edge Cases**
- Linux dependency for detailed CPU probing (`/proc/cpuinfo`); non-Linux returns not-implemented in `getCPUInfo`.
- Parsing assumes key/value `:` layout and first-core sufficiency.
- Variant matching is strict string equality; no normalization in `MatchesPlatform`.
- Unknown user variant bypasses compatibility logic (single explicit variant + empty variant only).
- `OSFeatures`/`OSVersion` intentionally ignored, which may miss some platform nuances.

**Study Notes**
- Key behavioral nuance: autodetect variant only when `ArchitectureChoice` is not set; this preserves user intent and avoids un-overridable implicit variant.
- Candidate ordering matters: `WantedPlatforms` places more compatible options deterministically and always includes empty variant.
- ARM corner-case handling is historically motivated; comments reference upstream kernel/container discussions explaining why variant detection is non-trivial.

