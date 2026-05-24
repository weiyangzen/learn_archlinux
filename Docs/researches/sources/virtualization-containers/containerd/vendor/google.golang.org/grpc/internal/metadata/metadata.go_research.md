# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/metadata/metadata.go

Source group: `group-029231-1f9345205577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/metadata/metadata.go`

**Purpose**
- Internal gRPC helper for attaching per-address metadata to `resolver.Address` and validating metadata keys/values.
- Marked experimental; intended for gRPC internals rather than public stable API usage.

**Important symbols / configuration**
- `mdKeyType`, `mdKey`: typed key (`"grpc.internal.address.metadata"`) used in `resolver.Address.Attributes`.
- `type mdValue metadata.MD` with `Equal(o any) bool`: custom equality used when attribute values are compared (length + key/value element checks).
- `Get(addr resolver.Address) metadata.MD`: reads metadata from address attributes.
- `Set(addr resolver.Address, md metadata.MD) resolver.Address`: writes/overrides metadata in address attributes.
- `Validate(md metadata.MD) error`: validates full metadata map via pair validation.
- `ValidateKey(key string) error`: enforces non-empty key; allows pseudo-headers (`:...`) without further checks; otherwise only `[0-9a-z-_.]`.
- `ValidatePair(key string, vals ...string) error`: key validation + value validation; skips value checks for `-bin` keys.
- `hasNotPrintable(msg string) bool`: value check for printable ASCII only (`0x20`–`0x7E`).

**Dependencies**
- Standard library: `fmt`, `strings`.
- gRPC packages: `google.golang.org/grpc/metadata`, `google.golang.org/grpc/resolver`.

**Integration role**
- Bridges resolver output (`resolver.Address`) and RPC metadata propagation by storing metadata in address attributes.
- Supports transport/header safety checks before metadata is used on requests.
- Vendored under containerd’s gRPC dependency tree; likely consumed by resolver/SubConn path internally.

**Risks / edge cases**
- `Set` does not deep-copy `metadata.MD` (map/slices); later mutation of original map/slices can affect stored attributes.
- Validation is strict lowercase for non-pseudo keys; uppercase header keys fail.
- `-bin` values bypass printable check entirely (by design for binary headers).
- Pseudo-headers skip key-character validation.
- `mdValue.Equal` is order-sensitive for value slices; semantically equivalent reordered values are treated unequal.

**Study notes**
- Read alongside `resolver.Address.Attributes` semantics to understand lifecycle and equality-triggered update behavior.
- Confirm where `Validate*` is invoked in call path (pre-send vs resolver ingestion) to assess practical enforcement boundaries.

