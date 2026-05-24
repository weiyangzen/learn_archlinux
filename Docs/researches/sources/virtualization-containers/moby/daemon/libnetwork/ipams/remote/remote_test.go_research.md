# Research: sources/virtualization-containers/moby/daemon/libnetwork/ipams/remote/remote_test.go

Source group: `group-032579-5c81c434ed06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/ipams/remote/remote.go`

**Purpose**
- Implements a remote IPAM driver adapter (`allocator`) that satisfies `ipamapi.Ipam` by forwarding calls to Docker/Moby plugin endpoints (`IpamDriver.*` methods).

**Important symbols / configuration**
- `type allocator { endpoint *plugins.Client; name string }`: core bridge to plugin RPC.
- `Register(cb, pg)`: registers active/activated remote IPAM plugins, with capability-aware and legacy fallback paths.
- `getPluginClient(p)`: normalizes plugin types into `*plugins.Client`; enforces `HTTPV1` protocol for `PluginAddr`.
- `call(methodName, arg, retVal)`: shared RPC wrapper; checks plugin success via `PluginResponse`.
- `getCapabilities()`: optional capability probe (`GetCapabilities`), used to pick `RegisterIpamDriverWithCapabilities` vs `RegisterIpamDriver`.
- `RequestPool(req)`: looped pool allocation with overlap-avoidance behavior for local address spaces; intentionally bug-compatible with historical libnetwork behavior.
- `requestPool(...)`: parses plugin-returned CIDR string with `netip.ParsePrefix`.
- `checkOverlaps(pool, reserved)`: overlap test against excluded prefixes.
- `RequestAddress` / `ReleaseAddress` / `ReleasePool` / `GetDefaultAddressSpaces`: direct RPC-backed implementations.
- `IsBuiltIn() bool { return false }`: identifies this as plugin-backed, not built-in.

**Dependencies**
- Internal: `ipamapi`, remote IPAM `api` DTOs, `types.ParseCIDR`, plugin management (`plugingetter`, `plugins`).
- External: `containerd/log`, `pkg/errors`, Go `net/netip`.

**Integration role**
- Sits between libnetwork IPAM interfaces and external IPAM plugins.
- Handles plugin discovery/activation wiring and runtime method translation.
- Preserves legacy semantics around pool overlap handling and capability detection, aiding backward compatibility.

**Risks / edge cases**
- `RequestPool` can repeatedly lease overlapping pools and defer release; failure to release only logs warning, so transient leaks are possible.
- Explicit special-case for invalid `"0.0.0.0/0"` bypasses overlap checks; comment notes unclear historical rationale.
- `getPluginClient` rejects non-`HTTPV1` plugin protocols.
- Parsing failures (`ParsePrefix`, `ParseCIDR`) surface as runtime errors if plugin returns malformed addresses.
- Capability probing failure downgrades to legacy registration, which can mask partial plugin incompatibility.

**Study notes**
- Read `RequestPool` comments closely: behavior is intentionally historical, not idealized.
- Track how `PluginResponse.IsSuccess/GetError` contracts map onto remote API response structs.
- Compare capability and non-capability registration paths when auditing plugin compatibility bugs.

---

## `sources/virtualization-containers/moby/daemon/libnetwork/ipams/remote/remote_test.go`

**Purpose**
- Validates remote IPAM adapter behavior against an in-process HTTP test plugin implementing plugin endpoints.

**Important symbols / configuration**
- `handle(...)`: helper to bind endpoint handlers at `/<PluginEndpointType>.<Method>`, decode request JSON, encode response JSON.
- `setupPlugin(...)`: creates plugin `.spec` in Docker plugin discovery path, starts `httptest` server, wires `/Plugin.Activate`.
- Tests:
  - `TestGetCapabilities`: verifies capability fetch and mapping.
  - `TestGetCapabilitiesFromLegacyDriver`: ensures missing `GetCapabilities` returns error (legacy compatibility path trigger).
  - `TestGetDefaultAddressSpaces`: validates address space RPC translation.
  - `TestRemoteDriver`: end-to-end checks for pool request/release and address request/release behavior.

**Dependencies**
- Go test stack: `testing`, `httptest`, `net/http`, JSON, filesystem utilities.
- Moby: `ipamapi`, `plugins`.
- Assertions: `gotest.tools/v3/assert` and `cmp`.

**Integration role**
- Exercises the adapter exactly through plugin client calls, not mocks of allocator internals.
- Confirms expected method naming, payload fields (`PoolID`, `Address`, etc.), and response parsing.

**Risks / test gaps**
- Uses real plugin spec paths (`/etc/docker/plugins` or Windows equivalent); may be environment-sensitive and non-hermetic outside controlled test runs.
- `TestRemoteDriver` covers happy-path flows but not overlap loop behavior in `RequestPool`, malformed CIDR responses, or plugin non-success error envelopes.
- Limited validation of option propagation (`Options` sent but not asserted deeply).

**Study notes**
- Good reference for wire format expectations of each endpoint.
- Use this file to derive minimal compliant remote IPAM plugin behavior for local reproductions.
- Missing negative-path tests are likely where regressions around pool overlap and parse failures could hide.

