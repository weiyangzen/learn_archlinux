# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/platform_windows_compat.go

Source group: `group-028792-ef6b44a45992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/.gitattributes`
- **Purpose**: Enforces LF line endings for `*.go` files in this vendored module.
- **Important symbols/config**: `*.go text eol=lf`.
- **Dependencies**: Git attributes processing.
- **Integration role**: Keeps cross-platform checkouts consistent; avoids CRLF-related diffs/build issues.
- **Risks**: Minimal; only affects checkout/commit normalization behavior.
- **Study notes**: Confirms repository expects canonical Go formatting conventions at VCS layer.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/.golangci.yml`
- **Purpose**: Defines lint/format policy for the `platforms` project.
- **Important symbols/config**:
  - Linters enabled: `copyloopvar`, `dupword`, `gosec`, `misspell`, `nolintlint`, `revive`, `unconvert`.
  - `errcheck` explicitly disabled.
  - Generated-code exclusions set to `lax`.
  - Formatters: `gofmt`, `goimports`.
- **Dependencies**: `golangci-lint`, Go formatters.
- **Integration role**: Encodes quality/security/style guardrails upstream (even when vendored).
- **Risks**: `errcheck` disabled may allow unchecked errors if project relies only on this config.
- **Study notes**: Useful signal of upstream coding standards and tolerated tradeoffs.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/LICENSE`
- **Purpose**: Apache 2.0 license text for the module.
- **Important symbols/config**: Standard Apache-2.0 terms, redistribution conditions, patent grant/termination language.
- **Dependencies**: Legal/compliance processes.
- **Integration role**: Governs reuse/distribution of vendored code in containerd and downstream.
- **Risks**: Compliance risk if NOTICE/attribution/modified-file marking requirements are missed.
- **Study notes**: Marks package as permissive but with explicit patent and notice obligations.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/README.md`
- **Purpose**: High-level package intent and specifier model overview.
- **Important symbols/config**: Specifier syntax: `<os>|<arch>|<os>/<arch>[/<variant>]`; references OCI platform struct.
- **Dependencies**: OCI image-spec concept and containerd governance docs.
- **Integration role**: Explains how callers provide platform input with inference/normalization.
- **Risks**: Conceptual mismatch if consumers assume strict OCI struct input only.
- **Study notes**: Good starting point before reading parser/matcher internals.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/compare.go`
- **Purpose**: Matching/comparison framework for selecting best platform candidates.
- **Important symbols/config**:
  - `MatchComparer` (`Match` + `Less`).
  - `Only`, `OnlyStrict`, `OnlyOS`, `Ordered`, `Any`, `All`.
  - `platformVector` fallback graph (amd64→older vN→386; arm64 v9/v8 compatibility; arm variant downgrades).
  - `arm64variantToVersion` compatibility map.
  - `onlyOSComparer`, `orderedPlatformComparer`, `anyPlatformComparer`, `allPlatformComparer`.
- **Dependencies**: `Normalize`, `NewMatcher`, Windows OS-version matcher (`newOSVersionMatcher`), OCI `specs.Platform`.
- **Integration role**: Core ranking/filter mechanism for manifest resolution and runtime/image selection.
- **Risks**:
  - Compatibility policy is hardcoded; future architecture/version model changes may drift.
  - Feature ordering/subset logic depends on normalized sorted `OSFeatures`.
- **Study notes**: This file defines practical platform fallback semantics more than strict identity semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/cpuinfo.go`
- **Purpose**: Lazy, cached ARM CPU variant detection entrypoint.
- **Important symbols/config**:
  - `cpuVariantValue`, `cpuVariantOnce`, `cpuVariant()`.
  - Calls `getCPUVariant()` only once for ARM arches.
- **Dependencies**: `runtime`, `sync`, `github.com/containerd/log`.
- **Integration role**: Feeds variant defaults used in `DefaultSpec()` and parsing inference.
- **Risks**: On detection error, logs and returns empty variant; behavior then depends on later normalization/fallback paths.
- **Study notes**: Singleton detection avoids repeated file/syscall cost.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/cpuinfo_linux.go`
- **Purpose**: Linux-specific ARM variant detection implementation.
- **Important symbols/config**:
  - `getMachineArch()` via `unix.Uname`.
  - `getCPUInfo()` parses `/proc/cpuinfo`.
  - `getCPUVariantFromArch()` handles `aarch64`/`armv*`.
  - `getCPUVariant()` main flow + Raspberry Pi ARMv6 correction.
  - Variant normalization to `v8/v7/v6/.../unknown`.
- **Dependencies**: `/proc/cpuinfo`, `golang.org/x/sys/unix`, `runtime`.
- **Integration role**: Produces canonical ARM variant input for platform normalization/defaulting.
- **Risks**:
  - String slicing path (`arch[0:4]`) assumes minimum length when branch entered.
  - Heuristic parsing depends on kernel field formats.
- **Study notes**: Contains compatibility handling for emulation and known kernel-reporting quirks.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/cpuinfo_other.go`
- **Purpose**: Non-Linux ARM variant fallback logic.
- **Important symbols/config**:
  - Build tag `!linux`.
  - OS switch for `windows`, `darwin`, `freebsd`; others return `errNotImplemented`.
- **Dependencies**: `runtime`, package-local errors.
- **Integration role**: Keeps variant resolution functional on non-Linux platforms with coarse assumptions.
- **Risks**: Limited granularity (`unknown` frequently), especially for FreeBSD ARM32 variants.
- **Study notes**: Intentionally conservative; avoids platform-specific low-level probing.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/database.go`
- **Purpose**: Canonical OS/arch knowledge and normalization table logic.
- **Important symbols/config**:
  - `isKnownOS`, `isKnownArch`, `isArmArch`.
  - `normalizeOS` (`macos`→`darwin`).
  - `normalizeArch` aliases (`i386`→`386`, `x86_64`→`amd64`, `aarch64`→`arm64`, arm variant defaults, etc.).
- **Dependencies**: `runtime`, `strings`; comments reference Go `syslist.go`.
- **Integration role**: Fundamental normalization backend used by parse/match/compare flows.
- **Risks**: Hardcoded tables can lag new Go architectures/OS targets.
- **Study notes**: Key file for understanding accepted aliases and canonical outputs.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/defaults.go`
- **Purpose**: Generic helpers for default platform string/matcher.
- **Important symbols/config**: `DefaultString()`, `DefaultStrict()`.
- **Dependencies**: `DefaultSpec()`, `FormatAll()`, `OnlyStrict()`.
- **Integration role**: Simple API layer for consumers needing host default in serialized or strict matcher form.
- **Risks**: Semantics depend on platform-specific `DefaultSpec` implementations.
- **Study notes**: Thin wrapper, but commonly used public entrypoints.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/defaults_darwin.go`
- **Purpose**: Darwin-specific default platform behavior.
- **Important symbols/config**:
  - Build tag `darwin`.
  - `DefaultSpec()` from runtime + `cpuVariant()`.
  - `Default()` orders native Darwin first, then Linux same arch (comment mentions runu/LKL).
- **Dependencies**: `runtime`, OCI specs.
- **Integration role**: Expands matching on macOS to include Linux binaries in preference order.
- **Risks**: Linux compatibility assumption may not hold uniformly across environments.
- **Study notes**: Distinct from Unix default (which uses `Only(DefaultSpec())`).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/defaults_freebsd.go`
- **Purpose**: FreeBSD-specific default matcher policy.
- **Important symbols/config**:
  - `DefaultSpec()` runtime-based.
  - `Default()` ordered native FreeBSD then Linux same arch/variant.
- **Dependencies**: `runtime`, `cpuVariant()`, OCI specs.
- **Integration role**: Allows fallback Linux platform matching on FreeBSD.
- **Risks**: Assumes Linux-compat use cases; could over-match for strict environments.
- **Study notes**: Mirrors Darwin strategy but keeps ARM variant in fallback entry.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/defaults_unix.go`
- **Purpose**: Default behavior for non-Windows, non-Darwin, non-FreeBSD Unix targets.
- **Important symbols/config**:
  - Build tag `!windows && !darwin && !freebsd`.
  - `Default()` uses `Only(DefaultSpec())`.
- **Dependencies**: `runtime`, `cpuVariant()`, comparer logic.
- **Integration role**: Strict-ish default with compatibility expansion via `Only` (e.g., amd64→386, arm variant fallbacks).
- **Risks**: Expansion behavior may be broader than callers expect if they wanted exact match.
- **Study notes**: Baseline default path for Linux and other Unix-like OSes.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/defaults_windows.go`
- **Purpose**: Windows default platform with concrete OS build version.
- **Important symbols/config**:
  - `DefaultSpec()` pulls `major.minor.build` via `windows.RtlGetNtVersionNumbers()`.
  - `Default()` returns `windowsMatchComparer`.
- **Dependencies**: `golang.org/x/sys/windows`, runtime, Windows compatibility matcher.
- **Integration role**: Enables version-aware container/host compatibility matching on Windows.
- **Risks**: Windows versioning rules evolve; comparison correctness tied to companion compatibility logic.
- **Study notes**: Critical for Windows container image resolution correctness.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/errors.go`
- **Purpose**: Internal sentinel-style errors used across package internals.
- **Important symbols/config**: `errNotFound`, `errInvalidArgument`, `errNotImplemented` (unexported).
- **Dependencies**: stdlib `errors`.
- **Integration role**: Provides consistent error wrapping/classification without exposing API-level sentinels.
- **Risks**: Consumers cannot reliably `errors.Is` these sentinels outside package boundary.
- **Study notes**: Supports platform-specific code paths where some errors are build-conditional.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/platform_windows_compat.go`
- **Purpose**: Windows host/container version compatibility and Windows-specific match helpers.
- **Important symbols/config**:
  - `windowsOSVersion` struct + parser `getWindowsOSVersion`.
  - Release build constants (`rs5`, `ltsc2022`, `ltsc2025`, etc.).
  - `compatLTSCReleases` sorted list.
  - `checkWindowsHostAndContainerCompat` policy:
    - major/minor must match,
    - pre-WS2022 requires exact build,
    - WS2022+ allows range from previous LTSC to host build.
  - `windowsVersionMatcher`, `windowsMatchComparer`, `windowsStripFeaturesMatcher` (drops `win32k` feature for backward compatibility).
- **Dependencies**: `strings`, `strconv`, `slices`, OCI specs.
- **Integration role**: Defines real Windows compatibility semantics used by matcher/comparer flows.
- **Risks**:
  - Hardcoded LTSC list must be maintained for future releases.
  - Parsing failures silently become empty version (broad-match behavior).
- **Study notes**: Central file for understanding Windows-specific divergence from simple equality matching.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/platforms/platforms.go`
- **Purpose**: Main public API for parsing, formatting, normalizing, and matching platforms.
- **Important symbols/config**:
  - Types/interfaces: `Platform` alias, `Matcher`, internal `matcher`.
  - Constructors/utilities: `NewMatcher`, `Parse`, `ParseAll`, `MustParse`, `Format`, `FormatAll`, `Normalize`.
  - Regexes: `specifierRe`, `osRe` (supports `os(version+feature+...)` syntax).
  - OS option encoding/decoding (`%`, `+`, `(`, `)`, `/` escaping).
  - OS feature handling: parse, sort, dedupe, subset matching.
  - Windows-specific matcher wiring and `win32k` compatibility stripping.
- **Dependencies**: stdlib (`regexp`, `url`, `path`, `runtime`, `slices`, etc.), OCI specs, internal normalization/windows helpers.
- **Integration role**: Package core; most consumers interact through this file’s API surface.
- **Risks**:
  - Single-token parse path infers missing OS/arch from host runtime; can surprise in cross-build contexts.
  - Wildcards explicitly unsupported.
  - Behavior is sensitive to normalization tables and OS-feature ordering semantics.
- **Study notes**: Read alongside `database.go` and `compare.go`; together they define canonicalization + resolution policy end-to-end.

