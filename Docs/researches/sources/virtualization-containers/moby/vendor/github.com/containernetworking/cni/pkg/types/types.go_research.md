# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/types.go

Source group: `group-033249-5da9c7c59426`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/args.go`

- **Purpose:** Reflection-based parser for CNI `args` strings (`K=V;K2=V2`) into typed struct fields, plus small text-unmarshal helper types for bool/string.
- **Important symbols/configuration:**
  - `UnmarshallableBool`, `UnmarshallableString`: adapters so fields satisfy `encoding.TextUnmarshaler`.
  - `CommonArgs.IgnoreUnknown`: control flag for unknown key handling.
  - `LoadArgs(args, container)`: core parser; requires `container` to be pointer-to-struct fields matching arg keys by exact field name.
  - `UnmarshalableArgsError`: typed wrapper for unmarshalling-shape/type failures.
- **Dependencies:** `encoding` (TextUnmarshaler), `reflect`, `strings`, `fmt`.
- **Integration role:** Shared utility used by CNI plugins/types to decode runtime `CNI_ARGS`-style input into plugin-specific arg structs while allowing strict/lenient unknown-key behavior.
- **Risks/edge cases:**
  - `strings.Split(pair, "=")` requires exactly one `=`; values containing `=` fail.
  - Key lookup is case-sensitive and tied to Go field names (not JSON tags).
  - `GetKeyField("IgnoreUnknown", ...)` assumes embedded `CommonArgs`; missing field can cause runtime panic when `.Bool()` is called on invalid reflect value.
  - Reflection path is runtime-checked only; malformed container types fail late.
- **Study notes:** This file enforces a contract: arg structs should embed `CommonArgs` and use field types implementing `TextUnmarshaler` (or pointers to them) for safe decoding.

## `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/types.go`

- **Purpose:** Core CNI shared types for network/plugin config, result interface, DNS/IPAM/route models, JSON (un)marshal helpers, and standardized error codes.
- **Important symbols/configuration:**
  - `IPNet` + `ParseCIDR` + custom JSON methods: makes `net.IPNet` JSON-friendly.
  - `PluginConf` (`cniVersion`, `name`, `type`, `capabilities`, `ipam`, `dns`, `prevResult`, GC attachments).
  - `PluginConf.MarshalJSON()`: removes `dns` when empty to avoid emitting `{}`.
  - `NetConfList`: list config with `disableCheck`, `disableGC`, plugin chain.
  - `Result` interface and `PrintResult`: version negotiation + output path.
  - `DNS`, `IPAM` helpers: `IsEmpty`, `Copy`.
  - `Route` + marshal/unmarshal via internal `route` struct.
  - Well-known CNI error constants and `Error` type with printable JSON.
- **Dependencies:** `encoding/json`, `fmt`, `io`, `net`, `os`.
- **Integration role:** Defines serialization contracts and common runtime objects exchanged between CNI plugin components and callers; acts as compatibility layer across CNI versions and plugin result formats.
- **Risks/edge cases:**
  - `PluginConf.MarshalJSON` performs marshal→unmarshal(map)→marshal; adds overhead and can normalize representation.
  - `Route.Copy` deep-copies `Table`/`Scope` pointers, but `GW` (`net.IP`) and `Dst` internals remain shallow-copied slice-backed data.
  - `prettyPrint` writes directly to `stdout`; callers needing alternate sinks must use other paths.
  - Error code constants are sparse (`11`, `999`) by spec; consumers should not assume contiguous enums.
- **Study notes:** This file is the type boundary for CNI interoperability. Focus review on JSON wire behavior (`omitempty`, custom marshalers), version-conversion through `Result`, and copy semantics for mutable network structs.

