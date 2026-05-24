# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/drivers/provider.go

Source group: `group-033802-0e7e3944f1e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/drivers/provider.go`

**Purpose**
- Defines a small factory (`DriverProvider`) that resolves Swarm plugins and creates typed drivers (currently secret driver).

**Important symbols / configuration**
- `type DriverProvider struct { pluginGetter plugin.Getter }`: central dependency injection point.
- `func New(pluginGetter plugin.Getter) *DriverProvider`: constructor.
- `func (m *DriverProvider) NewSecretDriver(driver *api.Driver) (*SecretDriver, error)`:
  - Validates `pluginGetter` and `driver.Name`.
  - Resolves plugin via capability `SecretsProviderCapability`.
  - Wraps resolved plugin with `NewSecretDriver(...)`.

**Dependencies**
- `github.com/moby/swarmkit/v2/api` (`api.Driver` input model).
- `github.com/moby/swarmkit/v2/node/plugin` (`plugin.Getter` and plugin resolution).
- `SecretsProviderCapability` and `NewSecretDriver` from sibling driver code (`secrets.go`).

**Integration role**
- Bridge between swarm manager config (`api.Driver` selection) and runtime plugin client wrapper (`SecretDriver`).
- Enforces capability-based plugin lookup before secret retrieval logic runs.

**Risks**
- Error text for nil/empty driver says “driver specification is nil” even when only name is empty (slightly misleading diagnostics).
- No fallback/alternate resolution path; plugin lookup failure bubbles directly.
- Scope is narrow: currently only secret driver creation is exposed, so future driver types likely require extension here.

**Study notes**
- Track where `DriverProvider.NewSecretDriver` is called to understand lifecycle and caching semantics.
- Check `plugin.Getter.Get` behavior (blocking/retry/security constraints) for operational implications.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/drivers/secrets.go`

**Purpose**
- Implements external secret retrieval through Swarm plugin RPC, including request/response contract and endpoint/port context marshaling.

**Important symbols / configuration**
- Constants:
  - `SecretsProviderAPI = "/SecretProvider.GetSecret"`: plugin RPC method.
  - `SecretsProviderCapability = "secretprovider"`: capability key used in plugin discovery.
- `type SecretDriver struct { plugin plugin.Plugin }` and `NewSecretDriver(...)`.
- `func (d *SecretDriver) Get(spec *api.SecretSpec, task *api.Task) ([]byte, bool, error)`:
  - Validates required inputs.
  - Builds `SecretsProviderRequest` from secret + task + service + endpoint metadata.
  - Calls plugin client RPC and interprets `SecretsProviderResponse`.
  - Returns `(value, doNotReuse, error)` where `DoNotReuse` controls reuse/caching behavior upstream.
- DTOs:
  - `SecretsProviderRequest`, `SecretsProviderResponse`, `EndpointSpec`, `PortConfig` with JSON `omitempty`.

**Dependencies**
- Swarm API models: `api.SecretSpec`, `api.Task`, endpoint/port fields.
- `naming.Task(task)` for derived task name formatting.
- `plugin.Plugin` RPC client (`plugin.Client().Call(...)`).

**Integration role**
- Runtime adapter between swarm task scheduling context and third-party secret backends.
- Supplies rich execution metadata (service/task/node/network exposure) to plugin, enabling policy-aware secret issuance (e.g., cert per hostname/task).

**Risks**
- Potential nil dereference: `TaskImage: task.Spec.GetContainer().Image` is evaluated before nil-checking container; if task spec/container is absent, this can panic.
- Sensitive metadata exposure: labels/service/task info is sent to plugin; trust boundary depends on plugin security model.
- `DoNotReuse` semantics are subtle: comment says “should only be used for one task,” but field name can be misread; callers must interpret correctly.
- Error channel split (`RPC error` vs `secretResp.Err`) requires callers to preserve both pathways in observability.
- No explicit timeout/circuit-breaker here; behavior depends on plugin client configuration elsewhere.

**Study notes**
- Verify all call sites respect `DoNotReuse` and do not cache when true.
- Confirm invariants for `task.Spec`/container existence in swarm manager path; if not guaranteed, add defensive guard.
- Review plugin protocol/version compatibility expectations for `SecretsProviderRequest` fields (especially endpoint/ports) to avoid silent plugin drift.

