# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/osversion/platform_compat_windows.go

Source group: `group-032930-c78dca140de9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/osversion/osversion_windows.go`

**Purpose**
- Provides Windows OS version discovery utilities for `hcsshim` consumers.
- Exposes normalized version fields (`major.minor.build`) plus legacy packed `Version` value for backward compatibility.
- Adds `BuildRevision()` to read the Windows UBR (update build revision) from registry.

**Important symbols / configuration**
- `type OSVersion`: fields `Version`, `MajorVersion`, `MinorVersion`, `Build`.
- Package-level cache: `osv` + `once sync.Once` ensures one-time version probing.
- `Get() OSVersion`: calls `windows.RtlGetVersion()` and computes legacy packed `Version`.
- `Build() uint16`: convenience accessor for `Get().Build`.
- `String()` and deprecated `ToString()`.
- `BuildRevision()`: reads `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\UBR`.

**Dependencies**
- `golang.org/x/sys/windows` for `RtlGetVersion`.
- `golang.org/x/sys/windows/registry` for UBR lookup.
- `sync`, `fmt`.

**Integration role**
- Core runtime signal for Windows container logic that gates behavior on host/container build numbers.
- Feeds compatibility checks elsewhere in this package (notably against constants in `windowsbuilds.go` and logic in `platform_compat_windows.go`).

**Risks / edge cases**
- Correctness depends on app manifest note in comments; unmanifested apps may report misleading versions.
- `BuildRevision()` can fail on registry access permissions or missing key/value.
- `Version` bit-packing preserves old clients but can be misused if callers assume modern semantics.

**Study notes**
- Distinguish build (`20348`) vs revision (`1000`-style UBR).
- `sync.Once` avoids repeated syscall/registry cost and keeps stable process-level view.

---

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/osversion/platform_compat_windows.go`

**Purpose**
- Encodes host/container Windows version compatibility policy, including LTSC ABI compatibility behavior.

**Important symbols / configuration**
- `compatLTSCReleases`: sorted ascending list of stable ABI-compliant LTSC builds (`LTSC2022`, `LTSC2025`).
- `CheckHostAndContainerCompat(host, ctr OSVersion) bool`:
  - Requires matching major/minor.
  - For host build `< LTSC2022`, requires exact build match.
  - For newer hosts, allows a build range from inferred supported LTSC floor up to host build.

**Dependencies**
- Uses `OSVersion` type and LTSC constants from same package.
- No external imports in this file.

**Integration role**
- Decision function likely used before launching Windows containers to enforce supported host/image combinations.
- Bridges raw version data (`Get()`) with policy constants (`windowsbuilds.go`).

**Risks / edge cases**
- Logic assumes `compatLTSCReleases` remains sorted; incorrect ordering silently changes compatibility outcomes.
- Policy is hardcoded and must be updated as new LTSC releases arrive; stale constants can reject valid combos or allow unsupported ones.
- Strict major/minor equality may block scenarios if Microsoft policy evolves.

**Study notes**
- Key behavior: post-WS2022 hosts can run previous LTSC containers within computed bounds.
- The backward scan chooses the latest LTSC strictly less than host build.

---

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/osversion/windowsbuilds.go`

**Purpose**
- Central catalog of Windows client/server build-number constants and aliases (RS*, V*, LTSC*).

**Important symbols / configuration**
- Canonical build constants (examples): `RS1=14393`, `RS5=17763`, `LTSC2022=20348`, `LTSC2025=26100`.
- Alias pattern maps release marketing/version names to same build values (`V1607`, `LTSC2016`, etc.).
- Includes both client and server tracks, with comments documenting release identity.

**Dependencies**
- No imports; pure constant definition file.

**Integration role**
- Provides shared numeric anchors for compatibility checks and feature gating across the package.
- `platform_compat_windows.go` directly depends on `LTSC2022` / `LTSC2025`.

**Risks / edge cases**
- Time-sensitive data: new Windows releases require updates to avoid policy drift.
- Alias-heavy structure can confuse consumers if they treat aliases as distinct versions.
- Any incorrect constant value propagates widely to compatibility decisions.

**Study notes**
- Treat this file as source of truth for build IDs in this vendored module.
- When updating compatibility logic, update this constant map first, then adjust LTSC policy lists.

