# Research: sources/virtualization-containers/moby/internal/testutil/environment/protect_others.go

Source group: `group-032767-94b369f0952b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/internal/testutil/environment/clean.go`

**Purpose**
- Implements post-test environment cleanup for Docker integration tests.
- Removes non-protected containers/images/volumes/networks/plugins to reduce test cross-contamination.

**Important symbols / behavior**
- `(*Execution).Clean(ctx, t)`: orchestration entrypoint; starts OTEL span `CleanupEnvironment`; cleanup order is unpause -> containers -> images -> volumes -> networks -> (linux only) plugins + bridge restore.
- `unpauseAllContainers` / `getPausedContainers`: pre-step to avoid removal failures on paused containers.
- `deleteAllContainers`: force-removes containers not in `protectedElements.containers`; tolerates NotFound and `"is already in progress"`.
- `deleteAllImages` + `removeImage`: removes by ID or tag/digest via `tagsFromImageSummary`; force remove; tolerates NotFound.
- `deleteAllNetworks`: preserves built-ins (`bridge`, `none`, `host`) and Windows `nat`.
- `deleteAllPlugins`: skips when plugin APIs are unimplemented (`IsNotImplemented`, e.g. some EE setups).

**Dependencies**
- Docker client sub-interfaces (`ContainerAPIClient`, `ImageAPIClient`, etc.).
- `containerd/errdefs` for error classification.
- OTEL tracer.
- `gotest.tools/assert` for test-fatal checks.
- `restoreDefaultBridge` from linux-specific companion file.

**Integration role**
- Works with `protect.go` maps (`protectedElements`) populated before tests.
- Serves as teardown counterpart to `ProtectAll`.

**Risks / edge cases**
- String match on error text `"is already in progress"` is brittle.
- Aggressive `Force` deletion may hide lifecycle bugs in tests.
- Cleanup failures stop via assertions; can cascade into noisy suite failures.
- Platform branching is subtle: windows process isolation path differs from hyperv handling.

**Study notes**
- Key invariant: anything created during test must be either explicitly protected or removable by this pass.
- Cleanup order matters (unpause first, bridge restore last on Linux).

---

## FILE: `sources/virtualization-containers/moby/internal/testutil/environment/environment.go`

**Purpose**
- Defines the test execution context (`Execution`) and daemon capability/environment helpers.

**Important symbols / configuration**
- `type Execution`: holds API client, daemon info/version, platform defaults, and protected state.
- `New` / `FromClient`: client creation + API negotiation (`Ping(...NegotiateAPIVersion: true)`), then daemon `Info` and `ServerVersion`.
- `getPlatformDefaults(info)`: platform-specific defaults:
  - Linux: base image `scratch`, slash-normalized daemon paths.
  - Windows: default base image `mcr.microsoft.com/windows/servercore:ltsc2022`, overridable by `WINDOWS_BASE_IMAGE` and optional `WINDOWS_BASE_IMAGE_TAG`.
- Environment probes:
  - `IsLocalDaemon` via `DOCKER_REMOTE_DAEMON`.
  - `IsUserNamespace` via `DOCKER_REMAP_ROOT`.
  - `RuntimeIsWindowsContainerd` via `DOCKER_WINDOWS_CONTAINERD_RUNTIME=1`.
  - `IsRootless` via `DOCKER_ROOTLESS`.
  - `UsingSnapshotter` via `TEST_INTEGRATION_USE_GRAPHDRIVER`.
  - `GitHubActions` via `GITHUB_ACTIONS`.
- `HasExistingImage`: filter-based existence check (may be ambiguous).
- `EnsureFrozenImagesLinux`: loads frozen images through fixtures loader.

**Dependencies**
- Docker client + system types.
- `fixtures/load` package for frozen image loading.
- `pkg/errors` wrapping and `gotest.tools/assert`.

**Integration role**
- Central context object shared by protect/clean routines.
- Supplies daemon metadata for platform-conditional behavior in cleanup/protection.

**Risks / edge cases**
- `panic` on unknown `OSType` can hard-fail unexpected daemon targets.
- `HasExistingImage` can false-positive on ambiguous references (documented).
- `Print()` writes directly to stdout (can add noise in CI).
- Kernel capability check (`IsUserNamespaceInKernel`) is Linux-filepath dependent and partial for non-RedHat kernels.

**Study notes**
- This file is the control-plane for test environment semantics; most other files consume `Execution` state.
- Env-var-driven toggles are important for CI portability.

---

## FILE: `sources/virtualization-containers/moby/internal/testutil/environment/protect.go`

**Purpose**
- Captures and records pre-existing daemon resources so cleanup won’t delete baseline state.

**Important symbols / behavior**
- `frozenImages`: Linux-preserved fixture image refs.
- `type protectedElements`: maps for containers/images/networks/plugins/volumes + optional `defaultBridgeInfo`.
- `ProtectAll(ctx, t, testEnv)`: top-level collector; guarded by `testutil.CheckNotParallel`.
- Per-resource protectors:
  - `ProtectContainers`, `ProtectImages`, `ProtectNetworks`, `ProtectPlugins`, `ProtectVolumes`.
  - Methods `ProtectContainer/Image/...` mutate the corresponding map.
- `tagsFromImageSummary`: normalizes image refs; filters legacy `<none>` placeholders for compatibility across API versions.

**Dependencies**
- Docker list APIs across resource types.
- `containerd/errdefs` (`IsNotImplemented`) for plugin-list portability.
- OTEL span `ProtectAll`.
- `testutil.CheckNotParallel` to avoid shared-state races.

**Integration role**
- Pre-test snapshotting stage for state preservation.
- Provides the protected maps consumed by `clean.go`.

**Risks / edge cases**
- Designed for non-parallel execution; map mutations are unsynchronized.
- Protection keyed inconsistently by resource type:
  - containers/networks: IDs
  - volumes/plugins: names
  - images: tags/digests (plus some IDs during cleanup flow)
  Requires careful consistency across producer/consumer paths.
- Linux-only frozen image append may preserve more than intended if tags overlap test artifacts.

**Study notes**
- `tagsFromImageSummary` is shared logic critical to image protection/deletion correctness.
- Protect-before-mutate is a hard requirement for reliable teardown.

---

## FILE: `sources/virtualization-containers/moby/internal/testutil/environment/protect_linux.go`

**Purpose**
- Linux-specific preservation/restoration of default Docker bridge interface state across tests.

**Important symbols / behavior**
- `type defaultBridgeInfo { bridge netlink.Link; addrs map[string]*netlink.Addr }`.
- `ProtectDefaultBridge`: snapshots `docker0` (`bridge.DefaultBridgeName`) link + addresses.
- `restoreDefaultBridge`:
  - Recreates bridge if deleted.
  - Diffs current vs saved addresses.
  - Removes unexpected addresses except IPv6 link-local (`fe80::/64`).
  - Re-adds missing saved addresses.

**Dependencies**
- `daemon/libnetwork/drivers/bridge` for default bridge name.
- `daemon/libnetwork/nlwrap` and `vishvananda/netlink` for interface/address operations.
- Go `maps.Clone` for diff bookkeeping.

**Integration role**
- Called from `ProtectAll` and `Clean` on Linux only.
- Mitigates test-induced daemon/network side effects that leak between cases.

**Risks / edge cases**
- Mutates host networking state; failures can destabilize subsequent tests.
- Assumes one canonical default bridge for CI daemon.
- Address map uses `IPNet.String()` as key; representation mismatches could affect diff behavior.

**Study notes**
- Contains explicit guard against a known antisocial test deleting the bridge.
- Link-local IPv6 exception is deliberate kernel behavior accommodation.

---

## FILE: `sources/virtualization-containers/moby/internal/testutil/environment/protect_others.go`

**Purpose**
- Non-Linux stub implementation to keep cross-platform build/API surface consistent.

**Important symbols**
- Build tag `//go:build !linux`.
- Empty `defaultBridgeInfo`.
- No-op `ProtectDefaultBridge` and `restoreDefaultBridge`.

**Dependencies**
- Only stdlib `context`, `testing`.

**Integration role**
- Allows Linux-specific calls in shared code (`ProtectAll`, `Clean`) without conditional compilation at call sites.

**Risks / edge cases**
- No bridge restoration outside Linux by design; any equivalent platform-specific drift is unmanaged here.

**Study notes**
- Classic split-file platform pattern: behavior lives in linux file; non-linux file preserves compile-time interface parity.

