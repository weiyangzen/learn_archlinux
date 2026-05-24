# Research: sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/platform_windows_compat.go

Source group: `group-027636-33cb0e5d59f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/.gitattributes`
- **Purpose:** Enforces line-ending behavior for Go source in this vendored module.
- **Important config:** `*.go text eol=lf` forces LF normalization for `.go` files.
- **Integration role:** Prevents cross-platform CRLF/LF churn in vendor diffs and reproducible builds.
- **Risks:** Non-Go files are not covered here; mixed EOL can still appear elsewhere.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/.golangci.yml`
- **Purpose:** Lint/format policy for the `platforms` module.
- **Important config:** Enables `copyloopvar`, `dupword`, `gosec`, `misspell`, `nolintlint`, `revive`, `unconvert`; disables `errcheck`; uses relaxed generated-code exclusions; enables `gofmt` + `goimports`.
- **Dependencies:** `golangci-lint` v2 config schema and bundled linters/formatters.
- **Integration role:** Governs contributor quality gates upstream; useful when re-vendoring/updating.
- **Risks:** `errcheck` disabled can allow unchecked errors; generated exclusions may hide issues.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/LICENSE`
- **Purpose:** Apache-2.0 license text for this vendored dependency.
- **Important terms:** Permissive use/redistribution, patent grant, NOTICE retention, “AS IS” warranty disclaimer.
- **Integration role:** Defines legal obligations for redistribution/modification in Buildah’s vendor tree.
- **Risks:** Downstream redistribution must preserve required notices and license text.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/README.md`
- **Purpose:** High-level package intent: format/normalize/match OCI container platforms.
- **Important concepts:** User-facing “specifier” syntax (`<os>|<arch>|<os>/<arch>[/<variant>]`) and inference behavior.
- **Dependencies:** OCI image-spec platform model; containerd project governance/contribution docs.
- **Integration role:** Explains why APIs accept shorthand platform input and normalize it.
- **Study notes:** Good primer before reading parser/matcher internals in `platforms.go` and `compare.go`.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/compare.go`
- **Purpose:** Implements platform matching + ordering strategies (`MatchComparer`).
- **Important symbols:** `Only`, `OnlyStrict`, `OnlyOS`, `Ordered`, `Any`, `All`; `platformVector`; `arm64variantToVersion`; comparer structs (`orderedPlatformComparer`, `anyPlatformComparer`, etc.).
- **Dependencies:** `specs.Platform` (OCI), `Normalize`, `NewMatcher`, Windows version matcher hooks.
- **Integration role:** Core selection logic for choosing best image/runtime platform match, including fallback chains (`amd64 -> older vN -> 386`, `arm/arm64` variant downgrades).
- **Risks:** ARM/ARM64 compatibility table is hardcoded and can age; ordering semantics depend on sorted/deduped `OSFeatures`.
- **Study notes:** `Only` is permissive compatibility; `OnlyStrict` is exact; `OnlyOS` enforces OS-family match then ranks architecture fitness.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/cpuinfo.go`
- **Purpose:** Lazy, cached CPU variant detection entrypoint.
- **Important symbols:** `cpuVariantValue`, `cpuVariantOnce`, `cpuVariant()`.
- **Dependencies:** `runtime`, `sync.Once`, `isArmArch`, platform-specific `getCPUVariant()`, `github.com/containerd/log`.
- **Integration role:** Supplies ARM variant used by defaults/normalization.
- **Risks:** Detection failures are logged and return empty variant, which may reduce match precision.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/cpuinfo_linux.go`
- **Purpose:** Linux ARM variant detection using `/proc/cpuinfo` with uname fallback.
- **Important symbols:** `getMachineArch`, `getCPUInfo`, `getCPUVariantFromArch`, `getCPUVariant`.
- **Dependencies:** `/proc/cpuinfo`, `golang.org/x/sys/unix.Uname`, runtime architecture quirks.
- **Integration role:** Produces canonical ARM variant strings (`v8`, `v7`, etc.) used by default platform selection.
- **Risks:** `arch[0:4]` is sliced before length guard in `getCPUVariantFromArch`, which can panic on unexpectedly short strings; parsing assumptions on `/proc/cpuinfo` format are Linux-kernel dependent.
- **Study notes:** Includes Raspberry Pi ARMv6 misreport workaround and emulation fallback path.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/cpuinfo_other.go`
- **Purpose:** Non-Linux fallback ARM variant detection.
- **Important symbols:** `getCPUVariant` with `runtime.GOOS/GOARCH` switch.
- **Dependencies:** `runtime`, shared `errNotImplemented`.
- **Integration role:** Keeps behavior defined on Windows/Darwin/FreeBSD without `/proc/cpuinfo`.
- **Risks:** Many variants unresolved (`unknown` or not implemented), so matching can be less specific off Linux.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/database.go`
- **Purpose:** Fast normalization/known-value helpers for OS and architecture.
- **Important symbols:** `isKnownOS`, `isArmArch`, `isKnownArch`, `normalizeOS`, `normalizeArch`.
- **Dependencies:** `runtime.GOOS` defaults, string normalization rules.
- **Integration role:** Used by parser and matcher canonicalization pipeline.
- **Risks:** Generated tables/rules can drift from newer Go arch/OS additions; normalization policy choices (e.g., default `arm -> v7`) may surprise callers.
- **Study notes:** Critical for understanding why user input like `x86_64`, `armhf`, `macos` becomes canonical forms.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/defaults.go`
- **Purpose:** Generic wrappers around platform defaults.
- **Important symbols:** `DefaultString()`, `DefaultStrict()`.
- **Dependencies:** `DefaultSpec`, `FormatAll`, `OnlyStrict` (implemented across OS-specific files).
- **Integration role:** Convenience API for callers that need current-host platform in string or strict matcher form.
- **Risks:** Behavior inherits OS-specific `DefaultSpec` differences.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/defaults_darwin.go`
- **Purpose:** Darwin-specific default platform behavior.
- **Important symbols:** `DefaultSpec`, `Default`.
- **Dependencies:** `runtime`, `cpuVariant`, OCI `specs.Platform`.
- **Integration role:** Prefers native Darwin platform, then adds Linux same-arch fallback in matcher order.
- **Risks:** Assumption about Linux binary support (`runu/LKL`) may not hold uniformly across environments.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/defaults_freebsd.go`
- **Purpose:** FreeBSD-specific default platform behavior.
- **Important symbols:** `DefaultSpec`, `Default`.
- **Dependencies:** `runtime`, `cpuVariant`, OCI `specs.Platform`.
- **Integration role:** Similar to Darwin: native first, then Linux same-arch fallback.
- **Risks:** Linux fallback depends on runtime compatibility layer availability/config.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/defaults_unix.go`
- **Purpose:** Default behavior for non-Windows, non-Darwin, non-FreeBSD builds.
- **Important symbols:** `DefaultSpec`, `Default`.
- **Dependencies:** `runtime`, `cpuVariant`, `Only`.
- **Integration role:** Uses compatibility-aware `Only(DefaultSpec())` matching on typical Unix/Linux targets.
- **Risks:** `Only` may match compatible sub-platforms (not strict exact match), which is intentional but broader.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/defaults_windows.go`
- **Purpose:** Windows default platform with explicit OS version capture.
- **Important symbols:** `DefaultSpec` (uses `RtlGetNtVersionNumbers`), `Default` (returns `windowsMatchComparer`).
- **Dependencies:** `golang.org/x/sys/windows`, runtime arch/OS, CPU variant helper.
- **Integration role:** Ensures Windows image matching considers host/container version compatibility.
- **Risks:** Correctness depends on Windows compatibility rules in companion file.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/errors.go`
- **Purpose:** Internal sentinel-style errors for package logic.
- **Important symbols:** `errNotFound`, `errInvalidArgument`, `errNotImplemented`.
- **Dependencies:** `errors` stdlib only.
- **Integration role:** Shared error semantics across parsing, CPU detection, and OS-specific branches.
- **Risks:** Unexported by design; external callers only see wrapped/contextual errors.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/platform_windows_compat.go`
- **Purpose:** Windows container/host version compatibility model + Windows-specific matcher helpers.
- **Important symbols:** `windowsOSVersion`, build constants (`ltsc2022`, `ltsc2025`, etc.), `compatLTSCReleases`, `checkWindowsHostAndContainerCompat`, `getWindowsOSVersion`, `windowsVersionMatcher`, `windowsMatchComparer`, `windowsStripFeaturesMatcher`.
- **Dependencies:** `slices`, `strconv`, `strings`, OCI `specs.Platform`.
- **Integration role:** Enforces version-aware matching and ordering for Windows images; preserves backward compatibility by stripping `win32k` feature during match.
- **Risks:** Hardcoded release build list can become stale as new LTSC/annual releases ship; parser accepts only `major.minor.build...` style strings.
- **Study notes:** Matching is major/minor strict, then build-range logic for newer LTSC ABI compatibility.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/platforms/platforms.go`
- **Purpose:** Main public API for parsing, formatting, normalizing, and matching platform specs.
- **Important symbols:** `Matcher`, `NewMatcher`, `Parse`, `ParseAll`, `MustParse`, `Format`, `FormatAll`, `Normalize`, OS-option encode/decode helpers, regex validators.
- **Dependencies:** OCI `specs.Platform`, runtime defaults, `slices` utilities, URL/path/string parsing.
- **Integration role:** Entry point used by higher layers (image resolution/runtime selection) to turn user input into canonical platform match logic.
- **Risks:** Wildcards intentionally unsupported; single-token specifiers rely on known OS/arch sets (can reject newer names until updated); Windows matcher behavior includes backward-compat shims that may be subtle.
- **Study notes:** Key behaviors to remember: OS/arch inference for 1-part specifiers, sorted/deduped `OSFeatures`, and percent-encoding for OS version/features in `FormatAll`/`Parse`.

