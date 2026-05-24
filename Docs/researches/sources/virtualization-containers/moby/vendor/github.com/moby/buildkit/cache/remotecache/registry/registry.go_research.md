# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/registry/registry.go

Source group: `group-033542-3bf0bef795d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/registry/registry.go`

### Purpose
Implements BuildKit remote cache import/export wiring for **registry-backed cache**.  
It converts user attrs (`ref`, media type flags, insecure flag) into resolver/pusher/fetcher setup, then wraps BuildKit `remotecache` importer/exporter with registry-specific behavior (distribution labels/annotations and snapshot labels).

### Important symbols and configuration
- `canonicalizeRef(rawRef)`:
  - Validates and normalizes image ref via `reference.ParseNormalizedNamed`.
  - Applies `reference.TagNameOnly` (ensures default tag when missing).
- Attr keys:
  - `attrRef` (`"ref"`) required.
  - `attrImageManifest` (`"image-manifest"`) optional bool.
  - `attrOCIMediatypes` (`"oci-mediatypes"`) optional bool, default `true`.
  - `attrInsecure` (`"registry.insecure"`) optional bool.
- `ResolveCacheExporterFunc(...)`:
  - Parses compression attrs (`compression.ParseAttributes`).
  - Computes `ociMediatypes` / `imageManifest` defaults:
    - `imageManifest` defaults `true`, but auto-forced `false` when OCI mediatypes are disabled and `image-manifest` unset.
  - Builds resolver scope with push permissions, obtains pusher, returns `remotecache.NewExporter(...)`.
- `ResolveCacheImporterFunc(...)`:
  - Resolves ref to descriptor (`remote.Resolve`), creates fetcher (`remote.Fetcher`), wraps with `limited.Default.WrapFetcher`.
  - Returns `remotecache.NewImporter(...)` plus resolved descriptor.
- `withDistributionSourceLabel`:
  - Implements `remotecache.DistributionSourceLabelSetter`.
  - Adds containerd distribution source labels and annotation `containerd.io/distribution.source.ref`.
  - Produces snapshot labels, including eStargz labels and `snapshotters.TargetRefLabel`.
- `registryConfig(...)`:
  - If insecure: constructs host config with `Insecure=true` + `PlainHTTP=true`, and marks resolver scope insecure.

### Dependencies
- Containerd: `content`, `docker remotes`, `snapshots`, `snapshotters`.
- BuildKit internals: `remotecache`, `session`, `compression`, `contentutil`, `push`, `resolver`, `limited`, `estargz`.
- OCI/distribution: `reference`, `digest`, `ocispec.Descriptor`.
- Error handling: `github.com/pkg/errors`.

### Integration role
This file is the adapter between:
1. BuildKit cache import/export interfaces, and  
2. Container registry transport/resolution stack.

It ensures cache metadata and layer pulls/pushes are tied to registry refs, and propagates distribution/snapshot labeling needed by downstream snapshotters and provenance.

### Risks / edge cases
- `SnapshotLabels(descs, index)` bounds check appears incorrect:
  - `if len(descs) < index { return nil }` allows `index == len(descs)` and then accesses `descs[index]` (panic risk).
- `registry.insecure=true` forces both insecure TLS behavior and plain HTTP for the target domain; operational/security risk if misused.
- Bool attr parse errors hard-fail importer/exporter creation.
- `ref` missing/invalid hard-fails early (expected but strict).

### Study notes
- Track call path from CLI/cache opts into `attrs` map to understand how these flags are set in practice.
- Compare this registry backend with other BuildKit remotecache backends to understand shared vs backend-specific label semantics.
- Verify whether the `SnapshotLabels` index check is patched upstream (`<=` likely intended).

