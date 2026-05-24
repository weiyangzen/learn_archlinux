# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/100/types.go

Source group: `group-028807-11bbfabea500`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/100/types.go`

- **Purpose**
  - Implements CNI result types for spec `1.0.0`/`1.1.0` (`types100` package), including JSON serialization, version negotiation, and conversion to/from older CNI result schemas (`0.1.x`/`0.2.x`/`0.3.x`/`0.4.0`).
  - Acts as the compatibility layer allowing callers/plugins to consume or emit results across mixed CNI versions.

- **Important symbols and configuration**
  - `ImplementedSpecVersion = "1.1.0"` and `supportedVersions = []string{"1.0.0","1.1.0"}` define accepted in-package result versions.
  - `init()` registers converters via `convert.RegisterConverter` for up/down conversion paths and a creator via `convert.RegisterCreator`.
  - Core type: `Result` (`CNIVersion`, `Interfaces`, `IPs`, `Routes`, `DNS`) implements `types.Result` methods:
    - `Version()`
    - `GetAsVersion(version string)` (defaults empty `CNIVersion` to `1.1.0`)
    - `Print()/PrintTo()`
  - `Result.MarshalJSON()` removes `dns` when empty (custom omit behavior not handled by default struct tags).
  - `NewResult`, `GetResult`, `NewResultFromResult` are entry points for parse/assert/convert workflows.
  - Data types:
    - `Interface` includes extended fields (`Mtu`, `SocketPath`, `PciID`) beyond older conversion structs.
    - `IPConfig` has custom JSON marshal/unmarshal through internal `ipConfig` using `types.IPNet`.
  - Utility helpers: `Int(v int) *int`, `Copy()` methods on `Interface` and `IPConfig`.

- **Dependencies**
  - Standard lib: `encoding/json`, `fmt`, `io`, `net`, `os`.
  - CNI packages:
    - `github.com/containernetworking/cni/pkg/types`
    - `github.com/containernetworking/cni/pkg/types/040` (aliased `types040`)
    - `github.com/containernetworking/cni/pkg/types/internal` (aliased `convert`)

- **Integration role**
  - Used by runtime/plugin plumbing where results move through generic `types.Result` interfaces.
  - Centralizes conversion logic so components can request a target version without manually mapping fields.
  - Bridges legacy ecosystems by routing `0.2.x <-> 0.4.0 <-> 1.0/1.1` conversions.

- **Risks and edge cases**
  - Multiple conversions use direct type assertions (for example `from.(*Result)`, `from.(*types040.Result)`); wrong registration/type flow can panic.
  - Conversion to `0.4.0` derives IP version (`"4"`/`"6"`) from `Address.IP.To4()`, so malformed/missing IPs could misclassify.
  - Some `Interface` fields (`Mtu`, `SocketPath`, `PciID`) are not mapped in `04x` converters, so down/up conversion may lose newer metadata.
  - `GetAsVersion` mutates receiver by filling empty `CNIVersion`; subtle if shared instance is reused concurrently.

- **Study notes**
  - This file is primarily an adapter/compatibility layer, not business logic.
  - Conversion strategy is intentionally staged through `0.4.0` for old versions, reducing direct N×M conversion complexity.
  - Custom DNS omission and IPConfig JSON wrappers are key serialization details likely to affect wire compatibility/tests.

