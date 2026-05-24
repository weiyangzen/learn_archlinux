# Research: sources/virtualization-containers/containerd/plugins/cri/cri_test.go

Source group: `group-028560-7840e8b4f84c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/cri/cri.go`

**Purpose**
- Registers and boots the containerd CRI gRPC plugin (`plugins.GRPCPlugin`, id `cri`).
- Wires runtime/image CRI subservices, validates config, builds a CRI server, and exposes gRPC registration hooks (including optional TCP registration path).

**Important symbols / configuration**
- `init()`:
  - Registers plugin with `registry.Register(...)`.
  - Declares hard dependencies via `Requires` (CRI runtime/image, sandbox controllers, NRI API, events/services/lease/store/transfer/warning).
  - Uses `criconfig.DefaultServerConfig()` and `ConfigMigration: configMigration`.
- `initCRIService(ic *plugin.InitContext)`:
  - Loads dependent CRI runtime/image plugins (`GetByID(..., "runtime"|"images")`).
  - Propagates per-runtime snapshotter settings into image service (`UpdateRuntimeSnapshotter`).
  - Validates config (`ValidateServerConfig`) and emits warnings through `warning.Service`.
  - Creates containerd client with:
    - namespace: `constants.K8sContainerdNamespace`
    - default platform: `platforms.Default()`
    - in-memory plugin services: `WithInMemoryServices(ic)`
  - Collects sandbox controllers from both `SandboxControllerPlugin` and `PodSandboxPlugin`.
  - Builds `server.CRIServiceOptions` and starts `server.NewCRIService(...)`.
  - Calls `ic.RegisterReadiness()` after service creation (explicit ordering note from issue #9163), then runs service in goroutine.
  - Returns `criGRPCServer` or `criGRPCServerWithTCP` based on `config.DisableTCPService`.
- gRPC exposure types:
  - `criGRPCServer` embeds runtime + image service servers and `io.Closer`.
  - `register` wraps service with `instrument.NewService(c)` before `runtime.Register...Server`.
  - `criGRPCServerWithTCP.RegisterTCP` delegates to same registration logic.
- NRI integration:
  - `getNRIAPI` fetches `plugins.NRIApiPlugin`/`"nri"`; disables gracefully if missing/type mismatch.
- Config migration:
  - `configMigration` (for old config versions) keeps only stream/TCP-related keys and drops other old CRI gRPC keys.

**Dependencies**
- containerd plugin framework: `plugin`, `registry`, `plugins`.
- CRI API protobuf/gRPC: `k8s.io/cri-api/pkg/apis/runtime/v1`, `google.golang.org/grpc`.
- internal CRI packages: `config`, `server`, `images`, `instrument`, constants.
- runtime services: warning service, NRI API, sandbox controllers, containerd client.

**Integration role**
- Acts as orchestration layer between plugin registry/lifecycle and actual CRI runtime+image servers.
- Central bridge that merges config, dependency wiring, readiness signaling, and gRPC service registration.

**Risks / sharp edges**
- Multiple unchecked type assertions (`.(server.RuntimeService)`, `.(server.ImageService)`, `.(sandbox.Controller)`) can panic if dependency contracts drift.
- Service run loop uses `Fatal` on error in goroutine, causing process termination.
- `Closer` lifecycle has TODO comment; shutdown semantics may be easy to mishandle.
- Migration is allowlist-based; unknown keys are silently discarded for older config versions.
- NRI is explicitly “experimental”; behavior can vary by plugin presence/type.

**Study notes**
- Trace `server.NewCRIService` and `s.Run(ready)` to understand startup phases and readiness semantics.
- Review `ServerConfig.StreamingConfig()` and `ValidateServerConfig` to see which options survive migration.
- Compare sandbox controller precedence when both plugin types provide same name.

---

### `sources/virtualization-containers/containerd/plugins/cri/cri_test.go`

**Purpose**
- Verifies `configMigration` behavior for CRI gRPC plugin config.

**Important symbols / configuration**
- `TestCRIGRPCServerConfigMigration`:
  - Builds old-style config map with removable keys (`registry`, `containerd`) and retained keys (TCP/stream/TLS fields).
  - Calls `configMigration(context.Background(), 2, pluginConfigs)`.
  - Asserts:
    - removable keys are absent in migrated result.
    - retained keys preserve exact values.

**Dependencies**
- `testing`, `context`.
- `stretchr/testify/assert`.
- `plugins` package for canonical plugin key name construction.

**Integration role**
- Guards backward-compat migration contract for CRI plugin config shape across config-version changes.

**Risks / gaps**
- Test covers only “old version migrates” path; no coverage for:
  - `configVersion >= version.ConfigVersion` no-op behavior.
  - missing/non-map plugin config entries.
  - partial key presence and nil values.
- Doesn’t assert side effects on other plugin config entries.

**Study notes**
- Add table-driven tests for edge paths to harden migration guarantees and prevent silent regression.

