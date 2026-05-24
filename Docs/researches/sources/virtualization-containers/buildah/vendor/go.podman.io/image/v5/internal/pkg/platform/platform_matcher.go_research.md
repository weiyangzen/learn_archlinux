# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/pkg/platform/platform_matcher.go

Source group: `group-027962-0119aa7564f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/pkg/platform/platform_matcher.go`

### Purpose
Implements platform selection and exact matching for multi-arch image resolution in Podman’s vendored `go.podman.io/image` code. It detects/derives `OS`, `Architecture`, and ARM `Variant`, then produces an ordered candidate list (`WantedPlatforms`) used to compare against manifest platform descriptors.

### Important Symbols / Configuration
- `getCPUInfo(pattern string)`: Linux-only parser for `/proc/cpuinfo`, first matching key only.
- `getCPUVariantDarwinWindows(arch string)`: hardcoded mapping:
  - `arm64 -> v8`
  - `arm -> v7`
- `getCPUVariantArm()`: ARM variant detection from Linux cpuinfo with special handling for Raspberry Pi Zero misreport cases (`armv6-compatible` model name).
- `getCPUVariant(os, arch)`: dispatcher; only ARM/ARM64 may get variant.
- `compatibility map[string][]string`:
  - `arm: v8, v7, v6, v5`
  - `arm64: v8`
- `WantedPlatforms(ctx *types.SystemContext) []imgspecv1.Platform`:
  - Applies overrides from `SystemContext` (`ArchitectureChoice`, `VariantChoice`, `OSChoice`).
  - Builds variant fallback sequence and always appends `""` (no variant) candidate.
- `MatchesPlatform(image, wanted imgspecv1.Platform) bool`: strict equality on `OS`, `Architecture`, `Variant`.

### Dependencies
- Stdlib: `bufio`, `fmt`, `os`, `runtime`, `slices`, `strings`.
- External:
  - `github.com/opencontainers/image-spec/specs-go/v1` (`Platform` type).
  - `go.podman.io/image/v5/types` (`SystemContext` overrides).
  - `github.com/sirupsen/logrus` (detection error/debug logs).

### Integration Role
This file sits in platform-resolution flow before image selection from multi-arch manifests. `WantedPlatforms` generates the ordered target set; callers iterate image manifest entries and use `MatchesPlatform` to pick a compatible descriptor.

### Risks / Edge Cases
- Linux-only cpuinfo parsing: non-Linux ARM variant autodetect logs error and returns empty variant.
- `getCPUInfo` uses first `:` split and first matching key; unusual `/proc/cpuinfo` formatting could break detection.
- `MatchesPlatform` is exact-only; no fuzzy compatibility there (compatibility expansion must happen in `WantedPlatforms`).
- Ordering nuance: comments say “most compatible platform is first,” but variant ordering logic can place `""` first when no explicit variant is requested; verify caller expectations around priority.
- If user sets `ArchitectureChoice`, autodetection is intentionally skipped unless `VariantChoice` is also set.

### Study Notes
- Behavior is intentionally conservative: compatibility expansion happens by generating multiple candidate `Platform`s rather than relaxing match rules.
- ARM corner-case handling is inherited from Moby/containerd lineage and depends on Linux kernel-reported strings, not raw CPU registers.
- Good follow-up files for understanding end-to-end behavior: callers of `WantedPlatforms` and manifest-selection loops using `MatchesPlatform`.

