# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/types.go

Source group: `group-028804-0d0e7adc16a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/args.go`

- **Purpose**: Parses CNI `args` strings (`K=V;K2=V2`) into typed Go structs via reflection and `encoding.TextUnmarshaler`.
- **Important symbols/config**:
  - `UnmarshallableBool`, `UnmarshallableString`: wrapper types to attach `UnmarshalText`.
  - `CommonArgs.IgnoreUnknown`: embedded control flag for unknown key handling.
  - `LoadArgs(args, container)`: core parser; assigns fields by struct field name, unmarshals textual values, tracks unknown pairs.
  - `UnmarshalableArgsError`: distinguishes interface/type unmarshalling errors.
  - `GetKeyField`: `reflect.Value` helper (`v.Elem().FieldByName`).
- **Dependencies**:
  - Standard library only: `encoding`, `fmt`, `reflect`, `strings`.
  - Implicit dependency on caller passing a pointer to struct with exported fields implementing `encoding.TextUnmarshaler` (directly or addressable).
- **Integration role**:
  - Shared CNI utility used by plugin arg structs to decode runtime argument strings consistently.
  - `IgnoreUnknown` enables forward compatibility and mixed-version behavior where extra args may appear.
- **Risks / edge cases**:
  - Uses `strings.Split(pair, "=")` (not `SplitN`): values containing `=` are rejected as invalid pairs.
  - Reflection assumes pointer-to-struct; wrong container shape can panic (`Elem()` / field access patterns).
  - Unknown-arg behavior depends on exact `IgnoreUnknown` field name and embedding convention.
  - Typos in type names (`Unmarshallable*`, `UnmarshalableArgsError`) are stable API artifacts but easy to misread.
- **Study notes**:
  - Field matching is by **Go struct field name**, not JSON tag.
  - Pointer fields are allocated on demand before unmarshalling.
  - Boolean parsing is strict: only `1/0/true/false` (case-insensitive after lowercase).

## `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/types.go`

- **Purpose**: Defines core CNI type system: plugin/network config structs, DNS/IP/route models, result/error interfaces, and JSON helpers.
- **Important symbols/config**:
  - `PluginConf` (aliased as deprecated `NetConf`): core plugin config (`CNIVersion`, `Type`, `Capabilities`, `IPAM`, `DNS`, `PrevResult`, GC attachments).
  - `NetConfList`: ordered plugin chain with `DisableCheck` and `DisableGC`.
  - `Result` interface + `PrintResult`: cross-version result conversion/printing contract.
  - `IPNet`, `Route` custom JSON marshal/unmarshal wrappers around `net.IPNet`.
  - `DNS.IsEmpty`, `DNS.Copy`; `Route.Copy`, `Route.String`.
  - CNI well-known error code constants and `Error` type (`Code`, `Msg`, `Details`).
- **Dependencies**:
  - Standard library: `encoding/json`, `fmt`, `io`, `net`, `os`.
  - Semantic dependency on CNI spec versions and error code conventions.
- **Integration role**:
  - Foundational shared model layer used across CNI plugins/runtime for config ingestion, result normalization, and error reporting.
  - `PluginConf.MarshalJSON` removes empty `dns` to preserve expected wire format behavior.
  - `ValidAttachments` supports GC operation inputs (`cni.dev/valid-attachments`).
- **Risks / edge cases**:
  - `PluginConf.MarshalJSON` round-trips through `map[string]interface{}`; can lose strict typing/order and adds overhead.
  - `IPAM.IsEmpty` / `DNS.IsEmpty` are narrow emptiness checks; future fields require updates.
  - `Route.Copy` shallow-copies `GW` (`net.IP` slice semantics), so underlying byte slice may be shared.
  - `prettyPrint` writes directly to `stdout`; caller controls destination only through `Result.PrintTo`, not this helper.
- **Study notes**:
  - `ParseCIDR` preserves host IP in returned `IPNet` (`ipn.IP = ip`), not just network base.
  - Deprecated alias `NetConf` indicates migration pressure toward `PluginConf`.
  - `PrevResult` dual representation (`RawPrevResult` + parsed `Result`) is a key compatibility pattern.

