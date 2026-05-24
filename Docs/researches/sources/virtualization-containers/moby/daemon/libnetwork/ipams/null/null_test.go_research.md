# Research: sources/virtualization-containers/moby/daemon/libnetwork/ipams/null/null_test.go

Source group: `group-032578-7a023fb7baf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/ipams/null/null.go`

### Purpose
Implements a built-in **no-op IPAM driver** (`null`) that satisfies the `ipamapi` contract without allocating pools or IP addresses. It effectively signals “IPAM disabled/externally handled” while still fitting libnetwork’s driver lifecycle.

### Important symbols / configuration
- `DriverName = "null"`: registration key for this IPAM driver.
- `defaultAddressSpace = "null"`: only accepted address space.
- Default pools:
  - IPv4: `0.0.0.0/0` (`defaultPoolID4 = "null/0.0.0.0/0"`)
  - IPv6: `::/0` (`defaultPoolID6 = "null/::/0"`)
- `defaultPool4/defaultPool6` parsed via `netip.MustParsePrefix`.
- `allocator` methods:
  - `GetDefaultAddressSpaces`: returns `null` for local/global.
  - `RequestPool`: validates strict inputs, returns full-range v4/v6 pool metadata only.
  - `RequestAddress`: validates pool ID, returns `(nil, nil, nil)` (no allocation).
  - `ReleasePool`/`ReleaseAddress`: no-op except pool ID validation in `ReleaseAddress`.
  - `IsBuiltIn`: true.
- `Register(r ipamapi.Registerer)`: integrates driver into registry via `RegisterIpamDriver`.

### Dependencies
- stdlib: `net`, `net/netip`.
- internal:
  - `ipamapi` for interface/types (`PoolRequest`, `AllocatedPool`, `Registerer`).
  - `types.InvalidParameterErrorf` for user-facing validation errors.

### Integration role
Acts as a compatibility adapter in libnetwork: components expecting an IPAM driver can proceed without actual pool/address bookkeeping. Input validation ensures only the null address-space model is used.

### Risks / edge cases
- Returning success with `nil` address from `RequestAddress` assumes callers tolerate nil as “no assignment”; callers that assume non-nil on success could misbehave.
- Extremely broad default CIDRs (`/0`) are symbolic here; misuse outside null semantics could be confusing.
- Strict rejection of `Pool`/`SubPool` requests may surface as runtime errors if higher layers accidentally pass explicit pools.

### Study notes
- This is intentionally minimal and state-free; no persistence, locking, or allocation tracking.
- Good reference for how Moby models “contract compliance without behavior.”

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/ipams/null/null_test.go`

### Purpose
Validates the null driver’s strict request validation and no-op allocation behavior.

### Important symbols / covered behavior
- `TestPoolRequest`:
  - Confirms default v4/v6 pool IDs and prefixes.
  - Verifies errors for:
    - wrong address space,
    - explicit `Pool`,
    - explicit `SubPool`.
- `TestOtherRequests`:
  - Confirms `RequestAddress` for valid pool IDs returns `ip == nil` and no error.
  - Confirms invalid pool ID returns error.

### Dependencies
- `testing`.
- `ipamapi` request types.
- `gotest.tools/v3/assert` and `assert/cmp` for checks.

### Integration role
Locks down the null driver’s public contract so changes in validation or return semantics are caught early during libnetwork test runs.

### Risks / testing gaps
- No direct tests for:
  - `GetDefaultAddressSpaces`,
  - `ReleasePool`,
  - `ReleaseAddress` valid/invalid paths,
  - `IsBuiltIn`,
  - `Register`.
- Error checks in `TestOtherRequests` use `t.Fatal`/`err == nil` instead of asserting error messages; less precise than `TestPoolRequest`.

### Study notes
- Tests encode a key semantic: **success can mean no IP returned** in this driver.
- If refactoring IPAM call sites, verify they continue to handle `(nil, nil, nil)` from `RequestAddress`.

