# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/hashable/net_test.go

Source group: `group-032551-8b248b23e9f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/internal/hashable/net.go`

- **Purpose**
  - Provides hashable network identity types for libnetwork internals where native types (`net.HardwareAddr`, some composite forms) are inconvenient as map keys.

- **Important symbols / configuration**
  - `type MACAddr uint64`: stores a 48-bit MAC-48 value in integer form.
  - `MACAddrFromSlice(net.HardwareAddr) (MACAddr, bool)`: accepts only 6-byte input.
  - `MACAddrFrom6([6]byte) MACAddr`: packs bytes with big-endian-style shifts.
  - `ParseMAC(string) (MACAddr, error)`: delegates parsing to `net.ParseMAC`, then enforces MAC-48 length.
  - `(MACAddr) AsSlice() []byte` / `(MACAddr) String() string`: conversion back to byte/string representations.
  - `type IPMAC struct { ip netip.Addr; mac MACAddr }`: hashable tuple for `(IP, MAC)` keying.
  - `IPMACFrom`, `IP()`, `MAC()`, `String()` accessors/formatter.

- **Dependencies**
  - Standard library only: `net`, `net/netip`.

- **Integration role**
  - Likely used as map/set keys in libnetwork datapaths (e.g., neighbor/endpoint association) where deterministic equality and comparability are required.

- **Risks / edge cases**
  - Non-48-bit MAC formats (EUI-64, InfiniBand-style, etc.) are explicitly rejected.
  - `MACAddrFromSlice` returns zero on invalid length; callers must check `ok` to avoid silently treating invalid input as `00:00:00:00:00:00`.
  - `AsSlice` allocates a fresh small array-backed slice each call (usually fine, but relevant in very hot paths).

- **Study notes**
  - This package is intentionally narrow: “make unhashable network values hashable” with clear round-trip behavior and strict MAC-48 validation.


### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/internal/hashable/net_test.go`

- **Purpose**
  - Verifies hashability, encoding/decoding correctness, parsing validation, and accessor behavior for `MACAddr` and `IPMAC`.

- **Important symbols / test focus**
  - Compile-time hashability assertions:
    - `_ map[MACAddr]bool`
    - `_ map[IPMAC]bool`
  - `TestMACAddrFrom6`: byte-pack/unpack round-trip.
  - `TestMACAddrFromSlice`: valid input and invalid lengths (`5`, `7`, empty, `nil`).
  - `TestParseMAC`: accepts canonical MAC-48, rejects overlength address.
  - `TestMACAddr_String`: formatting including zero value.
  - `TestIPMACFrom`: constructor + accessor correctness.

- **Dependencies**
  - Standard library: `net`, `net/netip`, `testing`.
  - External test helpers: `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`.

- **Integration role**
  - Acts as behavioral contract for conversion/parsing semantics relied on by upstream libnetwork code using these types as stable keys.

- **Risks / gaps**
  - Tests are mostly positive-path plus basic invalid lengths; they do not stress broader `net.ParseMAC` accepted formats (dash/dot forms, uppercase/lowercase variants).
  - No explicit tests for `IPMAC.String()` formatting stability across IPv4/IPv6 or invalid `netip.Addr` forms.

- **Study notes**
  - The test set is compact but targeted: comparability, strict MAC-48 enforcement, and deterministic representation are the central guarantees.

