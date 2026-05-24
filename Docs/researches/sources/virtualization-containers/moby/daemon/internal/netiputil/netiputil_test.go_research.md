# Research: sources/virtualization-containers/moby/daemon/internal/netiputil/netiputil_test.go

Source group: `group-032476-32e48f5060eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/daemon/internal/netiputil/netiputil.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/netiputil/netiputil.go)

- **Purpose**
  - Internal adapter/helpers for `netip`-first IP/prefix logic in Moby daemon code, including compatibility behaviors with older `net`/Engine API expectations.

- **Important symbols**
  - `ToIPNet` / `ToPrefix`: conversion bridge between `netip.Prefix` and `*net.IPNet`, with strict validity checks.
  - `HostID`, `SubnetRange`, `LastAddr`, `PrefixAfter`: bit/arithmetic helpers for subnet math.
  - `PrefixCompare`: sort comparator (`address` first, then shorter prefix first when same address).
  - `Unmap`, `ParseCIDR`: preserve legacy behavior for IPv4-mapped IPv6 prefixes (mask truncation semantics).
  - `MaybeParse` + typed wrappers: optional parsing helpers that treat empty string as “no value”.

- **Dependencies**
  - Stdlib: `net`, `net/netip`.
  - Internal: `github.com/moby/moby/v2/daemon/libnetwork/ipbits` (bit extraction/addition primitives).

- **Integration role**
  - Sits at boundaries where daemon/libnetwork code needs deterministic prefix math plus backward-compatible parsing behavior.
  - Helps migrate/operate with `netip` while still interoperating with older `net.IPNet` consumers.

- **Risks / edge cases**
  - `HostID` explicitly undefined if `bits > addr.BitLen()`.
  - `SubnetRange` uses `uint64`; very large IPv6 host spaces can exceed practical representation/shift limits.
  - `ToPrefix` rejects masks whose byte length is not exactly 4 or 16, so non-canonical masks are dropped.
  - `Unmap` intentionally produces surprising mask changes (e.g., mapped IPv6 `/24` becomes IPv4 `/0`) due to API contract compatibility.

- **Study notes**
  - The core design is “modern `netip` math + legacy API semantics where required”.
  - Read this together with `ipbits` to fully verify overflow/wrap behavior for IPv6-heavy paths.

---

### [sources/virtualization-containers/moby/daemon/internal/netiputil/netiputil_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/netiputil/netiputil_test.go)

- **Purpose**
  - Validates subnet arithmetic and compatibility semantics, especially `LastAddr`, `PrefixAfter`, `Unmap`, `ParseCIDR`, and generic `MaybeParse`.

- **Important symbols / scenarios covered**
  - `TestLastAddr`: IPv4 and IPv6 end-of-prefix computation.
  - `TestPrefixAfter`: next-prefix stepping for equal/larger/smaller prefix sizes, plus wraparound-to-invalid case.
  - `TestUnmap`: zero-value prefix remains invalid.
  - `TestParseCIDR`: compares results against legacy `net.ParseCIDR`-style behavior and checks invalid-input failure.
  - `TestMaybeParse`: empty-string success with zero value, invalid parse failure, valid parse success.

- **Dependencies**
  - Stdlib: `net`, `net/netip`, `testing`.
  - Test libs: `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`.

- **Integration role**
  - Acts as regression guard for the Engine API’s historical CIDR parsing behavior while validating new `netiputil` math primitives.

- **Risks / gaps**
  - No direct tests for `ToIPNet`, `ToPrefix`, `HostID`, `SubnetRange`, `PrefixCompare`, `AddrPortFromNet`, `MaybeParsePrefix`, `MaybeParseCIDR`.
  - Assertions like `assert.Check(t, err)` rely on gotest.tools behavior and are less explicit than `assert.NilError`/`err != nil` checks, which may reduce readability.

- **Study notes**
  - The most important behavioral contract here is CIDR parsing equivalence with legacy logic plus mapped-address unmapping quirks.
  - Expanding coverage around conversion and range helpers would reduce regression risk in network edge cases.

