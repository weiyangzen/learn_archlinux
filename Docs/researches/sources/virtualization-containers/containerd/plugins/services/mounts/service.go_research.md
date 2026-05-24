# Research: sources/virtualization-containers/containerd/plugins/services/mounts/service.go

Source group: `group-028595-091a482e4b69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/plugins/services/mounts/service.go`

**Purpose**
- Implements containerd’s gRPC `mounts` service plugin.
- Exposes mount lifecycle operations (`Activate`, `Deactivate`, `Info`, `Update`, `List`) by delegating to a `mount.Manager`.

**Important symbols / configuration**
- `init()` + `registry.Register(...)`:
  - Registers plugin type `plugins.GRPCPlugin` with ID `"mounts"`.
  - Declares dependency on `plugins.MountManagerPlugin`.
  - `InitFn` resolves the mount manager from plugin init context and constructs `service`.
- `type service struct`:
  - Holds `mm mount.Manager`.
  - Embeds `api.UnimplementedMountsServer` for forward-compatible gRPC server interface behavior.
- `Register(server *grpc.Server)`:
  - Binds this service to the gRPC server via `api.RegisterMountsServer`.
- RPC methods:
  - `Activate`: builds `mount.ActivateOpt` from request (`Temporary`, `Labels`), converts proto mounts with `mount.FromProto`, returns activation info.
  - `Deactivate`: deactivates by name.
  - `Info`: fetches activation metadata by name.
  - `Update`: applies partial updates using `UpdateMask.GetPaths()`.
  - `List`: server-streams all matching activation infos for provided filters.
- Conversions / error mapping:
  - `proxy.ActivationInfoToProto` and `proxy.ActivationInfoFromProto`.
  - `errgrpc.ToGRPC` ensures internal errors are translated to gRPC error semantics.

**Dependencies**
- API and transport: `api/services/mounts/v1`, `grpc`, `emptypb`.
- Containerd plugin framework: `plugin`, `registry`, `plugins`.
- Mount core: `core/mount`, `core/mount/proxy`.
- Cross-cutting: `log` for debug logs, `errgrpc` for error translation.

**Integration role**
- Acts as the RPC boundary adapter between external clients and the internal `mount.Manager`.
- Handles protocol-level responsibilities:
  - request/response marshalling,
  - option derivation,
  - server-streaming for list,
  - error/status conversion.
- Keeps business logic in manager layer (`mm`), making this service thin and composable in containerd’s plugin system.

**Risks / edge cases**
- `InitFn` uses type assertion `i.(mount.Manager)`; safe only if plugin contract is respected.
- `Update` assumes `in.UpdateMask` is present; `GetPaths()` is nil-safe, but absent mask could lead to broad/no-op update behavior depending on manager implementation.
- `List` streams sequentially; large result sets can hold RPC open and amplify backpressure/cancellation sensitivity.
- Debug logging includes mount name/count; low sensitivity but still metadata exposure in verbose logs.

**Study notes**
- Good example of containerd’s plugin wiring pattern: `Requires` + `GetSingle` + thin service facade.
- Demonstrates clear layering: proto conversion (`proxy`), core interface (`mount.Manager`), and transport concerns (gRPC + errdefs mapping).
- Useful reference for adding new containerd gRPC services with consistent error and registration behavior.

