# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/content/attachable.go

Source group: `group-033601-f1e52917945b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/content/attachable.go`

- **Purpose**
  - Exposes a BuildKit `session.Attachable` gRPC content service that can route each request to one of multiple underlying `content.Store` instances.
  - Routing is metadata-driven via a custom gRPC header.

- **Important symbols / configuration**
  - `GRPCHeaderID = "buildkit-attachable-store-id"`: required incoming metadata key selecting the target store.
  - `attachableContentStore.stores map[string]content.Store`: registry of available stores keyed by ID.
  - `(*attachableContentStore).choose(ctx)`: central selector; validates metadata presence, header value, and store existence.
  - `NewAttachable(stores map[string]content.Store) session.Attachable`: wraps the selector-backed store with `contentserver.New(...)` and returns an attachable service.
  - `(*attachable).Register(server *grpc.Server)`: registers containerd `ContentServer` on a gRPC server.

- **Dependencies**
  - containerd content APIs: `api.ContentServer`, `content.Store`, `contentserver.New`.
  - gRPC metadata APIs for request routing.
  - BuildKit session attachable contract.
  - `errdefs` + `pkg/errors` for typed, wrapped errors.

- **Integration role**
  - Server-side counterpart in a BuildKit session: receives content RPCs and dispatches to the correct backend store based on request metadata.
  - Implements the `content.Store` interface methods as thin forwarding wrappers after `choose`.

- **Risks / edge cases**
  - Missing metadata or missing `GRPCHeaderID` causes `ErrInvalidArgument`.
  - Unknown store ID causes `ErrNotFound`.
  - If multiple header values exist, only `values[0]` is used; behavior depends on metadata ordering.
  - No explicit synchronization around `stores` map; assumes map is immutable/safe after construction.

- **Study notes**
  - This file is the routing/multiplexing layer, not storage logic.
  - Error typing (`ErrInvalidArgument`, `ErrNotFound`) is important for client behavior and retry logic.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/content/caller.go`

- **Purpose**
  - Builds a client-side `content.Store` wrapper that injects session context and store-selection metadata into outgoing calls so the server-side attachable can route correctly.

- **Important symbols / configuration**
  - `callerContentStore{store, storeID, caller}`:
    - `store`: proxy store over gRPC (`proxy.NewContentStore`).
    - `storeID`: value written to `GRPCHeaderID`.
    - `caller`: BuildKit `session.Caller` used to derive the right session context/connection.
  - `(*callerContentStore).choose(ctx)`: applies `caller.Context(ctx)`, prepends metadata pair `(GRPCHeaderID, storeID)`, merges with existing outgoing metadata via `metadata.Join`.
  - `NewCallerStore(c session.Caller, storeID string) content.Store`: creates containerd content client from `c.Conn()` and returns wrapped store.

- **Dependencies**
  - containerd content client/proxy (`api.NewContentClient`, `proxy.NewContentStore`).
  - BuildKit session transport (`session.Caller`).
  - gRPC outgoing metadata APIs.
  - `pkg/errors.WithStack` for stack-preserving error wrapping.

- **Integration role**
  - Client-side counterpart to `attachable.go`.
  - Ensures every content operation carries enough metadata for multi-store dispatch on the remote side.
  - Provides a standard `content.Store` interface so higher layers remain unaware of metadata/session plumbing.

- **Risks / edge cases**
  - Wrong `storeID` leads to remote `ErrNotFound`.
  - Header merge behavior relies on metadata ordering; this code intentionally places new header first.
  - Every method wraps errors with stack; can affect error comparison unless callers unwrap appropriately.

- **Study notes**
  - Together with `attachable.go`, this forms a symmetric protocol: caller injects `GRPCHeaderID`, attachable selects store from it.
  - `choose(ctx)` is the key method to trace when debugging routing/session propagation issues.

