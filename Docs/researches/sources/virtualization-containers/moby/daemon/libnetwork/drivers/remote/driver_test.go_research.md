# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/remote/driver_test.go

Source group: `group-032542-d6ff0c300cc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/remote/driver.go`

- **Purpose**
  - Implements libnetwork’s remote network driver adapter: translates Docker/libnetwork driver operations into plugin RPC calls (`NetworkDriver.<Method>`) and maps plugin responses back into `driverapi` objects.
  - Also implements `discoverapi.Discover` for node discovery notifications.

- **Important symbols / configuration**
  - `type driver`: core adapter state (`endpoint` plugin client, `networkType`, `gwAllocChecker`, `nwEndpoints` join/connectivity tracking).
  - `Register(...)`: plugin activation hookup; registers driver + optional network allocator for `scope.Global`.
  - `getPluginClient(...)`: compatibility bridge for managed plugin types/protocol (`http+v1` only for addr-based plugins).
  - `getCapabilities()`: validates `Scope` / `ConnectivityScope`; sets `gwAllocChecker`.
  - `call(...)`: common RPC wrapper; converts plugin `"Err"` payload to Go error.
  - Endpoint/sandbox lifecycle: `CreateEndpoint`, `Join`, `Leave`, `DeleteEndpoint`, `ProgramExternalConnectivity`, `revokeExternalConnectivity`.
  - Special option behavior: `netlabel.NoProxy6To4` injected when endpoint is not IPv6 gateway but another IPv6 gateway exists.
  - Parsers: `parseInterface`, `parseStaticRoutes` validate plugin-returned addresses/MAC/routes.

- **Dependencies**
  - Libnetwork interfaces/types: `driverapi`, `discoverapi`, `types`, `scope`, `options`, `netlabel`.
  - Plugin stack: `plugins.Client`, `plugingetter`.
  - Stdlib: `net`, `sync`, `maps`, `context`.

- **Integration role**
  - Acts as the boundary layer between daemon libnetwork and external network-driver plugins.
  - Preserves partial backward compatibility (optional `ProgramExternalConnectivity`/`RevokeExternalConnectivity`: `NotFound` tolerated).

- **Risks / edge cases**
  - Concurrency risk: `nwEndpoints` map access is locked, but pointed `nwEndpoint` fields (`isGateway4/6`, `sbOptions`) are mutated/read outside lock, which can race under concurrent connectivity operations.
  - Error-message buglet: invalid `ConnectivityScope` path reports `capResp.Scope` in the message.
  - Protocol limitation: non-`HTTPV1` addr plugins are rejected.
  - Rollback error composition wraps rollback error first; may obscure original failure priority in chained error text.

- **Study notes**
  - Read alongside remote API structs (`drivers/remote/api`) to match request/response fields.
  - Lifecycle guarantees are implemented with deferred rollback in `CreateEndpoint` and `Join`; inspect call ordering when debugging partial failures.
  - Discovery methods intentionally no-op for non-`NodeDiscovery` events.


### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/remote/driver_test.go`

- **Purpose**
  - Unit/integration-style tests for remote driver RPC behavior using an in-process HTTP plugin mock and real plugin client resolution.
  - Validates capability parsing, endpoint create/join flow, discovery forwarding, plugin error surfacing, and rollback behavior.

- **Important symbols / test setup**
  - `handle(...)`: mounts RPC-like handlers at `/NetworkDriver.<Method>`.
  - `setupPlugin(...)`: writes plugin spec file (`/etc/docker/plugins` or Windows equivalent), starts `httptest` server, installs `/Plugin.Activate`.
  - `testEndpoint`: test double implementing interface/join contracts (`SetNames`, `SetGateway`, `AddStaticRoute`, etc.).
  - Coverage highlights:
    - `TestGetEmptyCapabilities`, `TestGetExtraCapabilities`, `TestGetInvalidCapabilities`
    - `TestRemoteDriver` (happy path + `GetSkipGwAlloc`)
    - `TestDriverError` (plugin `"Err"` propagation)
    - `TestMissingValues` (nil/empty interface fields tolerated)
    - `TestRollback` (failed local interface mutation triggers `DeleteEndpoint` rollback)

- **Dependencies**
  - `net/http/httptest`, JSON encoding/decoding, filesystem ops for plugin spec files.
  - `plugins.Get` + production client path (`getPluginClient`) instead of pure mocks.
  - Assertions via `gotest.tools/v3/assert` and libnetwork `types`.

- **Integration role**
  - Verifies that the adapter layer correctly marshals/unmarshals RPC payloads and enforces driverapi expectations.
  - Confirms compatibility with plugin activation/discovery conventions used by Docker plugin infrastructure.

- **Risks / gaps**
  - Test environment side effect: writes/removes global plugin spec dir (`/etc/docker/plugins` on Unix); risky outside isolated CI.
  - Not parallel-safe due to shared global paths and plugin names.
  - Limited coverage for `ProgramExternalConnectivity` / `revokeExternalConnectivity`, concurrency behavior, and `Register(...)` with managed plugin getter paths.

- **Study notes**
  - `testEndpoint` is key to understanding expected mutability rules: remote driver may set fields only if not pre-populated.
  - `TestRollback` demonstrates contract that local post-RPC validation failures must trigger remote cleanup.

