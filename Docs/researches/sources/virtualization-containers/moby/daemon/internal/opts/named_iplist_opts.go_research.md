# Research: sources/virtualization-containers/moby/daemon/internal/opts/named_iplist_opts.go

Source group: `group-032478-824557aa8c6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/opts/host_gateway_opts.go`

**Purpose**
- Validates host-gateway IP configuration constraints: at most one IPv4 and at most one IPv6 in a provided list.

**Important symbols / configuration**
- `ValidateHostGatewayIPs([]netip.Addr) error`
- Uses two flags (`have4`, `have6`) to enforce cardinality per IP family.
- Returns explicit errors:
  - `"only one IPv4 host gateway IP address can be specified"`
  - `"only one IPv6 host gateway IP address can be specified"`

**Dependencies**
- Standard library only: `errors`, `net/netip`.

**Integration role**
- Acts as a guardrail validator likely called after CLI/config parsing and before daemon network setup.
- Complements list-style parsing by enforcing semantic constraints not captured by syntax parsing alone.

**Risks**
- Non-IPv4 addresses are treated as IPv6 path (`else` branch); this assumes parsed `netip.Addr` values are valid concrete addresses.
- No duplicate-address detection within same family beyond count; semantic duplicates across sources must be handled elsewhere.

**Study notes**
- `netip.Addr` is a modern, value-type IP representation; good for avoiding `net.IP` ambiguity.
- This function is intentionally minimal and deterministic, suitable for early config validation.

---

## `sources/virtualization-containers/moby/daemon/internal/opts/named_iplist_opts.go`

**Purpose**
- Implements a named option wrapper for accumulating IP addresses into `[]netip.Addr` from string inputs.

**Important symbols / configuration**
- `type NamedIPListOpts struct { name string; ips *[]netip.Addr }`
- `NewNamedIPListOptsRef(name string, values *[]netip.Addr) *NamedIPListOpts`
- `Set(value string) error`: parses via `netip.ParseAddr` and appends on success.
- `String() string`: prints underlying slice or empty string when empty.
- `Type() string`: returns `"list"`.
- `Name() string`: exposes config field name.

**Dependencies**
- Standard library: `fmt`, `net/netip`.

**Integration role**
- Fits command-line/config option frameworks expecting `Set/String/Type` methods.
- Pointer-to-slice design means parsed values directly mutate shared daemon config state.

**Risks**
- No internal deduplication or family constraints; callers must add validators (e.g., `ValidateHostGatewayIPs`).
- `String()` output uses Go default formatting, which is stable enough for diagnostics but not a strict serialization format.

**Study notes**
- This is a low-level parser/collector, not a policy layer.
- Naming support (`Name()`) indicates coupling with a “named option” interface used for mapping CLI flags to config fields.

---

## `sources/virtualization-containers/moby/daemon/internal/opts/opts.go`

**Purpose**
- Provides generic `key[=bool]` option parsing into `map[string]bool`, plus a named variant for config-binding metadata.

**Important symbols / configuration**
- `type SetOpts struct { values map[string]bool }`
- `Set(value string) error`:
  - Splits with `strings.Cut(value, "=")`.
  - Empty key rejected (`invalid option name`).
  - Missing `=` implies `true`.
  - Explicit value parsed by `strconv.ParseBool` (`1/0/true/false` etc.).
- `GetAll() map[string]bool`, `String()`, `Type() == "map"`.
- `NewSetOpts(values map[string]bool)`: initializes map when nil.
- `type NamedSetOpts struct { SetOpts; name string }`
- `NewNamedSetOpts`, `Name()`.
- Compile-time interface assertion: `var _ opts.NamedOption = &NamedSetOpts{}`.

**Dependencies**
- Standard library: `errors`, `fmt`, `strconv`, `strings`.
- Internal package: `github.com/moby/moby/v2/daemon/pkg/opts` (for `NamedOption` contract).

**Integration role**
- Shared parser for daemon flags/config entries that behave like feature toggles or capability maps.
- `NamedSetOpts` bridges parsed values into broader option-registration/config reflection infrastructure.

**Risks**
- Last write wins for duplicate keys; no warning on override.
- Parsing accepts broad `ParseBool` inputs; if stricter policy is needed, it must be enforced externally.
- `GetAll()` returns internal map directly (mutable by caller), so encapsulation is intentionally loose.

**Study notes**
- The split behavior (`strings.Cut`) preserves values containing `=` after first delimiter.
- Implicit-true (`feature-x`) supports ergonomic enable flags.

---

## `sources/virtualization-containers/moby/daemon/internal/opts/opts_test.go`

**Purpose**
- Verifies behavior of `SetOpts` and `NamedSetOpts` parsing, serialization, map content, naming, and error handling.

**Important symbols / configuration**
- `TestSetOpts`
- `TestNamedSetOpts`
- Assertions cover:
  - Truthy/falsy parsing (`1`, `true`, `0`, `false`, missing `=value`)
  - Expected `String()` representation
  - Exact map contents via deep equality
  - Error cases:
    - invalid bool text
    - empty bool value after `=`
    - empty key (`=true`)

**Dependencies**
- `testing`
- `gotest.tools/v3/assert`
- `gotest.tools/v3/assert/cmp`

**Integration role**
- Locks down CLI/config parsing contract to prevent regressions in option semantics.
- Confirms named wrapper preserves base parser behavior and adds only naming metadata.

**Risks**
- Test checks exact `fmt` map string ordering; map iteration order in Go is not guaranteed, so this assertion could be flaky across runtimes/toolchains.
- No direct tests for nil-map initialization path via `NewSetOpts(nil)`.

**Study notes**
- Strong coverage for parse/error paths; weakest point is reliance on exact string format for maps.
- Additional resilience would come from asserting semantic content only (map equality) and not map string order.

