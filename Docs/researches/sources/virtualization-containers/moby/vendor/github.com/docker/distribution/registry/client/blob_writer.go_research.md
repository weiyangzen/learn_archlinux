# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/blob_writer.go

Source group: `group-033296-72fa7ab5fb58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/blob_writer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/blob_writer.go)
- **Purpose:** Implements client-side blob upload session (`httpBlobUpload`) over Docker Registry V2 upload endpoints (`POST` init elsewhere, then `PATCH` chunks, `PUT` commit, `DELETE` cancel).
- **Important symbols/config:** `httpBlobUpload` fields (`location`, `uuid`, `offset`, `startedAt`, `closed`), `ReadFrom`, `Write`, `Commit`, `Cancel`, `handleErrorResponse` (maps `404` to `ErrBlobUploadUnknown`).
- **Dependencies:** `net/http` transport, `distribution.BlobStatter` for post-commit `Stat`, shared helpers `sanitizeLocation`, `SuccessStatus`, `HandleErrorResponse`.
- **Integration role:** Returned by `blobs.Create` in `repository.go` when registry responds `202 Accepted`; this object is the mutable upload handle for blob writes and finalization.
- **Risks:** `offset` is never updated after successful writes, so `Content-Range` can become incorrect on multi-write flows; `Size()` may stay stale. `Reader()` is unimplemented (`panic`). `Close()` only flips a flag (no network cleanup). `context.Context` in `Commit/Cancel` is accepted but not bound to requests.
- **Study notes:** Response `Range` parsing expects `"start-end"` format; behavior depends on registry header shape. Upload state continuity relies on `Location` header rewriting via `sanitizeLocation`.

### [sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/errors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/errors.go)
- **Purpose:** Centralizes HTTP error decoding/mapping for registry client operations.
- **Important symbols/config:** `HandleErrorResponse`, `parseHTTPErrorResponse`, `UnexpectedHTTPStatusError`, `UnexpectedHTTPResponseError`, `ErrNoErrorsInBody`, `SuccessStatus`.
- **Dependencies:** Registry error model `errcode`, auth challenge parser `challenge.ResponseChallenges`, JSON/media-type parsing (`encoding/json`, `mime`).
- **Integration role:** Called by most client operations (`blobs`, `manifests`, `tags`, uploads) to translate HTTP failures into structured registry errors.
- **Risks:** Content-Type handling is strict (`application/json` / `application/vnd.api+json` only), so other valid JSON-ish types fall back to generic message mapping. Entire body is buffered for parse/errors (cost for large error bodies).
- **Study notes:** For `401`, it first inspects `WWW-Authenticate` bearer params (`invalid_token`, `insufficient_scope`) and merges that with body-derived errors; if body parsing is unexpected on `401`, it still returns `Unauthorized` with raw body detail.

### [sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/repository.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/repository.go)
- **Purpose:** Main Docker Distribution registry client implementation: registry catalog listing, repository object, tags, manifests, blobs, and blob stat/delete flows.
- **Important symbols/config:** `NewRegistry`, `NewRepository`, `checkHTTPRedirect` (preserves `Accept`/`Range`), `repository` methods (`Blobs`, `Manifests`, `Tags`), `tags.All/Get`, `manifests.Get/Put/Delete/Exists`, `blobs.Create/Open/Put/Delete`, `blobStatter.Stat/Clear`, options `WithMountFrom`, `AddEtagToTag`, `ReturnContentDigest`.
- **Dependencies:** `v2.URLBuilder` for endpoint construction, `distribution` interfaces/types, `reference` parsing, `go-digest`, cached statter (`cache` + in-memory provider), `transport.NewHTTPReadSeeker`.
- **Integration role:** This is the core adapter from high-level distribution interfaces to concrete HTTP Registry V2 calls; other components depend on it for tag/manifests/blob lifecycle operations.
- **Risks:** Multiple methods ignore `context.Context` for HTTP cancellation/deadline propagation (`http.NewRequest`/`client.Get` without context). `tags.All` defers `resp.Body.Close()` inside a loop, which can delay close across many pages. Several methods are intentionally unimplemented (`tags.Lookup/Tag/Untag`, `blobs.Resume/ServeBlob`). `manifests.Exists` does not explicitly close HEAD response body.
- **Study notes:** Supports registry pagination via `Link` and catalog `n/last` query params; handles manifest HEAD fallback-to-GET for registries lacking HEAD support; blob mount path (`POST ...?from=&mount=`) maps `201 Created` to `ErrBlobMounted` with descriptor lookup.

