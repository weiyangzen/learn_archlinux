# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/containerd/snapshotter.go

Source group: `group-033609-ffbc706ae6e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/containerd/content.go`

**Purpose**
Wraps a containerd `content.Store` to enforce a fixed namespace on all operations, and optionally provide cross-namespace read fallback behavior.

**Important symbols / configuration**
- `NewContentStore(store, ns) *Store`: constructor binding a namespace.
- `type Store`: embeds `content.Store` plus `ns string`.
- `Namespace()` / `WithNamespace(ns)`: namespace inspection/rebinding helpers.
- Namespace-injecting overrides: `Info`, `Update`, `Walk`, `Status`, `ListStatuses`, `Abort`, `ReaderAt`, `Writer`.
- `Delete(...)`: intentionally blocked (`"contentstore.Delete usage is forbidden"`).
- `Writer(...)` returns `nsWriter` so `Commit(...)` is also namespace-scoped.
- `WithFallbackNS(ns)` returns `nsFallbackStore` with `main` + `fb` stores.
- `nsFallbackStore.Info` and `ReaderAt`: fallback to `fb` only on `errdefs.IsNotFound`.
- `nsFallbackStore.Walk`: merges `main` then `fb`, deduplicating by digest via `seen map[digest.Digest]struct{}`.

**Dependencies**
- containerd APIs: `core/content`, `pkg/namespaces`, `errdefs`.
- OCI digest/spec: `go-digest`, `ocispec Descriptor`.
- Error wrapping/message: `github.com/pkg/errors`.

**Integration role**
Acts as a safety/policy adapter between BuildKit snapshot/content logic and containerd content backend:
- Enforces namespace isolation automatically.
- Prevents destructive delete through this path.
- Enables “read from fallback namespace if missing in main” for content lookup/reads and merged listing.

**Risks**
- `Delete` is hard-failed; callers expecting delete semantics will break.
- Fallback is read-oriented only; write/update/status paths remain main-namespace only.
- `Walk` dedupe is digest-based only; metadata differences across namespaces are ignored.
- Fallback triggers only for NotFound errors; other transient/backend errors do not fall back.

**Study notes**
- Pattern is “embed interface + override subset” to inject namespace behavior.
- `nsWriter.Commit` override is critical; without it, write session could commit outside intended namespace.
- `var _ content.Store = &nsFallbackStore{}` is a compile-time interface conformance guard.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/containerd/snapshotter.go`

**Purpose**
Provides namespace-enforcing wrapper for containerd `snapshots.Snapshotter`, and exposes it as BuildKit’s `snapshot.Snapshotter`.

**Important symbols / configuration**
- `NewSnapshotter(name, snapshotter, ns, idmap) snapshot.Snapshotter`:
  builds BuildKit snapshotter via `snapshot.FromContainerdSnapshotter(...)` using wrapped namespace snapshotter.
- `NSSnapshotter(ns, snapshotter) snapshots.Snapshotter`: returns namespace wrapper directly.
- `type nsSnapshotter`: embeds `snapshots.Snapshotter` plus `ns`.
- Namespace-injecting overrides: `Stat`, `Update`, `Usage`, `Mounts`, `Prepare`, `View`, `Commit`, `Walk`.
- `Remove(...)`: intentionally blocked (`"calling snapshotter.Remove is forbidden"`).

**Dependencies**
- containerd snapshot/mount APIs: `core/snapshots`, `core/mount`, `pkg/namespaces`.
- BuildKit adapter: `github.com/moby/buildkit/snapshot`.
- ID mapping type: `github.com/moby/sys/user` (`IdentityMapping`).
- Error text: `github.com/pkg/errors`.

**Integration role**
Bridges containerd snapshot primitives into BuildKit while enforcing namespace scoping and disallowing direct removal from this wrapper path. `NewSnapshotter` is the integration entrypoint to BuildKit snapshot subsystem.

**Risks**
- `Remove` is forbidden; lifecycle cleanup must occur through other sanctioned flows.
- All wrapper behavior depends on `context` propagation; bypassing this wrapper could bypass namespace policy.
- Namespace is fixed per wrapper instance; misuse of `ns` choice can isolate or hide snapshots unexpectedly.

**Study notes**
- Similar design pattern to `content.go`: context namespace injection on every method.
- The `idmap` is passed into BuildKit adapter layer, not applied directly in this wrapper’s methods.

