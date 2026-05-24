# Research: sources/virtualization-containers/moby/daemon/libnetwork/portmappers/nat/mapper_linux_test.go

Source group: `group-032596-200ca1408f86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/portmappers/nat/mapper_linux.go`

**Purpose**
- Linux NAT port-mapper driver (`driverName = "nat"`) for libnetwork.
- Allocates host ports, binds sockets, computes child-namespace NAT targets, and optionally configures rootlesskit port forwarding.

**Important symbols / configuration**
- `PortDriverClient` interface:
  - `ChildHostIP(proto, hostIP)` selects child-netns host IP.
  - `AddPort(...)` installs port-driver mapping and returns teardown callback.
- `Config{RlkClient}` injects rootlesskit integration.
- `PortMapper.MapPorts`:
  - Validates all requests in the batch share proto/container port/host port range.
  - Filters unsupported bindings via `setChildHostIP`.
  - Allocates one host port across all requested host IPs using `portallocator.NewOSAllocator().RequestPortsInRange(...)`.
  - Stores sockets and teardown metadata in `portmapperapi.PortBinding`.
  - Calls `configPortDriver` for rootlesskit mapping; rollback via deferred `UnmapPorts` on failure.
- `UnmapPorts`:
  - Closes bound sockets, runs `PortDriverRemove` callbacks, releases allocator entries, returns `errors.Join(...)`.
- `configPortDriver`:
  - Marks `RootlesskitUnsupported` only for `ProtocolUnsupportedError`; otherwise fails hard.

**Dependencies**
- Internal: `portmapperapi`, `portallocator`, `types`, `rlkclient`, `sliceutil`.
- Stdlib: `net`, `netip`, `slices`, `errors`, `context`, `strconv`, `fmt`.
- Logging: `github.com/containerd/log`.

**Integration role**
- Registered via `Register(...)` into libnetwork’s port-mapper registry.
- Sits between high-level container port-binding requests and low-level OS socket/port-driver setup, including rootless networking flows.

**Risks / edge cases**
- `MapPorts` mutates/slices `cfg` while reverse-iterating; safe here but easy to regress if loop logic changes.
- `UnmapPorts` releases ports with `portallocator.Get()` although allocation used `NewOSAllocator()`; likely intentional shared allocator path, but coupling is subtle and worth confirming.
- Unsupported rootlesskit protocols are downgraded to warning + flag, which may produce partially functional exposure depending on caller handling of `RootlesskitUnsupported`.
- Validation requires strict batch uniformity; mixed-range caller bugs surface as internal error.

**Study notes**
- Focus on lifecycle symmetry: allocate/socket bind -> rootlesskit add -> teardown callbacks + release.
- Trace `PortBinding` fields (`HostIP`, `ChildHostIP`, `NAT`, `PortDriverRemove`, `RootlesskitUnsupported`) through downstream consumers to confirm expected behavior when rootlesskit is unsupported.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/portmappers/nat/mapper_linux_test.go`

**Purpose**
- Unit test for batch-validation failure path in `MapPorts`.

**Important symbols / configuration**
- `TestBindHostPortsError` builds two `PortBindingReq` entries differing only in `HostPortEnd` (`8080` vs `8081`), which violates uniformity requirement.
- Asserts:
  - exact error string: `port binding mismatch 80/tcp:8080-8080, 80/tcp:8080-8081`
  - returned bindings are `nil`.

**Dependencies**
- `gotest.tools/v3/assert` and `assert/cmp`.
- Internal `portmapperapi` and `types`.

**Integration role**
- Guards the contract that grouped mapping requests must have identical proto/container port/host range, preventing inconsistent multi-address allocation behavior.

**Risks / coverage gaps**
- Only covers one validation error branch.
- No tests here for:
  - rootlesskit unsupported protocol handling (`RootlesskitUnsupported` path),
  - rollback behavior on partial failures,
  - socket close / port release error aggregation in `UnmapPorts`,
  - child-host-IP filtering behavior (`setChildHostIP` false path).

**Study notes**
- Add table-driven tests around `MapPorts` normalization/filtering and failure cleanup to strengthen confidence in multi-binding and rootless modes.

