# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/040/types.go

Source group: `group-033251-01b5408fb7a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/040/types.go`

### Purpose
Implements CNI result type handling for spec `0.4.0` (`types040`), including:
- canonical `Result`/`Interface`/`IPConfig` data structures,
- JSON encoding/decoding for plugin stdout,
- cross-version conversion registration and execution between CNI `0.1.0`/`0.2.0`/`0.3.x`/`0.4.0`.

### Important Symbols and Configuration
- `ImplementedSpecVersion = "0.4.0"`: local canonical spec target.
- `supportedVersions = ["0.3.0", "0.3.1", "0.4.0"]`: accepted versions for `NewResult` and creator registration.
- `init()`: registers up/down converters and creator with internal conversion registry.
- `Result`:
  - Fields: `CNIVersion`, `Interfaces`, `IPs`, `Routes`, `DNS`.
  - Implements `types.Result` via `Version()`, `GetAsVersion()`, `Print()/PrintTo()`.
- Conversion functions:
  - `convertFrom02x`: lifts old `types020.Result` (`IP4`/`IP6`) into 0.4-style `IPs` list + flattened routes.
  - `convertInternal`: deep-copy conversion among 0.3.x/0.4.0-compatible shapes.
  - `convertTo02x`: lossy downgrade to pre-0.3 layout.
- `IPConfig` custom JSON marshal/unmarshal:
  - Uses intermediate `ipConfig` with `types.IPNet` for JSON-safe address encoding.

### Dependencies
- Internal/adjacent CNI packages:
  - `github.com/containernetworking/cni/pkg/types`
  - `github.com/containernetworking/cni/pkg/types/020`
  - `github.com/containernetworking/cni/pkg/types/internal` (converter registry/runtime)
- Stdlib: `encoding/json`, `fmt`, `io`, `net`, `os`.

### Integration Role
This file is a version bridge in CNI plugin result flow:
- Plugin emits result JSON.
- Caller parses via `NewResult` (or generic creator path).
- Consumers normalize via `GetAsVersion`/`convert.Convert`.
- Supports mixed-version plugin/runtime compatibility, especially around schema transition from legacy `IP4/IP6` fields to `IPs[]`.

### Risks and Edge Cases
- `convertTo02x` is intentionally lossy:
  - only first IPv4 and first IPv6 are kept,
  - additional per-family addresses are dropped.
- Downgrade requires at least one valid IP; otherwise returns `cannot convert: no valid IP addresses`.
- Route downgrade depends on destination-family detection (`Dst.IP.To4()`), so malformed/ambiguous route IPs may misclassify.
- `GetAsVersion` mutates receiver if `CNIVersion` is empty (defaults to `0.4.0`), which is convenient but non-pure behavior.
- Type assertions in conversion helpers assume correct dispatch; misuse outside registry path could panic.

### Study Notes
- Focus on how converter registration matrix encodes compatibility policy.
- Track where `types.Result` is consumed in Moby/CNI call paths to see when lossy downgrade can affect networking behavior.
- Compare with adjacent version packages (`types/030`, `types/100+`) to understand schema evolution and backward-compat strategy.

