# Research: sources/virtualization-containers/podman/pkg/domain/infra/abi/system_freebsd.go

Source group: `group-034706-fd79e569e96d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/quadlet.go`

**Purpose**
Implements ABI-layer Quadlet lifecycle: install (local/URL/multi-file), list, existence/print lookup, and remove with optional systemd reload. Also manages `.asset`/`.app` metadata files used to track grouped installs.

**Important symbols / configuration**
- `QuadletInstall`, `installQuadlet`: core install flow; supports replace/non-replace semantics and atomic temp-file rename when replacing.
- `.quadlets` support:
  - `parseMultiQuadletFile`
  - `extractFileNameFromSection` (`# FileName=<name>` required)
  - `detectQuadletType` from first recognized systemd section.
- Metadata helpers:
  - `appendLineToFile`, `readLinesFromFile`, `getAssetListFromFile`, `deleteAsset`, `buildAppMap`.
- List/remove helpers:
  - `getAllQuadletPaths`, `getQuadletServiceNameAndUnit`, `generateQuadletFilter`.
- Uses rootless-aware install/unit dirs via `systemdquadlet.GetInstallUnitDirPath` and `GetUnitDirs`.

**Dependencies**
- systemd DBus (`pkg/systemd`) for reload/status/stop.
- Quadlet parser and extension checks (`pkg/systemd/quadlet`, `pkg/systemd/parser`).
- Rootless/environment helpers.
- Filesystem primitives and `fileutils.ReflinkOrCopy`.

**Integration role**
Bridges CLI/API “quadlet” operations to filesystem + systemd state. It is a high-level coordinator across parsing, validation, unit status querying, and cleanup of grouped resources.

**Risks / edge cases**
- URL install uses `http.Get` without explicit status-code checks before copy.
- `assetFile` grouping state can be implicit and shared across loop iterations; behavior depends on first input item/type.
- `.app` reverse mapping overwrites on duplicate membership (`reverseMap[file]=app` last-wins).
- Remove flow mixes logical names and paths; careful with `options.All` and app-expansion interactions.
- Several best-effort deletes ignore errors (`os.Remove` in loops).

**Study notes**
Focus on:
1. Metadata contract: how `.asset` vs `.app` are written and consumed.
2. Multi-quadlet parsing constraints (`---` separators, required filename comment).
3. Remove behavior with running units (`Force`, stop result channel, reload conditions).

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/runtime.go`

**Purpose**
Defines lightweight engine structs for ABI domain operations and shared runtime pointers.

**Important symbols / configuration**
- `ImageEngine`, `ContainerEngine`, `SystemEngine` each wrap `*libpod.Runtime`.
- `FarmNode` caches platform/emulation data with `sync.Once`.
- Package-level `shutdownSync sync.Once`.

**Dependencies**
- `go.podman.io/podman/v6/libpod`
- `sync`

**Integration role**
Foundational type definitions used by all ABI method receivers across files.

**Risks / edge cases**
Minimal logic here; risks are mostly around concurrent initialization patterns elsewhere using `FarmNode` fields.

**Study notes**
Trace where `FarmNode.platforms.Do(...)` and `shutdownSync` are consumed in other files to understand lifecycle behavior.

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/secrets.go`

**Purpose**
Implements secret CRUD/list/exists for container engine via libpod secret manager, including default-driver option resolution.

**Important symbols / configuration**
- `SecretCreate`: reads input bytes, resolves defaults from runtime config, sets file-driver default path (`<secretsStorage>/filedriver`), stores secret, emits create event.
- `SecretInspect`: optional secret payload exposure (`ShowSecret`), partial-error behavior (collect “no such secret”).
- `SecretList`: filter pass-through via `utils.IfPassesSecretsFilter`.
- `SecretRm`: supports `All`, `Ignore`, per-item reports, emits remove events.
- `secretToReportWithData`: maps internal secret struct to API report.

**Dependencies**
- Common secrets package manager (`go.podman.io/common/pkg/secrets`)
- libpod events
- entities DTOs and domain filter utils

**Integration role**
ABI facade from API/CLI calls into secrets backend + event stream.

**Risks / edge cases**
- `SecretCreate` ignores `io.ReadAll` read error (`data, _ := ...`).
- Error classification in `SecretInspect` relies on substring `"no such secret"` for one path.
- `options.All` in remove appends to provided list (possible duplicates).

**Study notes**
Review backend `manager.Store/Delete/Lookup` semantics and id-vs-name resolution for precise user-visible behavior.

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/secrets_test.go`

**Purpose**
Unit test for report mapping helper `secretToReportWithData`.

**Important symbols / configuration**
- `Test_secretToReport` validates full field mapping:
  - IDs, timestamps, labels, driver, driver options, secret payload.
- Uses `testify/assert.Equalf`.

**Dependencies**
- `testing`, `time`, `testify/assert`, secrets/entities types.

**Integration role**
Guards ABI output format stability for secret inspection/list paths that use mapping helper.

**Risks / edge cases**
Single happy-path case only; no nil/empty/default behavior coverage.

**Study notes**
Add cases for zero `UpdatedAt`, nil labels/options, and empty `SecretData` to match runtime normalization behavior in `SecretInspect`.

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/system.go`

**Purpose**
Implements system-level ABI operations: info, prune, disk usage, reset/migrate/unshare/version/locks/check.

**Important symbols / configuration**
- `Info`: enriches host info with emulated arches and remote socket path/existence; rootless runtime-dir fallback logic.
- `SystemPrune`: orchestrates multi-resource pruning loop until stable (`found`), supports `External` mode constraints.
- `SystemDf`: aggregates image/container/volume disk stats.
- `Unshare`: runs command with userns-related env (`_CONTAINERS_USERNS_CONFIGURED`, graph/run roots), optional rootless netns wrapper.
- passthroughs: `Reset`, `Renumber`, `Migrate`, `Version`, `Locks`, `SystemCheck`.

**Dependencies**
- libpod runtime APIs, storage/directory sizing, prune report helpers, emulation registry, util/runtime-dir helpers.
- `os/exec` for unshare command.

**Integration role**
Central ABI entry for `podman system *` user-facing commands.

**Risks / edge cases**
- `SystemPrune` filter conversion only takes first value per key (`v[0]`).
- `Info` may return partial info with error when rootless runtime dir query fails.
- `SystemDf` can be expensive on large volume trees (`directory.Size` traversal).

**Study notes**
Understand prune loop termination and ordering (pods/containers/images/networks/volumes), since behavior differs from single-pass cleanup tools.

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/system_freebsd.go`

**Purpose**
FreeBSD-specific system ABI pieces.

**Important symbols / configuration**
- `defaultRunPath = "/var/run"`.
- `SetupRootless` is a no-op.

**Dependencies**
- Only `context`.

**Integration role**
Platform specialization paired with shared `system.go` and Linux-specific rootless setup file.

**Risks / edge cases**
No rootless-userns setup logic on FreeBSD by design; behavior divergence vs Linux is intentional.

**Study notes**
Compare with Linux implementation to understand which “system” behaviors are platform-conditioned.

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/system_linux.go`

**Purpose**
Linux-specific rootless/systemd/cgroup bootstrap via `SetupRootless`.

**Important symbols / configuration**
- `defaultRunPath = "/run"`.
- Handles:
  - non-systemd/container PID1 cgroup relocation (`MaybeMoveToSubCgroup` best-effort),
  - privileged fast-path (euid 0 + `CAP_SYS_ADMIN`),
  - joining pause process/userns (`TryJoinPauseProcess`, `TryJoinFromFilePaths`),
  - fallback userns creation (`BecomeRootInUserNS`),
  - optional move pause process to scope.
- Uses `cgroupMode` and `noMoveProcess` flags to tune behavior.

**Dependencies**
- cgroups/systemd/rootless/util/unshare/unix ESRCH detection.
- libpod running-container introspection for conmon pid files.

**Integration role**
Critical startup path for rootless Podman process behavior on Linux.

**Risks / edge cases**
- Multiple `os.Exit(ret)` control-flow exits; callers must expect re-exec semantics.
- If namespace join fails unexpectedly, returns high-severity “invalid internal status” error advising migrate/reboot.
- Heavy dependence on runtime env (systemd presence, capabilities, stale pid files).

**Study notes**
Map each branch to operational scenarios: root in container, existing rootless namespace, stale conmon state, fresh bootstrap.

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/trust.go`

**Purpose**
Implements image trust policy read/update operations and policy path resolution consistent with containers/image config semantics.

**Important symbols / configuration**
- `policyPathFromConfigfile` resolution order:
  1. explicit override arg,
  2. `SystemContext.SignaturePolicyPath`,
  3. `configfile.Read` with `CONTAINERS_POLICY_JSON` and implicit root handling.
- `ShowTrust`:
  - reads raw policy file,
  - optional parsed policy descriptions via `trust.PolicyDescription`,
  - registry dir path override support.
- `SetTrust`:
  - requires exactly one scope arg,
  - requires explicit `PolicyPath`,
  - writes entries through `trust.AddPolicyEntries`.

**Dependencies**
- `go.podman.io/image/v5/types`
- trust and storage configfile packages.

**Integration role**
ABI boundary for `podman image trust` workflows.

**Risks / edge cases**
- `SetTrust` rejects missing explicit `PolicyPath` even though read path can be auto-resolved elsewhere.
- `policyPathFromConfigfile` expects non-empty iterator result; defensive internal-error branch if empty.

**Study notes**
Check caller layers for how `PolicyPath` is supplied to avoid UX mismatch between show vs set flows.

---

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/volumes.go`

**Purpose**
Implements volume lifecycle and data operations: create/rm/inspect/list/prune/exists/mount/unmount/plugin reload/export/import.

**Important symbols / configuration**
- `VolumeCreate` composes `libpod.VolumeCreateOption` from entities opts (name/driver/labels/driver opts/UID/GID/ignore-if-exists).
- `VolumeRm`: supports `All`, `Ignore`, per-volume reports.
- `VolumeInspect`: partial errors for missing volumes, hard-fail for other errors.
- `VolumePrune`: filter normalization + generated filter funcs.
- `VolumeList`: filter map to libpod filters.
- Mount ops: `VolumeMounted`, `VolumeMount`, `VolumeUnmount`.
- Streaming ops: `VolumeExport` (`io.Copy` to output), `VolumeImport`.

**Dependencies**
- libpod volume APIs
- domain filters and volume-option parser
- prune report/entity DTOs

**Integration role**
Primary ABI bridge for `podman volume *` commands.

**Risks / edge cases**
- `VolumeMounted` intentionally swallows mount-count errors and returns false (`nilerr` comment indicates known tradeoff).
- `VolumeRm`/`All` may include duplicates if caller passes IDs plus `All`-derived list patterns elsewhere.
- Export/import rely on backend stream correctness; limited additional validation at ABI layer.

**Study notes**
Inspect `parse.VolumeOptions` and `filters.GenerateVolumeFilters` for accepted syntaxes and error shapes exposed to CLI/API.

