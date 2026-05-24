# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/local/local.go

Source group: `group-033541-7bc6328b928a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/local/local.go`

### Purpose
Implements BuildKit’s **`local` remote cache backend wiring** for both export and import paths.  
It translates user attrs (`src`, `dest`, `digest`, media/compression flags) into `remotecache` importer/exporter instances backed by a session-provided content store.

### Important Symbols / Configuration
- Constants:
  - `attrDigest`, `attrSrc`, `attrDest`, `attrImageManifest`, `attrOCIMediatypes`
  - `contentStoreIDPrefix = "local:"` (namespaces store IDs for session content access)
- `type exporter struct { remotecache.Exporter }`
  - Overrides `Name()` with user-facing string: `"exporting cache to client directory"`.
- `ResolveCacheExporterFunc(sm *session.Manager)`
  - Requires `dest`.
  - Parses compression attrs via `compression.ParseAttributes`.
  - Parses `oci-mediatypes` and `image-manifest` booleans.
  - Default behavior: both true; if `oci-mediatypes=false` and `image-manifest` unset, forces `image-manifest=false`.
  - Creates exporter via `remotecache.NewExporter(...)`.
- `ResolveCacheImporterFunc(sm *session.Manager)`
  - Requires explicit `digest` and `src`.
  - Looks up blob info (`cs.Info`) to fill descriptor `Digest` + `Size`.
  - Leaves `MediaType` empty intentionally (comment notes local `index.json` support gap).
- `getContentStore(...)`
  - Picks a session from `g.SessionIterator().NextSession()`.
  - Enforces session presence.
  - Uses timeout/cancel-cause contexts (5s timeout) to fetch session caller.
  - Builds `sessioncontent.NewCallerStore(caller, storeID)`, wrapped by `unlazyProvider`.
- `unlazyProvider`
  - Embeds `content.Store` and implements `UnlazySession(desc)` returning the session group, enabling lazy/unlazy integration.

### Dependencies
- BuildKit internals:
  - `cache/remotecache`
  - `session`, `session/content`
  - `util/compression`
- Containerd content API: `github.com/containerd/containerd/v2/core/content`
- OCI types/digests: `opencontainers/go-digest`, `image-spec/specs-go/v1`
- Error/context handling: `github.com/pkg/errors`, stdlib `context`, `time`, `strconv`

### Integration Role
Acts as the adapter between:
1. BuildKit cache import/export resolution hooks (`ResolveCache*Func`), and
2. Session-backed client-local content storage (`sessioncontent.CallerStore`).

This file does not implement cache format logic itself; it configures and instantiates generic `remotecache` importer/exporter with local-session transport.

### Risks / Edge Cases
- Session selection is heuristic (`NextSession()`); TODO notes lack of API to verify store support per session.
- Hard 5s timeout in `getContentStore` may fail under slow/loaded session transport.
- Import requires explicit digest; no fallback discovery from local index.
- Descriptor `MediaType` omitted intentionally; downstream consumers must tolerate empty media type.
- Boolean attr parsing errors are strict and fail fast.

### Study Notes
- Read alongside `remotecache.NewExporter/NewImporter` to understand on-disk/OCI layout semantics.
- Track where attrs are passed in from CLI/frontend to confirm valid values for `oci-mediatypes`, `image-manifest`, compression knobs.
- TODO/comment around local `index.json` and media type support suggests a known capability gap worth tracing in related code paths.

