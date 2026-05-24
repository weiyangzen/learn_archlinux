# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/attributes/attributes.go

Source group: `group-035927-a4fcdf656cf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/attributes/attributes.go`

**Purpose**
`attributes` provides a small immutable key/value container for gRPC internals. It uses a persistent parent-linked chain so each `WithValue()` returns a new view without mutating prior instances.

**Important symbols and behavior**
- `type Attributes struct { parent *Attributes; key, value any }`
  - Represents one node in a chain (latest entry + link to previous state).
- `New(key, value any) *Attributes`
  - Creates a single-node attributes set.
- `WithValue(key, value any) *Attributes`
  - Appends/overrides by adding a new head node; no deletion support.
- `Value(key any) any`
  - Linear lookup from newest to oldest; first match wins.
- `Equal(o *Attributes) bool`
  - Logical map-equality across deduplicated keys.
  - If value implements `Equal(o any) bool`, that method is used; otherwise `!=`.
- `all() iter.Seq2[any, any]`
  - Iterates unique keys in newest-first order using a `seen` map.
- `String()` / `MarshalJSON()`
  - Debug-oriented rendering; JSON marshal is intentionally one-way (not for unmarshal).

**Dependencies / configuration signals**
- Standard libs: `fmt`, `strings`.
- Go 1.22+ style packages: `iter`, `maps` (`maps.Collect` usage).
- Package is marked **Experimental** in comments (upstream API stability warning).

**Integration role**
This is a shared utility used by gRPC components (resolver, balancer, transport metadata paths) to pass extensible metadata without tight coupling between packages. In this repo, it is vendored under Podman’s gRPC dependency tree.

**Risks and edge cases**
- Keys must be hashable/comparable; violating this can panic in equality/iteration paths (`map[any]...`, interface `==`).
- `Value()` cannot distinguish “missing key” from “present with untyped nil”.
- `Equal()` fallback `v != ov` can panic for non-comparable value types unless wrapped with custom `Equal`.
- Custom `Equal` is invoked from `a`’s value side only; if implementations are non-symmetric, behavior can be surprising.
- Lookup and iteration are O(chain length); heavy layering may have cost.

**Study notes**
- Treat as a functional/persistent map with shadowing, not a mutable map.
- Prefer typed sentinel/wrapper values over raw `nil`.
- For map/slice-like values, provide wrapper types with `Equal` to avoid comparability issues.
- `MarshalJSON` output is for diagnostics, not a durable serialization contract.

