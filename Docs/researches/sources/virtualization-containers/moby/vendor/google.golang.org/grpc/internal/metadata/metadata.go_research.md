# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/metadata/metadata.go

Source group: `group-034448-8b75cc589b3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/metadata/metadata.go`

**Purpose**
Provides an internal gRPC helper for attaching `metadata.MD` to `resolver.Address` attributes, retrieving it later, and validating metadata keys/values before use. This is specifically for per-address metadata that flows into SubConn/RPC behavior.

**Important symbols / configuration**
- `mdKeyType`, `mdKey`: typed attribute key (`"grpc.internal.address.metadata"`) used in `resolver.Address.Attributes`.
- `mdValue` (`type mdValue metadata.MD`): wrapper with `Equal(o any) bool` for attribute equality checks.
- `Get(addr resolver.Address) metadata.MD`: reads metadata from address attributes; returns `nil` if absent.
- `Set(addr resolver.Address, md metadata.MD) resolver.Address`: overwrites metadata in address attributes.
- `Validate(md metadata.MD) error`: validates all key/value pairs.
- `ValidateKey(key string) error`:
  - non-empty key required
  - pseudo-headers (`:...`) are skipped
  - allowed chars: `[0-9a-z-_.]`
- `ValidatePair(key string, vals ...string) error`:
  - runs `ValidateKey`
  - skips value validation for `*-bin` keys
  - otherwise enforces printable ASCII (`0x20`–`0x7E`) via `hasNotPrintable`.

**Dependencies**
- Stdlib: `fmt`, `strings`.
- gRPC packages:
  - `google.golang.org/grpc/metadata`
  - `google.golang.org/grpc/resolver`

**Integration role**
- Acts as glue between name resolution (`resolver.Address`) and transport/RPC metadata behavior.
- Enables resolver-produced addresses to carry metadata that is later applied to RPCs over the corresponding SubConn.
- Validation utilities help catch malformed headers before propagation.

**Risks / edge cases**
- `ValidateKey` requires lowercase keys; uppercase header keys fail.
- `-bin` suffix bypasses value checks entirely (intentional for binary metadata), so callers must ensure safe encoding/handling.
- `Equal` compares slice order and exact lengths; semantically equivalent metadata with different ordering is treated unequal.
- `Set` mutates by replacing `addr.Attributes` value for this key (last write wins).

**Study notes**
- This file is internal/experimental and focused on address-scoped metadata transport, not general incoming/outgoing context metadata APIs.
- The ASCII constraints align with HTTP/2/gRPC header expectations for non-binary metadata.
- Useful follow-up: inspect where `Get` is consumed in connection/subconn setup to confirm exact propagation timing.

