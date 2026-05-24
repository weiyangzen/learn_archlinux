# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/pkg/platform/platform_matcher.go

Source group: `group-037493-37b724529afb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/pkg/platform/platform_matcher.go`

**Purpose**
- Implements platform selection/matching logic for multi-arch image resolution.
- Detects effective `OS/Architecture/Variant` (especially ARM variants), then generates ordered candidate platforms for image manifest matching.

**Important symbols and configuration**
- `getCPUInfo(pattern string)`: Linux-only `/proc/cpuinfo` parser for key/value fields; returns first match.
- `getCPUVariantDarwinWindows(arch string)`: hardcoded variant mapping (`arm64 -> v8`, `arm -> v7`) for Darwin/Windows.
- `getCPUVariantArm()`: ARM variant inference from `Cpu architecture` (+ Raspberry Pi Zero corner-case via `model name`).
- `getCPUVariant(os, arch string)`: dispatcher for variant detection.
- `compatibility` map:
  - `arm: v8 > v7 > v6 > v5`
  - `arm64: v8`
- `WantedPlatforms(ctx *types.SystemContext) []imgspecv1.Platform`:
  - Applies user overrides (`ArchitectureChoice`, `VariantChoice`, `OSChoice`).
  - If variant known, returns descending compatible variants plus `""`.
  - If variant unknown/empty, returns `""` plus full known compatibility list for that arch.
- `MatchesPlatform(image, wanted imgspecv1.Platform) bool`: strict equality on `Architecture`, `OS`, `Variant`.

**Dependencies**
- Stdlib: `bufio`, `fmt`, `os`, `runtime`, `slices`, `strings`.
- External:
  - OCI platform type: `github.com/opencontainers/image-spec/specs-go/v1`
  - Logging: `github.com/sirupsen/logrus`
  - Podman image system context: `go.podman.io/image/v5/types`

**Integration role**
- Core helper for selecting which manifest entry to pull/use from multi-platform images.
- Bridges runtime defaults and user-provided platform overrides from `types.SystemContext`.

**Risks / edge cases**
- Linux dependency for CPU probing (`/proc/cpuinfo`); non-Linux returns unimplemented error path in `getCPUInfo`.
- ARM detection relies on kernel-exposed strings; format differences can yield empty/incorrect variant.
- `MatchesPlatform` does exact string match only; no fuzzy compatibility at compare-time (compatibility expansion must happen in `WantedPlatforms`).
- `WantedPlatforms` intentionally skips autodetect when user sets `ArchitectureChoice`; could surprise users expecting auto variant inference.

**Study notes**
- Read `WantedPlatforms` first; it encodes the ranking strategy and fallback behavior.
- Understand why empty variant `""` is always included: supports manifests lacking variant metadata.
- For debugging mis-pulls on ARM, inspect `SystemContext` overrides and actual `/proc/cpuinfo` values first.

