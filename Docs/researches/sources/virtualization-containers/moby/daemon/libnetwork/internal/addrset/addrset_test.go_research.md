# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/addrset/addrset_test.go

Source group: `group-032548-c18991c04bbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/internal/addrset/addrset.go`
- **Purpose:** Implements an internal IP allocation set over a `netip.Prefix`, tracking allocated addresses with one or more compressed bitmaps.
- **Key symbols/configuration:**
  - `AddrSet{pool, bitmaps}`: core state; `pool` is masked on `New`.
  - `ErrNotAvailable`, `ErrAllocated`: normalized allocator-facing errors (mapped from bitmap errors).
  - `maxBitsPerBitmap=63`: critical design limit due to bitmap size representation; large IPv6 pools are split across bitmap keys.
  - `prefixLenPerBitmap()` + `minPrefixLen`: ensures host-ID math for IPv6 does not exceed bitmap addressability.
- **Behavioral highlights:**
  - `Add`/`Remove` map addresses to per-range bitmap positions via `netiputil.HostID`.
  - `AddAny` only scans the **first bitmap** (documented limitation for pools larger than `1<<63` addresses).
  - `AddAnyInRange` supports bounded allocation inside sub-prefixes with `SetAnyInRange`.
  - `Len`/`AddrsInPrefix` return `(hi, lo)` uint128-style counts using `bits.Add64`.
- **Dependencies:**
  - Internal: `bitmap` (bit operations + serialization behavior), `netiputil` (host ID/range math), `ipbits` (address + ordinal arithmetic).
  - Stdlib: `net/netip`, `math/bits`, `errors`, `fmt`, `strings`.
- **Integration role:** Acts as a low-level allocation primitive for libnetwork IPAM-like flows where address occupancy, range-local allocation, and prefix counting are required.
- **Risks/edge cases:**
  - Not concurrency-safe (no locking around `bitmaps`/bitmap mutation).
  - `AddAny` may report unavailable even when later bitmap ranges still have free addresses in huge pools.
  - `AddrsInPrefix` panics on internal range-calculation inconsistency (intentional “programming error” guard).
  - `String()` output order is map-iteration dependent for multi-bitmap pools.

### `sources/virtualization-containers/moby/daemon/libnetwork/internal/addrset/addrset_test.go`
- **Purpose:** Validates allocator correctness across IPv4/IPv6, boundary addresses, prefix counting, exhaustion, invalid inputs, and >64-bit cardinality scenarios.
- **Important coverage areas:**
  - `TestIPv4Pool`, `TestIPv6Pool`: first/last address allocation, duplicate detection, removal semantics, `AddAny`/`AddAnyInRange`, and `AddrsInPrefix`.
  - `Test64BitIPv6Range`, `Test32BitIPv6Range`: host-bit index correctness and duplicate error behavior at different IPv6 prefix widths.
  - `TestFullPool`: exhaustion path and `ErrNotAvailable`.
  - `TestNotInPool`, `TestInvalidPool`: out-of-range and invalid-prefix error paths.
  - `Test64BitPlusAllocation`: synthetic full-bitmaps to validate uint128 counting overflow/carry behavior.
- **Key test helpers/symbols:**
  - `uint128Equal` compares `(hi, lo)` as a 128-bit value (with `math/big` for readable diffs).
  - Direct inspection of `as.bitmaps` and bitmap internals for structural assertions.
- **Dependencies:**
  - `gotest.tools/v3/assert` and `cmp` for checks.
  - Stdlib `netip`, `encoding/binary`, `math/big`, `testing`.
- **Integration role:** Locks in allocator contract for higher-level libnetwork callers, especially around deterministic serial allocation and prefix-based accounting.
- **Risks/testing gaps:**
  - Strong coupling to exact error strings and bitmap serialization internals can make refactors noisy.
  - No concurrency/race-oriented tests despite mutable shared state.
  - Heavy white-box setup in `Test64BitPlusAllocation` depends on bitmap binary format stability.

