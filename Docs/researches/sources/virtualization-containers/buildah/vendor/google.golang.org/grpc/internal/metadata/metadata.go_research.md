# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/metadata/metadata.go

Source group: `group-028185-c17e432a8138`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/metadata/metadata.go`

**Purpose**
- Provides internal gRPC helpers to attach per-address metadata (`metadata.MD`) to `resolver.Address.Attributes`, retrieve it later, and validate metadata keys/values before use.
- Marked experimental; intended for internal transport/resolver integration rather than general app API use.

**Important symbols / behavior**
- `mdKeyType`, `mdKey`: typed attribute key (`"grpc.internal.address.metadata"`) used to store metadata in address attributes.
- `mdValue` (`type mdValue metadata.MD`): wrapper type with `Equal(o any) bool` for structural equality of metadata maps and value slices.
- `Get(addr resolver.Address) metadata.MD`: reads metadata from `addr.Attributes`; returns `nil` if absent.
- `Set(addr resolver.Address, md metadata.MD) resolver.Address`: stores/overrides metadata in address attributes via `WithValue`.
- `Validate(md metadata.MD) error`: validates all map entries using `ValidatePair`.
- `ValidateKey(key string) error`:
  - non-empty required,
  - pseudo-headers (`:...`) skipped,
  - allowed chars: `[a-z0-9._-]`.
- `ValidatePair(key string, vals ...string) error`:
  - validates key first,
  - skips value validation for `-bin` suffix keys,
  - otherwise enforces printable ASCII (`0x20`–`0x7E`) via `hasNotPrintable`.

**Dependencies**
- Standard library: `fmt`, `strings`.
- gRPC packages:
  - `google.golang.org/grpc/metadata`
  - `google.golang.org/grpc/resolver`

**Integration role**
- Bridges resolver-level address objects and RPC metadata propagation: metadata bound to an address is expected to be applied to RPCs sent on `SubConn` created from that address.
- Validation helpers are reusable guardrails for metadata sanitization prior to attaching/sending.

**Risks / caveats**
- Internal/experimental package path: API/semantics may change across vendored updates.
- `Set` assumes `addr.Attributes` supports `WithValue`; behavior depends on resolver/address attr implementation.
- Validation is strict lowercase-only for non-pseudo keys; uppercase header keys will fail.
- Non-`-bin` values must be printable ASCII only; binary/non-ASCII payloads require `-bin` keys.
- `Equal` compares slice order; semantically same values in different order are treated unequal.

**Study notes**
- This file is mostly about metadata correctness and safe attachment mechanics, not network I/O.
- Key design point: metadata lives in `resolver.Address.Attributes` and is typed through a private key/wrapper to avoid collisions and enable equality checks.
- Validation logic mirrors HTTP/2/gRPC metadata constraints, with explicit binary-header exception.

