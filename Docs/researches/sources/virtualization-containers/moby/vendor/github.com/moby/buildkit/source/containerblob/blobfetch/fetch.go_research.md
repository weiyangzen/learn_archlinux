# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerblob/blobfetch/fetch.go

Source group: `group-033632-e9e9a6901bee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerblob/blobfetch/fetch.go`

### Purpose
Shared blob-resolution helper for BuildKit: fetches a single content-addressed blob by digest from either:
- Docker registry (`srctypes.DockerImageBlobScheme`)
- Client-side OCI layout content store (`srctypes.OCIBlobScheme`)

It isolates fetch logic so non-`containerblob` flows (notably git-bundle paths) can reuse it.

### Important symbols and configuration
- `type FetchOpt`:
  - Routing/config inputs: `Scheme`, `Ref`, `Digest`
  - Registry path: `RegistryHosts`
  - OCI-session path: `SessionManager`, optional `SessionID`, required `StoreID` (for OCI scheme)
- `FetchBlob(ctx, g, opt)`:
  - Validates digest (`opt.Digest.Validate`)
  - Dispatches by `opt.Scheme`
  - Returns `(io.ReadCloser, digest, error)`; digest is echoed from locator
- `fetchFromOCILayoutStore(...)`:
  - Builds `sessioncontent.NewCallerStore(caller, "oci:"+opt.StoreID)`
  - Uses `Info` then `ReaderAt` with `ocispecs.Descriptor{Digest, Size}`
  - Wraps `ReaderAt` via `iohelper.ReadCloser`
- `withOCICaller(...)`:
  - If `SessionID` set: direct `SessionManager.Get` with 5s timeout via `WithTimeoutCause`
  - Else: `SessionManager.Any` over session group

### Dependencies
- Containerd remotes/resolver path:
  - `remotes.FetcherByDigest`
  - `docker.RegistryHosts`
  - BuildKit resolver pool: `resolver.DefaultPool.GetResolver(...)`
- BuildKit session/content path:
  - `session.Manager`, `session.Group`, `session.Caller`
  - `session/content` caller-backed store
- OCI/digest primitives:
  - `go-digest`, `ocispecs.Descriptor`
- Error and context handling:
  - `pkg/errors`, timeout/cancel causes

### Integration role
This file is an adapter layer between BuildKit source logic and two backend blob providers:
- Registry fetch via containerd remote fetcher
- OCI layout blob access via active BuildKit client session  
It provides a uniform interface (`FetchBlob`) to upstream source code that only needs a stream + digest.

### Risks / edge cases
- `OCIBlobScheme` requires `StoreID`; hard-fails otherwise.
- `opt.SessionManager` is required for OCI path (and passed into resolver for registry path); nil handling is not explicit here.
- Registry path assumes fetcher supports `FetcherByDigest`; otherwise returns type error.
- `SessionID` path has fixed 5s timeout; could fail under slow/loaded session establishment.
- Returned stream ownership is caller-managed; leak risk if caller forgets `Close`.
- Trusts locator digest after validation; no in-function content re-verification beyond backend behavior.

### Study notes
- Read alongside callers in `source/containerblob` and git-source bundle logic to see reuse boundaries.
- Compare `SessionManager.Get` vs `Any` call sites elsewhere for session-selection semantics.
- Check resolver pool behavior (`resolver.DefaultPool`) to understand auth/session propagation and caching effects.

