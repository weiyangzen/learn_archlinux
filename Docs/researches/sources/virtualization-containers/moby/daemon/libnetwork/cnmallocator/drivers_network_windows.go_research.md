# Research: sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/drivers_network_windows.go

Source group: `group-032515-b3bc4d8e039a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/allocator_test.go`
- **Purpose**: Smoke entrypoint to run SwarmKit allocator conformance tests against this CNM provider.
- **Important symbols/config**: `TestAllocator`, `skip.If(runtime.GOOS == "windows")`, `allocator.RunAllocatorTests(t, NewProvider(nil))`.
- **Dependencies**: SwarmKit allocator test suite, `gotest.tools/skip`.
- **Integration role**: Verifies this provider satisfies expected allocator behavior contract.
- **Risks**: Windows path is skipped due to Linux driver-name assumptions; cross-platform regressions may go unnoticed.
- **Study notes**: Start here to understand top-level contract expectations before reading implementation details.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/drivers_ipam.go`
- **Purpose**: Registers IPAM drivers and applies Swarm default address-pool config at allocator startup.
- **Important symbols/config**: `initIPAMDrivers`, `networkallocator.Config.DefaultAddrPool`, `SubnetSize`, `ipams.Register(...)`.
- **Dependencies**: `ipamapi`, `ipams`, `ipamutils.NetworkToSplit`, `netip.ParsePrefix`, containerd logger.
- **Integration role**: Bridges Swarm network allocator config into libnetwork IPAM initialization.
- **Risks**: Invalid CIDR in `DefaultAddrPool` hard-fails allocator init; logging uses `context.TODO`; assumes `SubnetSize` is valid for all provided pools.
- **Study notes**: Key for understanding how `swarm init --default-addr-pool` affects runtime pool allocation behavior.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/drivers_network_linux.go`
- **Purpose**: Linux-specific built-in driver classification and predefined networks.
- **Important symbols/config**: `globalDrivers` (`overlay`), `localDrivers` (`bridge`, `host`, `ipvlan`, `macvlan`), `PredefinedNetworks()` returning `bridge` and `host`.
- **Dependencies**: libnetwork driver packages, SwarmKit `networkallocator.PredefinedNetworkData`.
- **Integration role**: Determines which drivers need global allocator resources vs node-local behavior on Linux.
- **Risks**: Driver lists are static; missing/renamed built-ins could cause validation/allocation drift.
- **Study notes**: Compare with Windows variant to understand OS-scoped allocator behavior.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/drivers_network_windows.go`
- **Purpose**: Windows-specific driver classification and predefined networks.
- **Important symbols/config**: `globalDrivers` (`overlay`), `localDrivers` (`internal`, `l2bridge`, `nat`), `PredefinedNetworks()` returns `nat`.
- **Dependencies**: overlay driver manager, SwarmKit networkallocator types.
- **Integration role**: Provides Windows-specific network defaults and node-local/global split.
- **Risks**: Divergence from Linux behavior is intentional but easy to overlook in cross-platform logic/tests.
- **Study notes**: Useful when debugging Swarm networking differences between Windows and Linux nodes.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/extra_status.go`
- **Purpose**: Adds runtime IPAM utilization status into `swarmnet.Extra` on network fetch.
- **Important symbols/config**: `OnGetNetwork`, `netextra.OptionsFrom`, `WithIPAMStatus`, `ipamapi.PoolStatuser`, `networktypes.Status`.
- **Dependencies**: Swarm API network object, `netextra` marshal/unmarshal helpers, IPAM optional `PoolStatus`.
- **Integration role**: Read-path augmentation for clients requesting operational network/IPAM status.
- **Risks**: Fails request on missing network/driver/pool-status errors; only works for IPAM drivers implementing `PoolStatuser`; potential race with live state changes.
- **Study notes**: This is operational observability glue, not allocation-path logic.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/networkallocator.go`
- **Purpose**: Core CNM-backed Swarm network allocator implementation (network/service/task/node-attachment lifecycle).
- **Important symbols/config**:
  - Types: `cnmNetworkAllocator`, `network`, `networkDriver`.
  - Driver/IPAM resolution: `resolveDriver`, `resolveIPAM`, `loadDriver`, `IsBuiltInDriver`.
  - Network lifecycle: `Allocate`, `Deallocate`, `allocatePools`, `freePools`, `allocateDriverState`, `freeDriverState`.
  - Service lifecycle: `AllocateService`, `DeallocateService`, `IsServiceAllocated`, VIP helpers.
  - Task/attachment lifecycle: `AllocateTask`, `DeallocateTask`, `AllocateAttachment`, `DeallocateAttachment`, `releaseEndpoints`.
  - Policy helper: `setIPAMSerialAlloc` enforces serial IPAM allocation if not already specified.
- **Dependencies**: SwarmKit API + allocator interfaces, libnetwork driver/IPAM registries, remote plugin loaders, default/remote IPAM, containerd log, `pkg/errors`.
- **Integration role**: Main implementation of SwarmKit `networkallocator.NetworkAllocator` for Moby CNM/libnetwork.
- **Risks**:
  - In-memory maps (`networks/services/tasks/nodes/endpoints`) have no explicit synchronization in this file.
  - Error paths often log-and-continue during deallocation, allowing partial cleanup.
  - Allocation order/state assumptions rely on deterministic serial allocation and consistent IPAM behavior.
  - Node-local drivers skip swarm-level allocations; correctness depends on downstream node-side behavior.
- **Study notes**:
  - Read in order: constructor (`NewAllocator`) -> `Allocate/Deallocate` -> service/task methods.
  - Track `localNet.isNodeLocal` branches; they explain many “no-op allocation” cases.
  - `serviceNetworks` chooses `TaskSpec.Networks` over legacy `Spec.Networks` when present.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/networkallocator_test.go`
- **Purpose**: Broad behavior tests for allocator network/service/task lifecycle and IPAM option propagation.
- **Important symbols/config**:
  - Helper: `newNetworkAllocator`.
  - Coverage areas: invalid driver/IPAM, double allocation, empty/default config determinism, subnet/gateway scenarios, small subnet support (`/32`), free/reallocate, task/service allocation updates.
  - Mock: `mockIpam` + `TestCorrectlyPassIPAMOptions`.
- **Dependencies**: `gotest.tools/assert`, Swarm API types, `ipamapi`.
- **Integration role**: Regression net for allocator semantics and state transitions.
- **Risks**:
  - Many `is.ErrorContains(err, "")` assertions are weak (only checks non-nil-ish behavior).
  - Tests are mostly happy-path/functional; little stress on concurrency or plugin failure edge cases.
- **Study notes**:
  - Strong source for expected invariants (idempotence-ish behavior, deterministic allocation across allocator instances, cleanup semantics).
  - Use with `networkallocator.go` to map intended behavior vs implementation details.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/provider.go`
- **Purpose**: Provider facade for SwarmKit: driver validation and allocator construction support functions.
- **Important symbols/config**:
  - `Provider` with plugin getter.
  - Validation methods: `ValidateIPAMDriver`, `ValidateNetworkDriver`, `ValidateIngressNetworkDriver`.
  - Plugin validation internals: `validatePluginDriver` rejects missing plugin, lookup failure, and v1 plugins.
  - `SetDefaultVXLANUDPPort` delegates to overlay config utility.
- **Dependencies**: SwarmKit provider interface, libnetwork plugin APIs, gRPC status/codes.
- **Integration role**: Admission/validation layer before allocator acts on network specs.
- **Risks**:
  - Without plugin getter, non-built-in drivers are rejected by design.
  - Validation tied to plugin endpoint type; mismatches can surface as runtime user-facing errors.
- **Study notes**: Key for understanding early failure modes during swarm network creation/update.

### `sources/virtualization-containers/moby/daemon/libnetwork/cnmallocator/provider_test.go`
- **Purpose**: Minimal checks for provider validation error behavior.
- **Important symbols/config**: `TestValidateDriver` table over IPAM/network validators; verifies `nil` accepted and empty name returns `codes.InvalidArgument`.
- **Dependencies**: SwarmKit `testutils.ErrorCode`, gRPC code assertions.
- **Integration role**: Ensures baseline API contract for validation methods.
- **Risks**: Limited scope; does not exercise plugin lookup paths, ingress-specific restrictions, or built-in vs plugin matrix deeply.
- **Study notes**: Treat as sanity check only; deeper assurance comes from integration tests elsewhere.

