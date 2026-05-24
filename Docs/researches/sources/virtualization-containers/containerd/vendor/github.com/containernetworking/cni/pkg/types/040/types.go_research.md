# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/040/types.go

Source group: `group-028806-59a22192f1e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/040/types.go`

### Purpose
Defines CNI result data structures and version-conversion logic for spec `0.4.0` (package `types040`), including:
- Parsing/creating results from JSON
- Converting results between CNI spec versions (`0.1.0`/`0.2.0`/`0.3.x`/`0.4.0`)
- JSON marshal/unmarshal behavior for IP config fields

### Important Symbols / Configuration
- `ImplementedSpecVersion = "0.4.0"`
- `supportedVersions = []{"0.3.0","0.3.1","0.4.0"}`
- `init()` registers converters via internal `convert` registry:
  - Up-convert: `0.1.0`, `0.2.0` -> 0.3+/0.4 using `convertFrom02x`
  - Cross/adjacent: `0.3.0`/`0.3.1` <-> `0.4.0` via `convertInternal`
  - Down-convert to `0.1.0`/`0.2.0` via `convertTo02x`
  - Registers `NewResult` creator for supported versions
- Core types:
  - `Result` (`CNIVersion`, `Interfaces`, `IPs`, `Routes`, `DNS`)
  - `Interface` (`Name`, `Mac`, `Sandbox`)
  - `IPConfig` (`Version`, `Interface` index pointer, `Address`, `Gateway`)
- Helpers:
  - `GetAsVersion`, `NewResultFromResult`, `GetResult`
  - `Copy()` methods for deep-ish cloning
  - `Int(v int) *int` pointer helper
  - `Print`/`PrintTo` for JSON output

### Dependencies
- Stdlib: `encoding/json`, `fmt`, `io`, `net`, `os`
- CNI packages:
  - `github.com/containernetworking/cni/pkg/types`
  - `github.com/containernetworking/cni/pkg/types/020` (legacy result model)
  - `github.com/containernetworking/cni/pkg/types/internal` (converter registry + dispatch)

### Integration Role
This file is the compatibility bridge allowing container runtimes/plugins (here vendored under containerd) to exchange CNI results across multiple spec generations. It normalizes result handling in runtime code by offering one implemented version (`0.4.0`) with deterministic up/down conversion paths.

### Risks / Behavioral Edges
- **Lossy downgrade:** `convertTo02x` keeps only first IPv4 and first IPv6 address; extra IPs are dropped by design.
- **Route attachment depends on IP family presence:** routes are copied only if corresponding `IP4`/`IP6` exists in downgraded result.
- **Hard failure on no IPs for 0.2.0 and earlier:** returns `cannot convert: no valid IP addresses`.
- **Type assertions assume converter contract:** e.g., `from.(*Result)`, `from.(*types020.Result)` would panic if registry usage is wrong.
- **Default version mutation:** `GetAsVersion` mutates `r.CNIVersion` to `0.4.0` when empty, which may hide producer omissions.

### Study Notes
- Conversion logic is intentionally conservative: preserves DNS/routes where representable, but enforces old-format constraints.
- `IPConfig` custom JSON type uses `types.IPNet` wrapper for marshal/unmarshal compatibility.
- `Copy()` methods avoid aliasing of pointer fields (`Interface`) but `net.IP`/`net.IPNet` slice semantics are still shallow by value copy patterns; review callers if mutability is a concern.

