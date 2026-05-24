# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/reflection/internal/internal.go

Source group: `group-028208-72fa33314a9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/reflection/internal/internal.go`

### Purpose
Shared implementation for gRPC server reflection internals used by reflection package/tests, with explicit separation to avoid dependency on deprecated `github.com/golang/protobuf`.  
It implements:
- Core reflection query handling (files/symbols/extensions/services)
- Descriptor graph serialization with dependency traversal
- Protocol bridging between reflection `v1` and `v1alpha`

### Important Symbols / Configuration
- `ServiceInfoProvider`: abstraction to expose service metadata (`GetServiceInfo`).
- `ExtensionResolver`: extension lookup/range abstraction (implemented by `protoregistry.GlobalTypes`).
- `ServerReflectionServer`:
  - embeds `v1alpha` unimplemented server
  - fields: `S`, `DescResolver`, `ExtResolver`
- `FileDescWithDependencies(...)`:
  - BFS over `FileDescriptor` imports
  - marshals each descriptor to wire bytes
  - deduplicates via `sentFileDescriptors` map
  - root placeholder => `NotFound`; placeholder dependencies skipped
- `ServerReflectionInfo(...)`:
  - streaming RPC loop
  - handles all request variants (`FileByFilename`, symbol, extension, extension numbers, list services)
  - sends `NotFound` error responses for lookup failures
- Conversion helpers:
  - `V1ToV1AlphaResponse`, `V1AlphaToV1Response`
  - `V1ToV1AlphaRequest`, `V1AlphaToV1Request`

### Dependencies
- gRPC runtime/status: `google.golang.org/grpc`, `codes`, `status`
- Protobuf reflection/registry/descriptor APIs:
  - `protoreflect`, `protodesc`, `protoregistry`, `proto`
- Reflection protobuf/grpc generated packages:
  - `grpc_reflection_v1`, `grpc_reflection_v1alpha`

### Integration Role
This file is the protocol/descriptor core behind server reflection in vendored gRPC:
- Converts runtime descriptor registries into reflection responses
- Tracks already-sent descriptors per stream for incremental efficiency
- Bridges clients still using `v1alpha` with `v1` handler semantics

### Risks / Edge Cases
- `sentFileDescriptors` grows for long-lived streams; potential memory growth if many distinct files are requested.
- Most lookup failures are surfaced as `codes.NotFound`, potentially flattening richer error distinctions.
- `ErrorMessage` returns raw `err.Error()`; may expose backend details.
- If a descriptor graph has placeholders in imports, results are partial by design (skipped), which may surprise consumers.
- Conversion helpers intentionally ignore unknown/unsupported oneof variants (silent “no value set”).

### Study Notes
- Key behavior to remember: descriptor responses are dependency-closed and stream-deduplicated.
- `AllExtensionNumbersForTypeName` only errors on unknown type when extension list is empty; known type with no extensions returns empty list.
- The handler logic is request-type driven and stateless except for per-stream sent-descriptor tracking.

