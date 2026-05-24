# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/metadata/metadata.go

Source group: `group-037719-cc2b916dfd4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/metadata/metadata.go`

### Purpose
Provides internal gRPC helpers to attach per-`resolver.Address` metadata, retrieve it, and validate metadata keys/values before use. This is marked experimental and is part of vendored gRPC internals.

### Important symbols / configuration
- `type mdKeyType string`, `const mdKey`: typed attribute key (`"grpc.internal.address.metadata"`) used to store metadata in `resolver.Address.Attributes`.
- `type mdValue metadata.MD` with method `Equal(o any) bool`:
  - Custom equality logic for map/slice content.
  - Likely supports attribute equality comparisons where value-level equality is required.
- `Get(addr resolver.Address) metadata.MD`:
  - Reads metadata from address attributes; returns `nil` if absent.
- `Set(addr resolver.Address, md metadata.MD) resolver.Address`:
  - Stores metadata into address attributes via `WithValue`; returns updated address.
- Validation helpers:
  - `Validate(md metadata.MD) error`: validates all key/value pairs.
  - `ValidateKey(key string) error`: enforces non-empty keys and charset `[0-9a-z-_.]`, except `:` pseudo-headers.
  - `ValidatePair(key string, vals ...string) error`: key validation + value validation (printable ASCII only), except `-bin` keys skip value checks.
  - `hasNotPrintable(msg string) bool`: checks bytes outside `0x20..0x7E`.

### Dependencies
- Stdlib: `fmt`, `strings`.
- gRPC packages:
  - `google.golang.org/grpc/metadata` (`metadata.MD`)
  - `google.golang.org/grpc/resolver` (`resolver.Address`, `Attributes`)

### Integration role
- Connects name resolution (`resolver.Address`) with RPC metadata propagation.
- `Set` embeds metadata in addresses so SubConns created from those addresses can apply metadata to RPCs (as stated in comment).
- Validation utilities provide a shared guardrail for metadata correctness in transport/header contexts.

### Risks / caveats
- Validation is ASCII-centric; non-ASCII header values are rejected for non-`-bin` keys.
- `ValidateKey` accepts only lowercase letters; uppercase keys fail.
- `-bin` suffix bypasses value validation entirely, so callers must ensure binary handling safety.
- `mdValue.Equal` compares slice order exactly; semantically equivalent but differently ordered values are treated unequal.
- Uses internal/experimental API surface; upstream changes may break behavior across vendored updates.

### Study notes
- This file is about *address-scoped* metadata, distinct from request context metadata APIs.
- The typed key + wrapper type pattern (`mdValue`) exists to make `Attributes` storage safe and comparable.
- If debugging missing metadata on RPCs, inspect resolver-produced addresses and `Attributes` content first.

