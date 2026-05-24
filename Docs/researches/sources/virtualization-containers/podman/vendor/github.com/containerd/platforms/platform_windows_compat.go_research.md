# Research: sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/platform_windows_compat.go

Source group: `group-035139-f62c9a7ffe58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/.gitattributes`
- **Purpose:** Enforces LF line endings for all `*.go` files in this vendored module.
- **Important config:** `*.go text eol=lf`.
- **Dependencies:** Git attribute processing.
- **Integration role:** Prevents platform-specific newline churn in vendor syncs and diffs.
- **Risks:** If contributors bypass Git attributes, CRLF may still appear locally; CI/editor settings must align.
- **Study notes:** Small but important for reproducible vendored snapshots.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/.golangci.yml`
- **Purpose:** Defines linting/formatting policy for the module.
- **Important config:** Enables `copyloopvar`, `dupword`, `gosec`, `misspell`, `nolintlint`, `revive`, `unconvert`; disables `errcheck`; lax generated-file exclusions.
- **Dependencies:** `golangci-lint`, `gofmt`, `goimports`.
- **Integration role:** Encodes upstream quality gates; useful when rebasing vendor or patching locally.
- **Risks:** Disabled `errcheck` may hide unchecked errors; rule drift vs parent repo tooling.
- **Study notes:** Signals style/security expectations without affecting runtime behavior.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/LICENSE`
- **Purpose:** Apache 2.0 license terms for the `containerd/platforms` code.
- **Important symbols/config:** Standard Apache sections (copyright, patent grant, redistribution conditions, warranty disclaimer).
- **Dependencies:** Legal/compliance process.
- **Integration role:** Governs redistribution in Podman’s vendored tree.
- **Risks:** Downstream modifications require preserving notices/conditions.
- **Study notes:** Compliance-critical, not execution-critical.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/README.md`
- **Purpose:** High-level explanation of platform specifiers and package scope.
- **Important symbols/config:** Specifier forms: `<os>`, `<arch>`, `<os>/<arch>[/<variant>]`.
- **Dependencies:** OCI image-spec platform model.
- **Integration role:** Developer-facing contract for parsing/matching behavior.
- **Risks:** Docs can lag code (especially around Windows/feature matching edge cases).
- **Study notes:** Good entry point before `platforms.go` and `compare.go`.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/compare.go`
- **Purpose:** Matching + ordering logic across platform candidates.
- **Important symbols/config:** `MatchComparer`, `Only`, `OnlyOS`, `OnlyStrict`, `Ordered`, `Any`, `All`, `platformVector`, ARM/ARM64/AMD64 fallback ordering, `arm64variantToVersion`.
- **Dependencies:** `specs.Platform`, `Normalize`, `NewMatcher`, Windows version matcher hooks.
- **Integration role:** Core for image/platform selection prioritization (best compatible match first).
- **Risks:** Complex architecture fallback tables can become stale; subtle OSFeatures ordering assumptions; recursive fallback behavior may surprise callers.
- **Study notes:** `Only` is compatibility-expanding; `OnlyStrict` is exact-ish canonical matching.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/cpuinfo.go`
- **Purpose:** Lazy, cached CPU variant discovery entrypoint.
- **Important symbols/config:** `cpuVariantValue`, `cpuVariantOnce`, `cpuVariant()`.
- **Dependencies:** `runtime`, `sync.Once`, `isArmArch`, platform-specific `getCPUVariant`, containerd logger.
- **Integration role:** Supplies ARM variant for default platform normalization.
- **Risks:** On detection errors, logs and returns empty/unknown-adjacent behavior; once-cached value persists process-wide.
- **Study notes:** Consumers should use `cpuVariant()` only, never `cpuVariantValue` directly.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/cpuinfo_linux.go`
- **Purpose:** Linux-specific ARM variant detection from `/proc/cpuinfo` or uname fallback.
- **Important symbols/config:** `getCPUInfo`, `getMachineArch`, `getCPUVariantFromArch`, `getCPUVariant`; Raspberry Pi ARMv6 correction.
- **Dependencies:** `/proc/cpuinfo`, `golang.org/x/sys/unix`, runtime GOARCH.
- **Integration role:** Provides richer ARM variant signal than static runtime fields.
- **Risks:** String parsing assumptions (`arch[0:4]`) can panic on short malformed values; `/proc/cpuinfo` differences across environments; unknown variants collapse to `"unknown"`.
- **Study notes:** Handles emulated ARM-on-x86 fallback path explicitly.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/cpuinfo_other.go`
- **Purpose:** Non-Linux CPU variant fallback logic.
- **Important symbols/config:** `getCPUVariant()` switch on `runtime.GOOS` and `runtime.GOARCH`.
- **Dependencies:** runtime only.
- **Integration role:** Ensures `DefaultSpec` can still set variant in non-Linux environments.
- **Risks:** FreeBSD ARM32 variants are intentionally unimplemented; many OSes return `errNotImplemented`.
- **Study notes:** Conservative behavior avoids false precision.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/database.go`
- **Purpose:** Fast normalization/recognition tables for OS and architecture names.
- **Important symbols/config:** `isKnownOS`, `isKnownArch`, `isArmArch`, `normalizeOS`, `normalizeArch`.
- **Dependencies:** runtime default GOOS, string normalization.
- **Integration role:** Shared foundation for parse, normalize, and matcher correctness.
- **Risks:** Static lists can lag new Go targets; normalization choices (e.g., arm defaults) encode policy.
- **Study notes:** Switch-based tables are performance-oriented and deterministic.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/defaults.go`
- **Purpose:** Generic helpers around current default platform.
- **Important symbols/config:** `DefaultString()`, `DefaultStrict()`.
- **Dependencies:** OS-specific `DefaultSpec()`, `FormatAll`, `OnlyStrict`.
- **Integration role:** Convenience APIs for callers needing local platform selector/specifier.
- **Risks:** Behavior depends on build-tag-selected `DefaultSpec`.
- **Study notes:** Thin wrapper file; actual platform semantics live in per-OS files.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/defaults_darwin.go`
- **Purpose:** Darwin-specific default platform and matcher behavior.
- **Important symbols/config:** `DefaultSpec()` with `cpuVariant`; `Default()` prefers darwin and also includes linux same-arch fallback.
- **Dependencies:** runtime, `specs.Platform`, `Ordered`.
- **Integration role:** Encodes macOS runtime compatibility assumptions.
- **Risks:** Linux-on-darwin compatibility comment may be environment/tooling dependent.
- **Study notes:** Distinct from Unix default by adding secondary linux candidate.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/defaults_freebsd.go`
- **Purpose:** FreeBSD defaults with Linux fallback in matcher order.
- **Important symbols/config:** `DefaultSpec()`, `Default()` returns `Ordered(freebsd, linux)` same arch/variant.
- **Dependencies:** runtime, `cpuVariant`, `Ordered`.
- **Integration role:** Broadens match resolution for mixed FreeBSD/Linux contexts.
- **Risks:** Cross-OS fallback may over-match in strict environments.
- **Study notes:** Similar structure to Darwin file, but without darwin-specific comment.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/defaults_unix.go`
- **Purpose:** Default behavior for non-Windows, non-Darwin, non-FreeBSD Unix-like builds.
- **Important symbols/config:** `DefaultSpec()`, `Default()` as `Only(DefaultSpec())`.
- **Dependencies:** runtime, `cpuVariant`, `Only`.
- **Integration role:** Standard default path for Linux and other Unix targets.
- **Risks:** `Only` includes compatibility expansion (e.g., amd64→386, arm fallback), not strict equality.
- **Study notes:** Most common runtime path in container ecosystems.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/defaults_windows.go`
- **Purpose:** Windows-specific defaults with explicit host OS version capture.
- **Important symbols/config:** `windows.RtlGetNtVersionNumbers`, `OSVersion` formatting, `Default()` returning `windowsMatchComparer`.
- **Dependencies:** `golang.org/x/sys/windows`, runtime, matcher stack.
- **Integration role:** Enables Windows container compatibility checks requiring build numbers.
- **Risks:** Version retrieval/API assumptions tied to Windows internals.
- **Study notes:** Windows path differs materially due to OSVersion-aware matching.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/errors.go`
- **Purpose:** Internal sentinel errors for parsing/detection flows.
- **Important symbols/config:** `errNotFound`, `errInvalidArgument`, `errNotImplemented`.
- **Dependencies:** Go `errors` package.
- **Integration role:** Shared internal error vocabulary across files/platforms.
- **Risks:** Not exported, so callers must rely on wrapped messages rather than sentinel checks.
- **Study notes:** `nolint:unused` acknowledges build-tag/platform-specific usage variance.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/platform_windows_compat.go`
- **Purpose:** Windows host/container OS compatibility logic and special matchers.
- **Important symbols/config:** `windowsOSVersion`, build constants (`ltsc2019`, `ltsc2022`, `ltsc2025`), `compatLTSCReleases`, `checkWindowsHostAndContainerCompat`, `getWindowsOSVersion`, `windowsVersionMatcher`, `windowsMatchComparer`, `windowsStripFeaturesMatcher`.
- **Dependencies:** string/strconv parsing, `slices`, `specs.Platform`.
- **Integration role:** Central compatibility policy for Windows image selection and ranking.
- **Risks:** Compatibility matrix requires ongoing updates as new Windows releases ship; invalid/short OSVersion strings silently map to zero-values.
- **Study notes:** Includes backward-compat behavior stripping `win32k` OSFeature for legacy matching semantics.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/platforms/platforms.go`
- **Purpose:** Main API surface for parsing, formatting, normalization, and base matching.
- **Important symbols/config:** `Matcher`, `NewMatcher`, `Parse`, `ParseAll`, `MustParse`, `Format`, `FormatAll`, `Normalize`, OS option encoding/decoding, regex validators.
- **Dependencies:** OCI `specs.Platform`, runtime defaults, `database.go` normalization helpers, Windows matcher components.
- **Integration role:** Entry point used by higher layers to interpret user platform specifiers and compare against image/runtime metadata.
- **Risks:** Parsing/normalization policy changes can affect image resolution behavior; wildcard unsupported; behavior differs by host runtime defaults for single-token specifiers.
- **Study notes:** OSFeatures are sorted/deduplicated and matched as subset; Windows has dedicated OSVersion compatibility flow rather than strict string equality.

