# Research: sources/virtualization-containers/buildah/internal/source/source.go

Source group: `group-027279-708c7fda02da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/internal/source/add.go`

- Purpose: Appends a source artifact into an existing OCI source image as a gzip-compressed layer and rewrites manifest/index metadata.
- Important symbols/config:
- `AddOptions.Annotations []string` with `key=value` parsing via `annotations()`, enforcing unique keys.
- `Add(...)` flow: existence check on `sourcePath` -> open/create OCI destination -> tar+gzip artifact -> `PutBlob` -> read old manifest -> append new layer descriptor (`MediaTypeImageLayerGzip`) -> write new manifest -> remove old manifest blob -> update `index.json`.
- `updateIndexWithNewManifestDescriptor(...)` rewrites `index.json` so `index.Manifests` contains only the new descriptor.
- Dependencies: OCI spec v1 descriptors, `go.podman.io/image` destination APIs, storage `archive` for tar/gzip, `fileutils` for path existence, JSON/file I/O.
- Integration role: Mutation path after `create`; this is the main “add content” operation that turns a base source image into one carrying source artifacts.
- Risks:
- `index.json` update is not atomic and happens after deleting old manifest blob; a failure in between can leave inconsistent state.
- `index.Manifests` is fully replaced; any multi-manifest/index use is discarded.
- `removeBlob` path logic elsewhere assumes sha256 layout.
- `TarWithOptions` may fail or capture unexpected filesystem content depending on `artifactPath` semantics.
- Study notes: Verify expectations around OCI index cardinality (single-manifest-by-design vs accidental truncation), and consider safer update ordering (write index first or transactional temp-file swap).

## FILE: `sources/virtualization-containers/buildah/internal/source/create.go`

- Purpose: Creates a new empty OCI source image at a path that must not already exist.
- Important symbols/config:
- `CreateOptions{Author, TimeStamp}` controls config author metadata and optional `created` timestamp.
- `createdTime()` returns `nil` unless timestamping is enabled.
- `Create(...)` writes source-image config blob (`ImageConfig`) and a schema v2 OCI manifest referencing that config with media type `MediaTypeSourceImageConfig`, then commits destination.
- Dependencies: OCI spec structs, local helper functions `openOrCreateSourceImage`, `addConfig`, `writeManifest`, and storage `fileutils`.
- Integration role: Entry point for bootstrapping source-image layout before `add` or `push`.
- Risks:
- Existence check only treats `err == nil` as exists; non-ENOENT errors are not surfaced early.
- Timestamp uses local `time.Now()` directly; reproducibility depends on caller choosing `TimeStamp=false`.
- Study notes: This file defines the canonical initial manifest/config contract; downstream validation (`pull`) depends on this custom config media type.

## FILE: `sources/virtualization-containers/buildah/internal/source/pull.go`

- Purpose: Pulls a source image from registry into local OCI layout and validates it is a source-image type.
- Important symbols/config:
- `PullOptions{TLSVerify, Credentials, Quiet}` maps into `types.SystemContext` and copy progress behavior.
- `stringToImageReference(...)` forbids short names; requires fully qualified registry reference.
- `validateSourceImageReference(...)` opens remote image source, reads OCI manifest, requires `manifest.Config.MediaType == MediaTypeSourceImageConfig`.
- `Pull(...)` uses signature default policy + policy context and `copy.Image` from remote docker ref to local OCI layout ref.
- Dependencies: buildah auth parser, containers/image copy/signature/transport/layout APIs, shortname detection, local manifest-reader helper.
- Integration role: Inbound sync path from registry; enforces type safety before storing image locally.
- Risks:
- No explicit `policyContext.Destroy()` call after `NewPolicyContext`; resource cleanup relies on process lifetime.
- Validation checks only config media type, not deeper semantic checks of layers/annotations.
- Existing destination path hard-fails; no overwrite/merge mode.
- Study notes: The short-name ban is a safety/usability choice to avoid ambiguous registry resolution for source artifacts.

## FILE: `sources/virtualization-containers/buildah/internal/source/push.go`

- Purpose: Pushes a local OCI source image to a registry reference, optionally writing resulting manifest digest to a file.
- Important symbols/config:
- `PushOptions{TLSVerify, Credentials, Quiet, DigestFile}`.
- `Push(...)` parses local layout reference and remote docker reference, builds system context/auth, creates signature policy context, executes `copy.Image`.
- If `DigestFile` is set, computes digest from returned manifest bytes via `manifest.Digest(...)` and writes to disk.
- Dependencies: same containers/image stack as `pull` (copy, layout, signature, types), buildah auth parser, OS file writes.
- Integration role: Outbound publication path; pairs with `pull` and `create/add` for full source-image lifecycle.
- Risks:
- Same missing explicit policy-context destroy pattern.
- Digest file write uses direct `os.WriteFile` (non-atomic overwrite behavior).
- No pre-push semantic validation that source has expected config media type in this function.
- Study notes: Digest emission is useful for CI provenance; ensure callers handle file path permissions and race expectations.

## FILE: `sources/virtualization-containers/buildah/internal/source/source.go`

- Purpose: Core shared primitives for source-image config/media type, manifest/config read-write, OCI open/create helpers, and blob deletion.
- Important symbols/config:
- `MediaTypeSourceImageConfig = "application/vnd.oci.source.image.config.v1+json"` is the type contract used by create/pull validation.
- `ImageConfig` struct carries `Created` and `Author`.
- `writeManifest(...)`: JSON marshal + `PutManifest`, returns digest/size derived from bytes written.
- `readManifestFromImageSource(...)`: fetches manifest via `image.UnparsedInstance(...).Manifest(ctx)`, enforces OCI image-manifest media type, unmarshals, returns digest/size.
- `readManifestFromOCIPath(...)`: local-layout convenience wrapper around source open + manifest read.
- `openOrCreateSourceImage(...)`: uses OCI layout reference destination; implicitly creates OCI directory layout if missing.
- `addConfig(...)`: marshals config and stores as blob (`PutBlob`, isConfig=true).
- `removeBlob(...)`: deletes blob file from `blobs/sha256/<encoded>`.
- Dependencies: opencontainers digest/spec, containers/image image/layout/types APIs, JSON/OS/path stdlib.
- Integration role: Shared foundation consumed by `create`, `add`, and `pull` validation; centralizes source-image format handling.
- Risks:
- `removeBlob` hardcodes `sha256` directory; non-sha256 digests would not resolve correctly.
- Functions assume single OCI manifest media type and do not handle manifest lists/index indirection.
- `writeManifest`/file operations are not transactional.
- Study notes: This file defines the internal format boundary; changes here affect compatibility across all source-image operations.

