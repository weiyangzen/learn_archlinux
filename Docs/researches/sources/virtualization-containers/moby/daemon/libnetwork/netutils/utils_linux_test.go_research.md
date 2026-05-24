# Research: sources/virtualization-containers/moby/daemon/libnetwork/netutils/utils_linux_test.go

Source group: `group-032586-68183895c56f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/netutils/utils.go`
- **Purpose:** Cross-platform network utility helpers for MAC/name generation, IP reverse formatting, IPv6 listenability probing, and strict MAC parsing.
- **Important symbols/config:**
  - `GenerateMACFromIP(ip net.IP)`: builds locally administered unicast MAC with fixed first bytes (`0x02`, `0x42`), tail from IPv4 or random bytes when `ip == nil`.
  - `GenerateRandomMAC()`: cryptographically random 6-byte MAC, then masks first byte to enforce unicast/local bits.
  - `GenerateRandomName(prefix, length)`: validates `length > len(prefix)`, fills remaining chars with random hex, truncates to exact requested length.
  - `ReverseIP(IP string)`: reverses IPv4 octets or IPv6 nibbles (including compressed-form expansion) for PTR-style lookup naming.
  - `IsV6Listenable()`: one-time cache (`sync.Once`) of whether `tcp6` listen on `[::1]:0` works; logs debug on failure (notably `ipv6.disable=1`).
  - `MustParseMAC(s)`: panic-on-error parser for invariant contexts.
- **Dependencies:** stdlib `net`, `crypto/rand`, `encoding/hex`, `sync`; containerd logger for debug in IPv6 probe.
- **Integration role:** Shared primitive layer used by platform-specific netutils and higher libnetwork setup paths where deterministic/random identifiers and capability checks are needed.
- **Risks/edge cases:**
  - `GenerateMACFromIP` ignores `rand.Read` error and silently proceeds.
  - `GenerateMACFromIP` uses `ip.To4()`; non-IPv4 non-nil inputs effectively copy zeros into suffix.
  - `ReverseIP` assumes canonical-ish input; malformed or unusual IPv6 textual forms may produce unexpected split/expansion behavior.
  - `MustParseMAC` can crash callers if input is not trusted.
- **Study notes:** This file defines behavioral contracts relied on by Linux-specific interface generation and tests; pay attention to bit-level MAC semantics and one-time capability caching.

### `sources/virtualization-containers/moby/daemon/libnetwork/netutils/utils_freebsd.go`
- **Purpose:** FreeBSD platform stub for reserved-network inference.
- **Important symbols/config:** `InferReservedNetworks(v6 bool) []netip.Prefix` always returns empty slice.
- **Dependencies:** `net/netip` only.
- **Integration role:** Satisfies platform API parity without Linux route/resolv heuristics.
- **Risks/edge cases:** No automatic overlap avoidance on FreeBSD from this utility; behavior depends on external/static network allocation strategy.
- **Study notes:** Confirms reserved-network heuristic is intentionally OS-conditional, not universally available.

### `sources/virtualization-containers/moby/daemon/libnetwork/netutils/utils_linux.go`
- **Purpose:** Linux implementation for discovering host-reserved prefixes and generating unique interface names.
- **Important symbols/config:**
  - `InferReservedNetworks(v6 bool)`:
    - Reads `resolvconf.Path()` and converts nameservers to host prefixes.
    - Filters prefixes by address family matching `v6`.
    - Adds only IPv4 on-link routes via `queryOnLinkRoutes()`.
    - Sorts output with `netiputil.PrefixCompare`.
  - `tryGetNameserversAsPrefix([]byte)`: best-effort resolver config parse; returns `/32` or `/128` prefixes.
  - `queryOnLinkRoutes()`: netlink route scan, keeps routes with `Scope == SCOPE_LINK`, non-nil/non-unspecified destination.
  - `GenerateIfaceName(nlh, prefix, length)`: up to 3 random attempts; checks existence through netlink handle; succeeds only when `LinkNotFoundError`.
- **Dependencies:** internal `resolvconf`, `netiputil`, `nlwrap`, `ns`, `types`; external `vishvananda/netlink`, `pkg/errors`; stdlib `slices`, `os`, `bytes`.
- **Integration role:** Protects Docker dynamic address allocation from host network overlap; provides collision-checked interface naming for libnetwork link creation.
- **Risks/edge cases:**
  - Reserved list is heuristic/best-effort; file read/parse failures and route-query failures are silently tolerated.
  - IPv6 path intentionally omits route heuristic, relying only on nameservers.
  - `GenerateIfaceName` has bounded retries (3), so high-collision environments can fail with internal error.
- **Study notes:** The long comment documents historical routing-heuristic changes and why only on-link routes are trusted; this is key for understanding behavior with VPN/split-tunnel setups.

### `sources/virtualization-containers/moby/daemon/libnetwork/netutils/utils_linux_test.go`
- **Purpose:** Validates Linux netutils behavior for random naming, resolver parsing, MAC randomness, and reserved-prefix inference from routing scope.
- **Important symbols/config:**
  - `TestGenerateRandomName`: checks length validation and prefix/length correctness; performs duplicate check across 16 generated names.
  - `TestGetNameserversAsPrefix`: table-driven parser coverage for empty, comments, inline comments, IPv4, IPv6, and zone-scoped IPv6.
  - `TestUtilGenerateRandomMAC`: ensures generated MACs differ.
  - `TestInferReservedNetworksV4`: with isolated test namespace context, verifies inclusion of `SCOPE_LINK` routes and exclusion of `SCOPE_UNIVERSE`.
  - Helpers `createInterface` and `addRoute` build dummy interface + routes using netlink.
- **Dependencies:** `gotest.tools` assertions, `go-cmp` options, internal `netnsutils`, `netiputil`, external `netlink`.
- **Integration role:** Guards critical heuristics around address-pool conflict detection and identifier generation stability.
- **Risks/edge cases:**
  - Randomness tests are probabilistic (extremely low but non-zero flake chance).
  - `TestInferReservedNetworksV4` intentionally avoids asserting total list size due to ambient `/etc/resolv.conf` variability.
- **Study notes:** Test design reflects best-effort production logic; focus on inclusion/exclusion semantics rather than exact global reserved set.

### `sources/virtualization-containers/moby/daemon/libnetwork/netutils/utils_windows.go`
- **Purpose:** Windows platform stub for reserved-network inference.
- **Important symbols/config:** `InferReservedNetworks(v6 bool) []netip.Prefix` always returns empty slice.
- **Dependencies:** `net/netip` only.
- **Integration role:** Maintains shared API surface while deferring host-overlap heuristics on Windows.
- **Risks/edge cases:** Same as FreeBSD stub: no automatic reserved-prefix discovery from this layer.
- **Study notes:** Confirms Linux-specific logic is not ported here; cross-platform callers must tolerate empty reserved sets.

