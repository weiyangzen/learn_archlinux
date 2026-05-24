# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/020/types.go

Source group: `group-033250-9804a89396fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/020/types.go`

### Purpose
Implements CNI result type handling for spec `0.2.0` (with compatibility to `0.1.0`), including:
- Parsing JSON plugin results into a typed `Result`
- Version conversion registration and execution
- JSON serialization/deserialization for network config structures not natively marshalable (`net.IPNet`)

### Important symbols and configuration
- `ImplementedSpecVersion = "0.2.0"`: canonical version for this package.
- `supportedVersions = []string{"", "0.1.0", "0.2.0"}`:
  - Accepts empty `cniVersion` for backward compatibility.
  - Normalizes empty version to `0.1.0` in `NewResult`.
- `init()`:
  - Registers converters:
    - `"0.1.0" -> "0.2.0"` via `convertFrom010`
    - `"0.2.0" -> "0.1.0"` via `convertTo010`
  - Registers `NewResult` as creator for supported versions.
- `Result`:
  - Fields: `CNIVersion`, `IP4`, `IP6`, `DNS`.
  - Implements `types.Result` behavior via `Version()`, `GetAsVersion()`, `Print()/PrintTo()`.
- `IPConfig`:
  - Fields: `IP net.IPNet`, `Gateway net.IP`, `Routes []types.Route`.
  - Custom JSON marshal/unmarshal using helper struct `ipConfig` with `types.IPNet`.
  - `Copy()` performs deep-copy of routes via `Route.Copy()`.

### Dependencies
- Standard libs: `encoding/json`, `fmt`, `io`, `net`, `os`.
- CNI packages:
  - `github.com/containernetworking/cni/pkg/types`
  - `github.com/containernetworking/cni/pkg/types/internal` (aliased as `convert`) for versioned conversion/creator registry.

### Integration role
- Acts as the versioned result adapter for older CNI plugins/runtimes in vendored Moby context.
- Lets callers ingest mixed/legacy result payloads and normalize/convert to desired version through shared `convert` registry.
- Ensures stdout-printable canonical JSON result format for plugin-runtime contract.

### Risks / edge cases
- `convertFrom010`/`convertTo010` use unchecked type assertions (`from.(*Result)`): wrong concrete type panics.
- Conversion guard uses `panic` when called with unexpected `toVersion`; assumes registry correctness.
- `IPConfig.Copy()` copies `net.IPNet`/`net.IP` by value only; underlying IP byte slices may still alias in some cases.
- `GetAsVersion()` mutates receiver (`r.CNIVersion` set when empty), which may be surprising in shared-object flows.

### Study notes
- This file demonstrates legacy-version bridging using a central conversion registry pattern.
- The `ipConfig` surrogate type is the key technique for marshaling `net.IPNet`.
- Compatibility behavior differs by path:
  - `NewResult`: empty version becomes `0.1.0`
  - `GetAsVersion`: empty version becomes highest implemented (`0.2.0`)
  This is intentional but worth remembering when tracing version outcomes.

