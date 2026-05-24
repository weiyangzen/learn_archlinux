# Research: sources/virtualization-containers/moby/integration/internal/network/l2disco_linux.go

Source group: `group-032723-49f2df776d64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/internal/network/dns.go`

**Purpose**
- Test helper for deterministic DNS behavior in integration tests.
- Generates minimal `resolv.conf` content and runs a minimal DNS server.

**Important symbols / config**
- `const DNSRespAddr = "10.11.12.13"`: fixed A-record answer.
- `GenResolvConf(addr string) string`: returns one-line `nameserver` config.
- `StartDaftDNS(t, addr)`: UDP DNS server on `addr:53`, only answers `TypeA`.

**Dependencies**
- `github.com/miekg/dns` for DNS server/message handling.
- `gotest.tools/v3/assert` for fail-fast test assertions.
- `net` for UDP bind and IP parsing.

**Integration role**
- Supports network tests that need predictable name resolution without external DNS dependencies.

**Risks / caveats**
- Assumes `query.Question[0]` exists; malformed/empty query can panic.
- Binds privileged port `53` (may require capabilities/root in some environments).
- Ignores non-A queries (silent non-response behavior may affect test timing).
- Uses fixed global answer IP; not configurable per request.

**Study notes**
- Cleanup uses `t.Cleanup(server.Shutdown)`, so lifecycle is test-scoped.
- Useful pattern for deterministic protocol stubs in integration tests.

---

## `sources/virtualization-containers/moby/integration/internal/network/l2disco_linux.go`

**Purpose**
- Linux-specific packet capture/parsing helpers for L2 discovery behavior:
  - broadcast ARP (IPv4)
  - unsolicited ICMPv6 Neighbor Advertisement (IPv6)

**Important symbols / config**
- `TimestampedPkt`: packet bytes + userspace receive timestamp.
- `CollectBcastARPs(t, ifname)`: AF_PACKET socket bound to ARP broadcast on interface.
- `CollectICMP6(t, ifname)`: raw ICMPv6 socket joined to all-nodes multicast group.
- `collectPackets(...)`: goroutine collector with 1s `SO_RCVTIMEO`; returns stop function.
- `UnpackUnsolARP(pkt)`: strict validator/parser for unsolicited ARP request shape.
- `UnpackUnsolNA(pkt)`: strict validator/parser for unsolicited NA with link-layer option.
- `htons`: endian conversion helper for protocol binding.

**Dependencies**
- `golang.org/x/sys/unix` for raw sockets, bind, sockopts, reads.
- `github.com/moby/moby/v2/daemon/libnetwork/nlwrap` for link lookup/index.
- `gotest.tools/v3/assert`.
- stdlib: `net`, `net/netip`, `encoding/*`, `slices`, `time`.

**Integration role**
- Gives integration tests low-level observability into daemon-advertised network identity traffic.
- Enables assertions on correctness of gratuitous ARP / unsolicited NA emission semantics.

**Risks / caveats**
- Linux-only raw socket behavior; not portable.
- Privileged operations (raw sockets, multicast joins) may fail without permissions/capabilities.
- Fixed read buffer `50` bytes is enough for expected packets but intentionally narrow.
- Parser strictness (exact lengths/flags) may reject valid-but-different packet variants.
- Concurrency: `pkts` mutation/read is synchronized by `stop` waiting on `stoppedC`, but callers must use returned stop contract correctly.

**Study notes**
- `collectPackets` intentionally drops packets racing with stop signal.
- ARP validation expects unsolicited form (`sender IP == target IP`, target MAC all-zero).
- NA validation enforces `Override` set and `Solicited` clear for unsolicited advertisements.

---

## `sources/virtualization-containers/moby/integration/internal/network/network.go`

**Purpose**
- Thin wrappers around Docker network client APIs for integration tests.

**Important symbols / config**
- `createNetwork(...)`: internal shared create path applying option functions.
- `Create(...)`, `Inspect(...)`: direct wrappers returning `(result, error)`.
- `CreateNoError(...)`, `InspectNoError(...)`, `RemoveNoError(...)`: test helpers with assertions.

**Dependencies**
- `github.com/moby/moby/client` for network API types/methods.
- `gotest.tools/v3/assert` for assertion-based helpers.
- `context`, `testing`.

**Integration role**
- Standardizes network lifecycle calls in tests and reduces boilerplate.
- Supports functional options pattern from `ops.go`.

**Risks / caveats**
- Naming in `CreateNoError`: local `name` variable overwritten with returned network ID; could confuse readers.
- No retry/polling here; immediate API result only.

**Study notes**
- Distinction between name and ID matters across callers (create returns ID, inspect/remove accept identifier).

---

## `sources/virtualization-containers/moby/integration/internal/network/ops.go`

**Purpose**
- Functional-option builders for `client.NetworkCreateOptions` used in integration tests.

**Important symbols / config**
- Driver and flags: `WithDriver`, `WithInternal`, `WithAttachable`, `WithScope`, `WithConfigOnly`, `WithConfigFrom`.
- IP family toggles: `WithIPv4`, `WithIPv6`, `WithIPv4Disabled`, `WithIPv6Disabled`.
- Driver-specific helpers: `WithMacvlan`, `WithMacvlanPassthru`, `WithIPvlan`.
- Generic options: `WithOption`.
- IPAM helpers: `WithIPAM`, `WithIPAMRange`, `WithIPAMConfig`.

**Dependencies**
- `github.com/moby/moby/client`
- `github.com/moby/moby/api/types/network`
- `net/netip` (`MustParse*` parsing).

**Integration role**
- Central option vocabulary for network creation tests; promotes composable setup.

**Risks / caveats**
- Option ordering matters: some helpers replace `n.Options` map (`WithMacvlan*`), potentially clobbering previous keys.
- `netip.MustParsePrefix/Addr` panics on invalid input; test helper assumes valid literals.
- `WithIPv6()` only enables true; disabling uses separate function.

**Study notes**
- `WithIPAMRange` seeds `AuxAddress` with empty map, matching expected IPAM config shape.
- Combining helpers can yield subtle overrides; inspect final `NetworkCreateOptions` when debugging.

---

## `sources/virtualization-containers/moby/integration/internal/network/states.go`

**Purpose**
- Polling predicate to wait until a network is removed.

**Important symbols / config**
- `IsRemoved(ctx, apiClient, networkID)`: returns `poll.Result` closure.
- Uses `NetworkInspect`; success is inferred from any error.

**Dependencies**
- `github.com/moby/moby/client` (`NetworkAPIClient`).
- `gotest.tools/v3/poll`.

**Integration role**
- Used with poll loops to handle eventual consistency in network deletion.

**Risks / caveats**
- Treats all inspect errors as removal success; transient/unrelated errors can produce false positives.

**Study notes**
- Good candidate for stricter error classification if tests become flaky (e.g., only “not found” should pass).

