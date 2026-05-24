# Research: sources/virtualization-containers/moby/daemon/libnetwork/portmapperapi/api_test.go

Source group: `group-032595-64e5d5469fa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/portmapperapi/api.go`

- **Purpose**
  - Defines the libnetwork-facing port-mapper API contract: registration, port allocation (`MapPorts`), and teardown (`UnmapPorts`).
  - Encodes data models for request/response (`PortBindingReq`, `PortBinding`) including rootless-mode and firewall/proxy coordination metadata.
  - Provides deterministic ordering (`PortBindingReq.Compare`) to group related bindings (especially same-port multi-IP cases) for consistent allocation behavior.

- **Important symbols / configuration**
  - `Registerer` interface: dynamic mapper registration by name.
  - `PortMapper` interface:
    - `MapPorts(ctx, reqs) ([]PortBinding, error)` with strict size parity to inputs.
    - Contract note: multi-IP requests for same container target must receive same host port.
  - `PortBindingReq`:
    - Embeds `types.PortBinding`.
    - `Mapper` selects mapper implementation.
    - `ChildHostIP` temporary transport field (explicitly marked transitional).
  - `PortBindingReq.Compare(other)` ordering keys:
    1. `Mapper`
    2. exact host port before ranges/ephemeral
    3. container `Port`
    4. `Proto` (`tcp < udp < sctp` via enum ordering)
    5. `HostPort`, then `HostPortEnd`
    6. normalized host IP, then container IP (`netip.Unmap()` handles v4-mapped forms)
  - `PortBinding`:
    - `NAT netip.AddrPort` and `Forwarding bool` control firewall actions; `NAT` precedence documented.
    - Runtime handles: `BoundSocket`, `StopProxy`, `PortDriverRemove`.
    - Rootless-related fields: `ChildHostIP`, `RootlesskitUnsupported`.
  - `ChildPortBinding()` returns `types.PortBinding` rewritten with daemon-visible host IP.

- **Dependencies**
  - Go stdlib: `context`, `net`, `net/netip`, `os`, `strings`.
  - Internal: `github.com/moby/moby/v2/daemon/libnetwork/types` (`types.PortBinding`, protocol enums).

- **Integration role**
  - Serves as boundary between libnetwork callers and pluggable port-mapper implementations.
  - Carries enough side-effect metadata for downstream firewall/proxy/rootless orchestration without hard-coding implementation details here.
  - Sorting primitive likely used before allocation to maximize exact-port success and co-locate equivalent requests.

- **Risks / edge cases**
  - `Compare` uses integer subtraction on ports/protocol enums; safe with current small domains but generally assumes bounded values.
  - `AddrFromSlice` errors are ignored (`_`); invalid IPs collapse to zero-value compare behavior, which could mask malformed inputs.
  - Transitional `ChildHostIP` in request indicates API evolution in progress; potential compatibility churn.
  - `PortBinding` packs lifecycle callbacks and resources (`*os.File`, funcs), increasing misuse/leak risk if callers fail cleanup discipline.

- **Study notes**
  - Trace where `Compare` is applied (sort callsites) to confirm allocation pipeline assumptions.
  - Inspect mapper implementations for enforcement of “same host port across IPs” and retry behavior for ephemeral/range requests.
  - Follow firewall/proxy consumers of `NAT`, `Forwarding`, `StopProxy`, and `BoundSocket` to map full lifecycle.

---

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/portmapperapi/api_test.go`

- **Purpose**
  - Unit-tests ordering semantics of `PortBindingReq.Compare` using pairwise comparisons around one baseline binding.

- **Important symbols / configuration**
  - `TestPortBindingReqsCompare` validates:
    - reflexive equality (`pb.Compare(pb) == 0`)
    - mapper-name ordering
    - container port ordering
    - protocol ordering (`TCP` vs `UDP`)
    - combined port+proto precedence
    - host port ordering
    - exact-port vs ephemeral/range precedence
    - host port end ordering
  - Uses `gotest.tools/v3/assert` for checks.

- **Dependencies**
  - Stdlib: `net`, `testing`.
  - Internal: `types` protocol/binding struct.
  - External test helper: `gotest.tools/v3/assert`.

- **Integration role**
  - Locks in critical comparator behavior that upstream sorting/allocation logic depends on.
  - Acts as regression guard for subtle ordering changes that could alter allocation outcomes.

- **Risks / coverage gaps**
  - Does not test IP tie-breakers (`HostIP`, `IP`) or `netip.Unmap` normalization behavior.
  - No antisymmetry/transitivity/property-style validation across larger sets.
  - No cases for invalid/empty IP slices or mixed IPv4/IPv6 representations.
  - No direct verification of “groupings differ only by host IP are adjacent” via sorted slice expectations.

- **Study notes**
  - Add table-driven tests that sort multi-element slices and assert full expected order.
  - Include rootless-relevant address variants and invalid IP forms to validate fallback semantics.
  - Consider property tests to catch comparator contract violations (antisymmetry/transitivity).

