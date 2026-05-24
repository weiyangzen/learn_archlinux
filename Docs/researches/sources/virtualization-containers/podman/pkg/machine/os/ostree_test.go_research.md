# Research: sources/virtualization-containers/podman/pkg/machine/os/ostree_test.go

Source group: `group-034748-f1d9ed2858a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/machine/os/bootc.go`

**Purpose**
- Models `bootc status --format json` output and provides helpers to read current booted OS image/version metadata and local OSTree-backed image digest.

**Important symbols/configuration**
- `BootcHost` and nested structs (`bootcStatus`, `bootEntry`, `imageStatus`, etc.) mirror bootc JSON schema.
- `GetBootedImageRef()` and `GetBootedOSTreeChecksum()` safely expose active booted fields.
- `getLocalOSOCIInfo()` parses booted image ref and semver tag; requires a tagged image (`reference.NamedTagged`).
- `getLocalOsImageDigest()` shells out to `ostree container image metadata --repo /ostree/repo docker://...` and parses manifest config digest.
- `newBootcHost()` shells out to `sudo bootc status --format json`.

**Dependencies**
- External CLIs: `sudo`, `bootc`, `ostree`.
- Libraries: `semver`, OCI/image manifest parsing (`go.podman.io/image`, `opencontainers/*`), `logrus`.

**Integration role**
- Feeds OSTree upgrade logic with authoritative host state: current booted image ref, version tag, and local digest.
- Bridges host runtime state (CLI JSON) into typed data for decision logic.

**Risks**
- Hard dependency on command availability/privileges (`sudo` non-interactive assumptions).
- Schema drift in bootc JSON can break unmarshal silently/partially.
- Version inference from tag can fail for non-semver tags.
- Digest retrieval assumes OSTree repo path and manifest media type expectations.

**Study notes**
- Core path: `newBootcHost()` -> `getLocalOSOCIInfo()` + `getLocalOsImageDigest()`.
- Check how nil boot entries are handled before consuming nested fields.


## `sources/virtualization-containers/podman/pkg/machine/os/config.go`

**Purpose**
- Defines cross-implementation OS management interface and shared option/output DTOs.

**Important symbols/configuration**
- Build tag: `//go:build amd64 || arm64`.
- `Manager` interface: `Apply(image, opts)` and `Upgrade(ctx, opts)`.
- `UpgradeOptions`: machine/client semver, `DryRun`, output `Format`.
- `UpgradeOutput` JSON shape with `Host` and `Machine`, including digest fields and `InBandUpgradeAvailable`.

**Dependencies**
- `context`, `semver`, OCI digest type.

**Integration role**
- Contract layer used by both external machine controller (`MachineOS`) and in-guest OSTree implementation (`OSTree`).

**Risks**
- Interface is minimal; behavior differences (output/restart semantics) are enforced by convention, not type system.
- Version semantics rely on consistent caller population of `UpgradeOptions`.

**Study notes**
- Useful anchor for understanding expected upgrade output and option flow across implementations.


## `sources/virtualization-containers/podman/pkg/machine/os/machine_os.go`

**Purpose**
- Host-side manager that executes OS apply/upgrade inside VM via SSH and optionally restarts VM.

**Important symbols/configuration**
- `MachineOS` fields: VM config/provider, VM name, `Restart` toggle.
- `Apply()` runs `podman machine os apply <image>` inside guest via `machine.LocalhostSSHShellForceTerm`.
- `Upgrade()` runs `podman machine os upgrade --host-version=<client>` with optional `-n` and `-f`.
- Restart behavior: stop/start through `shim` when `Restart` and not dry-run/format-only.

**Dependencies**
- Internal Podman machine packages: `machine`, `shim`, `vmconfigs`.
- SSH execution path and provider lifecycle controls.

**Integration role**
- Orchestration boundary between local Podman CLI/runtime and guest OS manager implementation.

**Risks**
- Tight coupling to SSH connectivity/credentials and guest command availability.
- `isDryRun` forced true when `Format` set; restart suppression depends on this subtle rule.
- Restart failures can leave VM in stopped/intermediate state.

**Study notes**
- Read with `OSTree.Upgrade()` to see end-to-end: host sends command, guest performs policy/action.


## `sources/virtualization-containers/podman/pkg/machine/os/ostree.go`

**Purpose**
- In-guest OSTree/bootc implementation of OS apply/upgrade logic, including version-gated and in-band digest-based update checks.

**Important symbols/configuration**
- Build tag: `//go:build amd64 || arm64`.
- `OSTree.Apply()`: parses image input transport via `parseApplyInput`, executes `sudo bootc switch [--transport ...]`.
- `Upgrade()` decision tree:
  - Build host/machine info from `UpgradeOptions`.
  - Load local bootc status (`newBootcHost`), parse origin image/version.
  - `compareMajorMinor(client, machine)` drives behavior:
    - client older than machine: error.
    - same major/minor: require origin version alignment; check in-band digest update via `checkInBandUpgrade`.
    - client newer: switch to origin repo with machine major.minor tag.
  - `Format` outputs JSON (`printJSON`) and exits before action.
  - Non-dry-run executes `sudo bootc upgrade` or `sudo bootc switch <ref>`.
- `checkInBandUpgrade()` pulls remote manifest list/image and compares config digest with local.
- `parseApplyInput()` normalizes accepted transports (`registry`, `docker`, `oci`, `oci-archive`, `containers-storage`) and path/reference extraction.

**Dependencies**
- Bootc/ostree CLIs, image transport stack (`go.podman.io/image/v5`), semver, digest, logging.

**Integration role**
- Core policy engine for machine OS lifecycle; consumed indirectly through SSH by `MachineOS`.

**Risks**
- Heavy reliance on remote registry/manifests and transport parsing edge cases.
- Assumes tag naming strategy (`major.minor`) for out-of-band alignment.
- Early-return formatting path may surprise callers expecting action + formatted status.
- Privilege requirement (`sudo`) and network access for in-band check.

**Study notes**
- Most critical logic is version/digest gating in `Upgrade()`.
- Transport parsing order is intentionally sensitive; tests encode accepted permutations.


## `sources/virtualization-containers/podman/pkg/machine/os/ostree_test.go`

**Purpose**
- Unit coverage for version comparison helper and image transport parsing normalization.

**Important symbols/configuration**
- `Test_compareMajorMinor` verifies patch-insensitive compare behavior across major/minor changes and zero versions.
- `Test_parseApplyInput` table-tests many valid/invalid transport forms:
  - bare/`docker://`/`registry://` refs (tag and digest),
  - `oci:` and `oci-archive:` paths with/without ref suffixes,
  - `containers-storage:` including graph-root syntax,
  - invalid transport names.

**Dependencies**
- `testing`, `semver`.

**Integration role**
- Regression safety for two high-impact helpers used by apply/upgrade command construction.

**Risks**
- No tests for command execution side effects or upgrade decision tree.
- Parser behavior tied to external transport parser behavior (`alltransports.ParseImageName`) may still change underneath.

**Study notes**
- Use these tests as executable spec for accepted input grammar and expected transport normalization behavior.

