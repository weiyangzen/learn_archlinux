# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/platform_windows_compat.go

Source group: `group-033240-915e133fc2fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/.gitattributes`
- **Purpose:** Enforces LF line endings for all `*.go` files in this vendored module.
- **Important config:** `*.go text eol=lf`.
- **Dependencies:** Git attributes engine.
- **Integration role:** Prevents cross-platform line-ending drift that can cause noisy diffs or tooling issues.
- **Risks:** Non-Go files are not constrained here; line-ending policy is partial.
- **Study notes:** Typical hygiene file for vendored Go code consistency.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/.golangci.yml`
- **Purpose:** Defines lint policy for `containerd/platforms`.
- **Important config:** Enables correctness/security/style linters (`gosec`, `staticcheck`, `govet`, `copyloopvar`, etc.); disables `errcheck`; timeout `5m`; excludes non-core dirs.
- **Dependencies:** `golangci-lint` and listed linters.
- **Integration role:** Encodes maintainers’ quality baseline; useful signal when mirroring upstream behavior.
- **Risks:** `errcheck` disabled can allow dropped errors; excluded dirs reduce lint coverage by design.
- **Study notes:** Strong emphasis on static correctness and modernization, lighter on strict error-check enforcement.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/LICENSE`
- **Purpose:** Apache-2.0 license terms for this package.
- **Important symbols/config:** Standard Apache 2.0 grants, patent clause, redistribution conditions, warranty disclaimer.
- **Dependencies:** Legal compliance processes in downstream distributions.
- **Integration role:** Governs reuse/modification in Moby vendor tree.
- **Risks:** If modified/redistributed, NOTICE/attribution obligations must still be respected.
- **Study notes:** No code behavior impact; compliance artifact.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/README.md`
- **Purpose:** High-level package intent and user-facing specifier model.
- **Important symbols/config:** Specifier syntax: `<os>|<arch>|<os>/<arch>[/<variant>]`.
- **Dependencies:** OCI image-spec platform definition; containerd project governance docs.
- **Integration role:** Conceptual contract for parsing/matching behavior implemented in code.
- **Risks:** README examples can lag code edge cases (not uncommon in vendor snapshots).
- **Study notes:** Good primer before reading `platforms.go` and `compare.go`.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/compare.go`
- **Purpose:** Platform matcher/comparer implementations plus compatibility downgrade vectors.
- **Important symbols/config:**
- `MatchComparer` (`Match` + `Less`).
- `platformVector()` compatibility expansion rules (amd64→older variants→386; arm fallback ladder; arm64 v8/v9 mapping + arm fallback).
- `arm64variantToVersion` table encodes v9→v8 compatibility windows.
- Constructors: `Only`, `OnlyStrict`, `Ordered`, `Any`, global `All`.
- **Dependencies:** `specs.Platform`, `NewMatcher`, `Normalize`, `strconv`, `strings`.
- **Integration role:** Core selection/sorting behavior when choosing best image/runtime platform match.
- **Risks:** Unknown `arm64` variant empties vector after reset, making `Only(...)` effectively match nothing; behavior may surprise callers.
- **Study notes:** `Only` is compatibility-aware; `OnlyStrict` is exact-normalized matching and safer for strict policy paths.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/cpuinfo.go`
- **Purpose:** Lazy, cached ARM CPU variant discovery entrypoint.
- **Important symbols/config:** `cpuVariantValue`, `cpuVariantOnce`, `cpuVariant()`.
- **Dependencies:** `runtime`, `sync.Once`, `isArmArch`, platform-specific `getCPUVariant()`, `containerd/log`.
- **Integration role:** Supplies ARM variant into defaults/parsing normalization behavior.
- **Risks:** On detection errors it logs and returns empty variant, which can silently degrade specificity.
- **Study notes:** Cache is process-wide and immutable after first resolution.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/cpuinfo_linux.go`
- **Purpose:** Linux-specific ARM variant detection from `/proc/cpuinfo` with syscall fallback.
- **Important symbols/config:**
- `getMachineArch()` via `unix.Uname`.
- `getCPUInfo(pattern)` scanner-based field extraction.
- `getCPUVariantFromArch()`, `getCPUVariant()` normalization (`v8`, `v7`, etc.).
- Raspberry Pi v6 quirk handling.
- **Dependencies:** `golang.org/x/sys/unix`, `/proc/cpuinfo`, `runtime`, internal sentinel errors.
- **Integration role:** Most detailed variant detection path; influences `DefaultSpec` and parse inference.
- **Risks:**
- `arch[0:4]` slicing before length guard can panic on short strings.
- `strings.Split(line, ":")` may truncate multi-colon values.
- Reliance on `/proc/cpuinfo` formatting.
- **Study notes:** Fallback strategy explicitly targets emulated ARM-on-x86 scenarios.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/cpuinfo_other.go`
- **Purpose:** Non-Linux ARM variant detection fallback.
- **Important symbols/config:** `getCPUVariant()` with OS-conditional heuristics:
- Windows/Darwin: `arm64→v8`, `arm→v7`.
- FreeBSD: only `arm64→v8`; others unknown.
- Else: `errNotImplemented`.
- **Dependencies:** `runtime`, `fmt`, internal errors.
- **Integration role:** Keeps API working cross-platform when Linux probing is unavailable.
- **Risks:** Coarse mapping; many ARM variants become `unknown`.
- **Study notes:** Prioritizes portability over precision outside Linux.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/database.go`
- **Purpose:** Fast known-OS/known-arch checks and normalization routines.
- **Important symbols/config:** `isKnownOS`, `isKnownArch`, `isArmArch`, `normalizeOS`, `normalizeArch`.
- **Dependencies:** `runtime`, `strings`.
- **Integration role:** Shared canonicalization layer used by parser/matcher/default logic.
- **Risks:** Static lists can drift from newer Go architectures/OSes if upstream not refreshed.
- **Study notes:** Encodes key aliases (`macos→darwin`, `x86_64→amd64`, `armel→arm/v6`, arm64 v8 default variant collapse).

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/defaults.go`
- **Purpose:** Thin helpers for default platform as string and strict matcher.
- **Important symbols/config:** `DefaultString()`, `DefaultStrict()`.
- **Dependencies:** `DefaultSpec()`, `FormatAll`, `OnlyStrict`.
- **Integration role:** Convenience APIs for callers needing local-platform defaults.
- **Risks:** Behavior varies by build-target-specific `DefaultSpec` implementations.
- **Study notes:** No platform logic here; delegates entirely.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/defaults_darwin.go`
- **Purpose:** Darwin-specific default platform/matcher behavior.
- **Important symbols/config:** `DefaultSpec()` uses `runtime` + `cpuVariant`; `Default()` prefers darwin, then linux same arch.
- **Dependencies:** `specs.Platform`, `Ordered`, `runtime`.
- **Integration role:** Enables darwin host resolution with linux secondary match path.
- **Risks:** Linux-on-darwin compatibility assumption may not hold uniformly across environments.
- **Study notes:** Distinct from generic Unix path by adding ordered fallback.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/defaults_freebsd.go`
- **Purpose:** FreeBSD-specific default platform/matcher behavior.
- **Important symbols/config:** `DefaultSpec()` + `Default()` ordering FreeBSD first, Linux second, same arch/variant.
- **Dependencies:** `runtime`, `cpuVariant`, `Ordered`, `specs.Platform`.
- **Integration role:** Similar dual-platform preference model as Darwin.
- **Risks:** Linux fallback may over-advertise practical compatibility depending on runtime stack.
- **Study notes:** Mirrors darwin pattern more closely than generic Unix.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/defaults_unix.go`
- **Purpose:** Default behavior for non-Windows, non-Darwin, non-FreeBSD builds.
- **Important symbols/config:** `DefaultSpec()` from runtime + `cpuVariant`; `Default()` = `Only(DefaultSpec())`.
- **Dependencies:** `runtime`, `specs.Platform`, `Only`.
- **Integration role:** Main path for Linux and other Unix-like systems; applies compatibility-expanding matching.
- **Risks:** `Only` may broaden matching (e.g., amd64→386, ARM ladders), which may be undesirable in strict contexts.
- **Study notes:** Use `DefaultStrict()` when expansion is not acceptable.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/defaults_windows.go`
- **Purpose:** Windows-specific default platform with explicit OS build version.
- **Important symbols/config:** `DefaultSpec()` reads `major.minor.build` via `windows.RtlGetNtVersionNumbers`; `Default()` wraps matcher in `windowsMatchComparer`.
- **Dependencies:** `golang.org/x/sys/windows`, `fmt`, `runtime`, `NewMatcher`.
- **Integration role:** Enables Windows container host/container version-aware matching.
- **Risks:** Correctness tied to Windows versioning semantics and API behavior.
- **Study notes:** Only target with explicit OSVersion capture in default spec.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/errors.go`
- **Purpose:** Internal sentinel-like errors for package-local control flow.
- **Important symbols/config:** `errNotFound`, `errInvalidArgument`, `errNotImplemented`.
- **Dependencies:** stdlib `errors`.
- **Integration role:** Shared error vocabulary across parser and CPU detection paths.
- **Risks:** Not exported; downstream cannot reliably `errors.Is` against these unless wrapping text only.
- **Study notes:** Comment clarifies intentional non-export despite mirroring containerd errdefs semantics.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/platform_windows_compat.go`
- **Purpose:** Windows host/container OS compatibility model and Windows-specific sort behavior.
- **Important symbols/config:**
- `windowsOSVersion` struct and parser `getWindowsOSVersion`.
- Build constants (`rs5`, `ltsc2022`, `ltsc2025`, etc.).
- `compatLTSCReleases` ordered list.
- `checkWindowsHostAndContainerCompat()` compatibility algorithm.
- `windowsVersionMatcher` and `windowsMatchComparer.Less()` (prefers higher matching OSVersion).
- **Dependencies:** `strconv`, `strings`, `specs.Platform`.
- **Integration role:** Critical to realistic Windows image selection beyond exact version equality.
- **Risks:**
- Compatibility policy is hardcoded and must be updated for new Windows releases.
- Empty/invalid parsed versions degrade to permissive match behavior.
- **Study notes:** Key file for understanding why Windows matching differs from other OSes.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/platforms/platforms.go`
- **Purpose:** Core API: parse, normalize, format, and match platform specifiers.
- **Important symbols/config:**
- Regex validators: `specifierRe`, `osAndVersionRe`.
- Types/interfaces: `Platform` alias, `Matcher`, internal `matcher`.
- Constructors/utilities: `NewMatcher`, `Parse`, `ParseAll`, `MustParse`, `Format`, `FormatAll`, `Normalize`.
- OSVersion syntax support: `windows(10.0.x)/amd64`.
- **Dependencies:** `opencontainers/image-spec/specs-go/v1`, `runtime`, `path`, `regexp`, `strings`, `strconv`, Windows matcher helpers.
- **Integration role:** Entry point used by higher-level tooling (image resolution, runtime selection) to convert user input into canonical match logic.
- **Risks:**
- Wildcards explicitly unsupported.
- Single-token parse depends on known OS/arch tables and host inference.
- Windows path has backward-compat wrapper behavior that is partly noted as legacy in comments.
- **Study notes:** This is the central file; pair with `compare.go` to understand strict vs compatibility-expanded matching behavior.

