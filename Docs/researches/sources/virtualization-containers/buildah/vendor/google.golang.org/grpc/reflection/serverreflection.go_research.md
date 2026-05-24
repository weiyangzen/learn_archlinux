# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/reflection/serverreflection.go

Source group: `group-028205-6e06efaf6cee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/reflection/README.md`
- **Purpose**: Quick usage doc for enabling gRPC server reflection.
- **Important symbols/configuration**: `reflection.Register(s)` is the key API; sample shows registering app services first, then reflection.
- **Dependencies**: Assumes `google.golang.org/grpc` server setup and the reflection package import.
- **Integration role**: Entry point guidance for consumers; points to reflection proto definition and expected registration flow.
- **Risks**: Doc references v1 reflection proto, while package-level comments elsewhere still mention v1alpha proto path; version-doc drift may confuse maintainers.
- **Study notes**: Treat this as high-level usage only; behavior details (v1 + v1alpha registration, resolver defaults) are implemented in `serverreflection.go`.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/reflection/adapt.go`
- **Purpose**: Compatibility adapter that exposes a v1 server implementation through the v1alpha reflection interface.
- **Important symbols/configuration**:
  - `asV1Alpha(...)` wraps a `v1` server into a `v1alpha` server.
  - `v1AlphaServerImpl.ServerReflectionInfo(...)` delegates streaming calls.
  - `v1AlphaServerStreamAdapter.Send/Recv` convert message types via `internal.V1ToV1AlphaResponse` and `internal.V1AlphaToV1Request`.
- **Dependencies**: 
  - `grpc_reflection_v1` and `grpc_reflection_v1alpha` generated service interfaces.
  - `reflection/internal` conversion helpers.
- **Integration role**: Enables one core implementation (v1) to serve legacy v1alpha clients without duplicating logic.
- **Risks**: Version-conversion correctness depends on internal mapping functions; any proto divergence can cause subtle interoperability bugs in stream request/response translation.
- **Study notes**: This file is a thin transport/type shim; real reflection logic is not here.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/reflection/serverreflection.go`
- **Purpose**: Public API surface for registering and constructing reflection servers, including option wiring and default resolvers.
- **Important symbols/configuration**:
  - `GRPCServer`: combines `grpc.ServiceRegistrar` + `ServiceInfoProvider`.
  - `Register(s)`: registers **both** v1alpha and v1 services.
  - `RegisterV1(s)`: registers only v1.
  - `ServiceInfoProvider`: supplies service-name map for advertised services.
  - `ExtensionResolver`: extension lookup contract (includes `RangeExtensionsByMessage`).
  - `ServerOptions`: `Services`, `DescriptorResolver`, `ExtensionResolver`.
  - `NewServer(opts)`: backward-compatible v1alpha-returning constructor.
  - `NewServerV1(opts)`: main constructor; defaults to `protoregistry.GlobalFiles` and `protoregistry.GlobalTypes`.
- **Dependencies**:
  - Core gRPC (`google.golang.org/grpc`).
  - Protobuf reflection registries (`protodesc`, `protoreflect`, `protoregistry`).
  - Internal implementation type: `internal.ServerReflectionServer`.
- **Integration role**: Bridge between app server registration and internal reflection engine; centralizes compatibility and default resolver behavior.
- **Risks**:
  - Multiple APIs are marked **EXPERIMENTAL** (possible future breakage).
  - If `Services` is nil/incorrect, reflected service list may be empty or misleading.
  - Global resolver defaults can expose only globally registered descriptors/extensions; custom registries must be wired explicitly.
  - Coexistence of v1/v1alpha APIs may create confusion in downstream clients/docs.
- **Study notes**: Key architectural pattern is “public constructors + internal server core + adapter for legacy protocol version.”

