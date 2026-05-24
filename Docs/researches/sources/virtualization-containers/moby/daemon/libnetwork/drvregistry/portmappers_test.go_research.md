# Research: sources/virtualization-containers/moby/daemon/libnetwork/drvregistry/portmappers_test.go

Source group: `group-032546-5f2d739519fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/drvregistry/ipams.go`
- **Purpose**: In-memory registry for IPAM drivers and capabilities, with lazy map init and thread-safe access.
- **Important symbols/configuration**:
  - `type IPAMs` holds `drivers map[string]ipamDriver` guarded by `sync.Mutex`.
  - `RegisterIpamDriverWithCapabilities(...)` validates non-empty name, blocks overwrite when existing driver is built-in (`types.ForbiddenErrorf`), stores driver+caps.
  - `RegisterIpamDriver(...)` convenience wrapper with empty `ipamapi.Capability`.
  - `IPAM(name)` returns registered `(Ipam, *Capability)`; absent key yields zero values (`nil, nil`).
  - `WalkIPAMs(...)` snapshots map under lock, iterates unlocked, supports early break.
- **Dependencies**: `ipamapi` interfaces/types, `types.ForbiddenErrorf`, `strings`, `sync`, `errors`.
- **Integration role**: Central registration/lookup layer used by libnetwork IPAM bootstrap/discovery flows.
- **Risks**:
  - No deterministic iteration order in `WalkIPAMs` (map iteration).
  - `IPAM` lacks “not found” signal beyond nils.
  - Overwrite policy depends on existing driver’s `IsBuiltIn()` behavior.
- **Study notes**: Snapshot-then-iterate pattern avoids callback under lock (good for deadlock avoidance).

### `sources/virtualization-containers/moby/daemon/libnetwork/drvregistry/ipams_test.go`
- **Purpose**: Verifies default IPAM registration and traversal behavior.
- **Important symbols/configuration**:
  - `getNewIPAMs` creates registry and calls `ipams.Register(r, nil, nil, nil)`.
  - `TestIPAMs/IPAM` checks `"default"` lookup returns non-nil driver/caps.
  - `TestIPAMs/WalkIPAMs` collects names, sorts, expects `default`, `null`, plus `windows` on Windows.
- **Dependencies**: `ipams` package registration side effects, `gotest.tools/assert`, runtime OS gate.
- **Integration role**: Protects contract that built-in IPAMs are pre-registered and discoverable.
- **Risks**:
  - Assertions are presence-focused, not deep capability validation.
  - Relies on `ipams.Register` behavior external to this file.
- **Study notes**: Sorting in test compensates for nondeterministic map walk order.

### `sources/virtualization-containers/moby/daemon/libnetwork/drvregistry/networks.go`
- **Purpose**: Thread-safe registry for network drivers and network allocators, with optional forwarding to another registerer (`Notify`).
- **Important symbols/configuration**:
  - `type Networks` contains `drivers`, `nwAllocs`, and `Notify driverapi.Registerer`.
  - `RegisterDriver(...)`: validates type string, rejects duplicate built-in registration (`driverapi.ErrActiveRegistration`), optionally forwards to `Notify`, then stores.
  - `RegisterNetworkAllocator(...)`: same pattern for allocators.
  - `Driver(...)` / `NetworkAllocator(...)` return registered entries.
  - `WalkDrivers(...)` uses snapshot-then-iterate with early break.
  - `HasDriverOrNwAllocator(...)` checks existence in either map.
- **Dependencies**: `driverapi` interfaces/errors/capability types, `sync`, `strings`, `errors`.
- **Integration role**: Core coordination point for libnetwork driver and allocator discovery/registration lifecycle.
- **Risks**:
  - Check-then-store locking is split; concurrent registrations can race and last-write-win for non-built-ins.
  - `Notify` call happens outside lock; safer for deadlocks but allows interleaving state changes.
  - `Driver`/`NetworkAllocator` absent entries return zero values without explicit error.
- **Study notes**: Built-in duplicate protection is asymmetric (only blocks when existing entry is built-in).

### `sources/virtualization-containers/moby/daemon/libnetwork/drvregistry/networks_test.go`
- **Purpose**: Basic coverage for network driver registration, duplicate handling, lookup, and walking.
- **Important symbols/configuration**:
  - `mockDriver` implements `Type()` and `IsBuiltIn() == true`.
  - `mockDriverCaps` uses `scope.Local`.
  - Subtests: `RegisterDriver`, `RegisterDuplicateDriver`, `Driver`, `WalkDrivers`.
- **Dependencies**: `driverapi`, `scope`, `gotest.tools`.
- **Integration role**: Confirms registry semantics for built-in-style drivers.
- **Risks**:
  - Duplicate test checks only that an error exists (`ErrorContains(err, "")`), not specific error type/message.
  - No concurrency tests despite mutex-based code.
  - No tests for `Notify`, `NetworkAllocator`, or `HasDriverOrNwAllocator`.
- **Study notes**: Since `IsBuiltIn` is true, duplicate rejection path is exercised directly.

### `sources/virtualization-containers/moby/daemon/libnetwork/drvregistry/portmappers.go`
- **Purpose**: Minimal registry for named `PortMapper` implementations.
- **Important symbols/configuration**:
  - `type PortMappers` with `drivers map[string]portmapperapi.PortMapper`.
  - `Register(...)` enforces non-empty name, no duplicates, lazy map init.
  - `Get(...)` returns mapper or formatted not-found error.
- **Dependencies**: `portmapperapi`, `strings`, `errors`, `fmt`.
- **Integration role**: Lookup table for port mapping backend implementations in libnetwork.
- **Risks**:
  - No synchronization; unsafe for concurrent register/get usage.
  - Duplicate policy is strict regardless of built-in/external source.
  - `Get` not-found error is string-based (no sentinel type).
- **Study notes**: Much simpler policy than `Networks`/`IPAMs`; no capability metadata or notifier chaining.

### `sources/virtualization-containers/moby/daemon/libnetwork/drvregistry/portmappers_test.go`
- **Purpose**: Verifies registration and retrieval behavior for `PortMappers`.
- **Important symbols/configuration**:
  - `fakePortMapper` implements `MapPorts`/`UnmapPorts`.
  - `TestRegisterPortMappers` covers success, empty name, duplicate.
  - `TestGetPortMapper` covers hit and miss error message.
- **Dependencies**: `context`, `portmapperapi`, `gotest.tools/assert`.
- **Integration role**: Guards basic API contract for registry operations and error text.
- **Risks**:
  - No concurrent access tests despite map mutation/read patterns.
  - Equality assertion on interface value works here (same concrete value), but may be brittle if implementations hold non-comparable state.
- **Study notes**: Tests validate exact human-readable not-found string, coupling behavior to message format.

