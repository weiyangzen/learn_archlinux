# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/osversion/platform_compat_windows.go

Source group: `group-028687-5fab499ef931`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/osversion/osversion_windows.go`

**Purpose**
- Windows-specific OS version probe utilities for `hcsshim` consumers.
- Provides cached host version retrieval, string formatting, and build revision lookup from registry.

**Important symbols / configuration**
- `type OSVersion`:
  - `MajorVersion`, `MinorVersion`, `Build` (structured fields used by compat logic).
  - `Version` (legacy packed `uint32` for backward compatibility: `build<<16 | minor<<8 | major`).
- Global cache:
  - `var osv OSVersion`, `var once sync.Once` ensures one-time `RtlGetVersion` call.
- `Get() OSVersion`:
  - Uses `windows.RtlGetVersion()`.
  - Comment warns app manifest affects reported version accuracy.
- `Build() uint16`: convenience wrapper (`Get().Build`).
- `String()` / deprecated `ToString()`: stable formatting (`major.minor.build`).
- `BuildRevision() (uint32, error)`:
  - Reads `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\UBR`.

**Dependencies**
- Stdlib: `fmt`, `sync`.
- External: `golang.org/x/sys/windows`, `golang.org/x/sys/windows/registry`.

**Integration role**
- Foundational source of host/container Windows build metadata used elsewhere in compatibility checks.
- `BuildRevision` adds patch-level detail not in `Build` field (build vs UBR revision split).

**Risks / caveats**
- Manifest-dependent version reporting can mislead compat decisions if binary is not properly manifested.
- `BuildRevision` requires registry access; fails on permission/environment issues.
- `Version` packing preserves old clients but may be misused as semantic version.

**Study notes**
- Distinguish:
  - `Build` (base build, e.g., `20348`)
  - `UBR` revision (e.g., trailing `.1000` in `10.0.20348.1000`).
- `sync.Once` means runtime changes won’t be observed after first call.

---

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/osversion/platform_compat_windows.go`

**Purpose**
- Encodes host/container Windows build compatibility policy, including LTSC stable ABI behavior.

**Important symbols / configuration**
- `compatLTSCReleases = []uint16{LTSC2022, LTSC2025}`:
  - Must remain ascending.
  - Drives “previous LTSC supported on newer LTSC hosts” window.
- `CheckHostAndContainerCompat(host, ctr OSVersion) bool`:
  1. Requires equal major/minor.
  2. If host build `< LTSC2022`, requires exact build match.
  3. If host build `>= LTSC2022`, allows container builds in `[supportedLTSCRelease, host.Build]`, where `supportedLTSCRelease` is the latest LTSC lower than host (or `LTSC2022` default).

**Dependencies**
- Internal only: `OSVersion` type and LTSC constants from same package.

**Integration role**
- Central gate for runtime scheduling/validation of Windows container images against host OS.
- Encapsulates policy from Microsoft version compatibility guidance.

**Risks / caveats**
- Correctness depends on keeping `compatLTSCReleases` updated and sorted.
- Logic intentionally build-centric; ignores revision (`UBR`) nuance.
- Major/minor strictness may reject scenarios that future platform policy might permit.

**Study notes**
- Key behavioral pivot is `LTSC2022`.
- For LTSC host builds, algorithm effectively opens compatibility back to previous LTSC baseline.

---

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/osversion/windowsbuilds.go`

**Purpose**
- Canonical constant map of Windows client/server build numbers and aliases used across compatibility logic.

**Important symbols / configuration**
- Build constants from `RS1=14393` through `LTSC2025=26100`.
- Alias pattern:
  - Codename/version aliases (`RS1`, `V1607`, etc.).
  - LTSC aliases (`LTSC2016`, `LTSC2019`, `LTSC2022`, `LTSC2025`).
- Newer anchors used by compat code:
  - `LTSC2022` (`20348`)
  - `LTSC2025` (`26100`)

**Dependencies**
- No imports; pure constants module.

**Integration role**
- Shared vocabulary for OS build comparisons in `osversion` package and downstream Windows container compatibility checks.
- Reduces magic numbers in policy code.

**Risks / caveats**
- Staleness risk as Windows releases evolve; missing constants can block policy updates.
- Alias proliferation can confuse if consumers mix naming schemes inconsistently.

**Study notes**
- Treat this file as source-of-truth lookup table for build thresholds.
- `platform_compat_windows.go` directly depends on LTSC constants defined here.

