# Research: sources/virtualization-containers/moby/daemon/libnetwork/ipams/defaultipam/address_space_test.go

Source group: `group-032577-247f71f62ceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `address_space.go`
- **Purpose**: Core per-address-space state machine for subnet/IP allocation in default IPAM. Handles static pool/subpool allocation, dynamic allocation from predefined pools, address request/release, and pool status accounting.
- **Important symbols/config**:
  - `addrSpace`: holds `allocated` (sorted prefixes), `subnets` (prefix -> `PoolData`), `predefined` (`NetworkToSplit`), and `mu`.
  - `newAddrSpace`: sorts predefined pools and drops overlapping longer prefixes to avoid allocator mis-selection.
  - `allocateSubnet` / `allocateSubnetL`: static allocation path for `--subnet`/`--ip-range`; contains intentional/legacy overlap behavior asymmetry when subpool is present.
  - `allocatePredefinedPool(reserved, prefixSize)`: dynamic allocator over merged allocated+reserved streams using `mergeIter`, with gap detection via `ipbits.SubnetsBetween` and `PrefixAfter`.
  - `requestAddress` / `releaseAddress`: allocate/free IPs from `PoolData.addrs`; supports serial mode via `ipamapi.AllocSerialPrefix`.
  - `allocationStatus`: computes in-use and available counts using `uint128` for large prefixes.
- **Dependencies**:
  - Internal helpers: `netiputil`, `ipbits`, `uint128`, `ipamapi`, `types`, `ipamutils`.
  - Logging: `containerd/log`.
  - Uses Go `netip`, `slices`, mutex concurrency.
- **Integration role**: Backend engine used by `Allocator` for each of local/global + v4/v6 spaces.
- **Risks**:
  - Behavior inconsistency around subpool overlap validation is explicitly documented as “weird” (legacy compatibility).
  - Correctness depends on `allocated` staying sorted and consistent with `subnets`.
  - Dynamic allocation logic is complex; edge cases around partial overlap and duplicate allocated/reserved entries are sensitive.
- **Study notes**:
  - Read together with `mergeIter` and tests for duplicate/partial overlap scenarios.
  - `autoRelease` lifecycle is central for parent pools created implicitly for subpool requests.

### `address_space_test.go`
- **Purpose**: Exhaustive unit/regression coverage for `addrSpace` allocation/release behavior.
- **Important symbols/config**:
  - `TestNewAddrSpaceDedup`: verifies overlapping predefined-prefix pruning.
  - `TestDynamicPoolAllocation`: large matrix of overlap/reserved/size-selection edge cases for `allocatePredefinedPool`.
  - `TestPoolAllocateAndRelease` (regression for issue `#48069`): ensures release/reallocate stability and reserved-range respect.
  - `TestStaticAllocation`: verifies sorted insert behavior of `allocatePool`.
- **Dependencies**: `ipamapi` errors, `ipamutils.NetworkToSplit`, `gotest.tools` assertions, `cmpopts`.
- **Integration role**: Validates deterministic subnet selection and correctness across real-world overlap patterns.
- **Risks**:
  - Heavy scenario-based testing; future refactors can accidentally break selection order semantics.
  - Tests directly mutate `as.allocated`; useful for isolation but bypasses some normal invariants.
- **Study notes**:
  - Best source to understand expected allocation order and fallback behavior.
  - Pay attention to tests involving requested `subnetSize` from unspecified pool (`0.0.0.0/<bits>` style behavior).

### `allocator.go`
- **Purpose**: Public default IPAM driver implementation (`DriverName = "default"`) bridging libnetwork API requests to `addrSpace`.
- **Important symbols/config**:
  - Constants: `localAddressSpace`, `globalAddressSpace`.
  - `Register`: registers driver with `RequiresRequestReplay`.
  - `Allocator`: four address-space instances (`local4/local6/global4/global6`).
  - `splitByIPFamily`: validates canonical pool definitions, normalizes via `Unmap`, splits v4/v6.
  - `RequestPool`: parses pool/subpool requests, supports dynamic predefined allocation, preserves backward-compat behavior for child subnet mask mismatch.
  - `newPoolData`: reserves network/broadcast semantics (IPv4 exceptions for /31 per RFC3021; IPv6 subnet-router anycast reservation).
  - `getAddress`: maps addrset errors to IPAM API errors.
  - `PoolStatus`, `RequestAddress`, `ReleaseAddress`, `ReleasePool`.
- **Dependencies**:
  - Internal: `addrset`, `netiputil`, `ipamapi`, `ipamutils`, `types`.
  - External API type: `network.SubnetStatus`.
- **Integration role**: Main libnetwork IPAM driver entrypoint for Docker networks.
- **Risks**:
  - Request parsing path has nuanced special-cases (unspecified prefixes, subpool compatibility, legacy mask behavior).
  - Mutates passed-in `NetworkToSplit` (`n.Base` normalization), which can surprise callers if shared.
- **Study notes**:
  - Follow end-to-end flow: `RequestPool` -> `addrSpace.allocate*` -> `RequestAddress` -> `getAddress`.
  - Backward-compat comments indicate intentionally non-ideal behavior that should not be “cleaned up” casually.

### `allocator_test.go`
- **Purpose**: Broad integration-style tests for allocator API semantics, overlap checks, lifecycle handling, address ordering, concurrency races, and benchmarks.
- **Important symbols/config**:
  - `TestAddSubnets`, `TestOverlappingRequests`, `TestRequestSyntaxCheck`: request validation and overlap policy.
  - `TestAddReleasePoolID`, `TestDoublePoolRelease`: pool/subpool lifecycle and `autoRelease` behavior.
  - `TestRequestReleaseAddressFromSubPool` + serial variant: subpool allocation range semantics and reuse behavior.
  - `TestRequestFromSamePool`: codifies known inconsistency from issue `#46756`.
  - `TestRequestReleaseAddressDuplicate`: stress/race-style check against duplicate allocation/release inconsistencies.
  - `runParallelTests` and `TestParallelPredefinedRequest*`: concurrent predefined pool requests uniqueness.
- **Dependencies**: `ipamapi`, `ipamutils`, `addrset`, `types`, `errgroup`, `gotest.tools`.
- **Integration role**: Contract tests for driver behavior as consumed by libnetwork/network creation flows.
- **Risks**:
  - Some stress tests have unavoidable race-window commentary; can produce false negatives by design.
  - Large tests can hide performance regressions unless benchmarks are also watched.
- **Study notes**:
  - Good map of intended API surface behavior, especially error semantics and legacy compatibility constraints.

### `parallel_test.go`
- **Purpose**: Focused parallelism tests for address allocation/release correctness under concurrent load.
- **Important symbols/config**:
  - `testContext`: shared allocator state for one pool test run.
  - `allocate`: concurrent `RequestAddress` calls gated by weighted semaphore; validates uniqueness and full-capacity exhaustion.
  - `release`: concurrent release patterns (`all/even/odd`) and immediate re-request verification.
  - `TestRequestPoolParallel`: concurrent predefined-pool requests across entire available /24 space from `10.0.0.0/10`.
- **Dependencies**: `errgroup`, `semaphore`, `ipamapi`, `ipamutils`, `gotest.tools`.
- **Integration role**: Concurrency regression safety net for mutex/addrset correctness and allocator determinism under parallel requests.
- **Risks**:
  - `release` goroutine loop captures index variable (`i`) directly; this pattern is historically error-prone in Go and worth close review when changing loop forms/toolchain.
  - Tests rely on timing/order-insensitive set checks; good for robustness, but harder to debug when failures occur.
- **Study notes**:
  - Use alongside `addrSpace.mu` and addrset internals to reason about thread safety guarantees.

### `structures.go`
- **Purpose**: Shared data structures and helpers for pool identifiers, pool data, and sorted merge iteration.
- **Important symbols/config**:
  - `PoolID`, `SubnetKey`, `PoolData`.
  - `PoolIDFromString` / `(*PoolID).String()`: string codec for pool identifiers (`addressSpace/subnet[/childSubnet]`).
  - `SubnetKey.Is6()`: family detection from subnet.
  - `mergeIter`: stable merge traversal over two sorted prefix slices (`allocated`, `reserved`).
- **Dependencies**: `addrset`, `types`, `netip`.
- **Integration role**:
  - `PoolID` is the key exchanged through allocator API boundaries.
  - `mergeIter` is a core primitive used by dynamic predefined allocation logic.
- **Risks**:
  - PoolID parse format is strict (`3` or `5` slash-separated components); malformed IDs fail fast.
  - `mergeIter` correctness is critical for allocation ordering; any comparator mismatch can mis-allocate.
- **Study notes**:
  - `mergeIter` chooses `a` when compare is equal (`<= 0`), which affects duplicate-prefix traversal order.

### `structures_test.go`
- **Purpose**: Unit test for `mergeIter` ordering semantics.
- **Important symbols/config**:
  - `TestMergeIter`: confirms merged output sequence with duplicate prefix across `allocated` and `reserved`, including terminal zero-prefix sentinel.
- **Dependencies**: `netiputil.PrefixCompare`, `gotest.tools/assert`.
- **Integration role**: Guards iterator behavior expected by `allocatePredefinedPool`.
- **Risks**:
  - Single test case; complex ordering edge cases mostly validated indirectly via `address_space_test.go`.
- **Study notes**:
  - Minimal but important sanity check that equal-prefix ordering is deterministic.

