# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/metadata/metadata.go

Source group: `group-035963-cc73f5bc74d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/metadata/metadata.go`

### Purpose
Internal gRPC helper for attaching and validating per-address metadata on `resolver.Address` objects. It enables metadata to travel with resolved backend addresses so RPCs sent over SubConns created from those addresses inherit this metadata.

### Important symbols and configuration
- `type mdKeyType string` / `const mdKey`: Typed attribute key (`"grpc.internal.address.metadata"`) used to store metadata in `resolver.Address.Attributes`.
- `type mdValue metadata.MD`: Wrapper type for stored metadata.
- `func (m mdValue) Equal(o any) bool`: Custom deep-ish equality for metadata map values, likely used by attribute comparison/change detection.
- `Get(addr resolver.Address) metadata.MD`: Reads metadata from address attributes; returns `nil` if absent.
- `Set(addr resolver.Address, md metadata.MD) resolver.Address`: Stores/overrides metadata in attributes via `WithValue`.
- Validation helpers:
  - `Validate(md metadata.MD) error`: Validates all key/value pairs.
  - `ValidateKey(key string) error`: Enforces non-empty keys and allowed chars `[0-9a-z-_.]`; skips pseudo-headers (`:...`).
  - `ValidatePair(key string, vals ...string) error`: Key validation + value validation (printable ASCII only) except `-bin` keys.
  - `hasNotPrintable(msg string) bool`: ASCII range check `%x20-%x7E`.

### Dependencies
- Standard library: `fmt`, `strings`.
- gRPC packages:
  - `google.golang.org/grpc/metadata` (`metadata.MD`)
  - `google.golang.org/grpc/resolver` (`resolver.Address`, attributes storage)

### Integration role
- Sits in vendored gRPC internal layer under Podman source tree.
- Acts as a bridge between name resolution results (`resolver.Address`) and transport/RPC metadata propagation.
- Validation utilities protect metadata correctness before transport use, matching gRPC header constraints (with `-bin` exception semantics).

### Risks and edge cases
- `Set` calls `addr.Attributes.WithValue(...)`; if `WithValue` were ever not nil-safe, this could panic (current gRPC API generally supports chaining from nil-like attributes).
- `mdValue.Equal` compares map contents and value order; metadata values with same members but different slice ordering are considered different.
- Validation is strict lowercase for keys; uppercase keys fail.
- Non-ASCII/non-printable value bytes are rejected except for `-bin` keys, which bypass value checks.

### Study notes
- This file is marked experimental in package comment.
- Key design pattern: typed attribute keys + custom equality wrappers to support stable resolver/address diff behavior.
- Validation logic mirrors HTTP/2/gRPC metadata expectations: pseudo-header bypass, binary metadata suffix handling, printable ASCII enforcement for non-binary headers.

