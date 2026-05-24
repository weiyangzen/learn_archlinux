# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/100/types.go

Source group: `group-033252-86f730d61b3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/100/types.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/100/types.go)

**Purpose**
- Implements CNI result types for spec `1.0.0`/`1.1.0` (`ImplementedSpecVersion = "1.1.0"`), plus cross-version conversion glue.
- Defines runtime result model (`Result`, `Interface`, `IPConfig`) and JSON behavior used for plugin stdout serialization.

**Important symbols / configuration**
- `supportedVersions = []{"1.0.0","1.1.0"}` gates accepted result versions in `NewResult`.
- `init()` registers converters/creator via internal `convert` registry for:
  - up-convert: `0.1/0.2 -> 1.x` (via `0.4.0`), `0.3.x/0.4.0 -> 1.x`, `1.0.0 -> 1.1.0`
  - down-convert: `1.x -> 0.3.x/0.4.0`, `1.x -> 0.1/0.2`, `1.1.0 -> 1.0.0`
- `Result.MarshalJSON()` explicitly removes `dns` when empty (default Go omitempty would still emit empty struct).
- `GetAsVersion()` sets empty `CNIVersion` to highest implemented version before conversion.

**Dependencies**
- External CNI packages:
  - `github.com/containernetworking/cni/pkg/types`
  - `.../types/040` for legacy conversion
  - `.../types/internal` conversion registry/runtime
- Stdlib: `encoding/json`, `fmt`, `io`, `net`, `os`.

**Integration role**
- Vendor compatibility layer enabling Moby/container networking code to consume/emit CNI results across multiple spec generations.
- Central bridge between typed in-memory result and wire JSON output (`Print`, `PrintTo`, custom marshaling).

**Risks / edge cases**
- Converter functions use concrete type assertions (e.g., `from.(*Result)`, `from.(*types040.Result)`); misuse can panic if registry wiring/caller contracts break.
- `GetAsVersion()` mutates receiver (`CNIVersion`) when empty; surprising side effect if shared object reused.
- Down-conversion to `types040.Interface` drops newer fields (`Mtu`, `SocketPath`, `PciID`) by design.
- `MarshalJSON()` performs marshal→unmarshal→map-delete→marshal roundtrip; higher overhead but functional.

**Study notes**
- Conversion path is intentionally staged (`1.x <-> 0.2x` goes through `0.4.0`) to minimize direct pairwise logic.
- `IPConfig` uses custom JSON wrapper (`ipConfig`) to serialize `net.IPNet` through `types.IPNet`.
- `Copy()` helpers mostly shallow-copy structs with explicit pointer-value duplication for `Interface` index fields.

