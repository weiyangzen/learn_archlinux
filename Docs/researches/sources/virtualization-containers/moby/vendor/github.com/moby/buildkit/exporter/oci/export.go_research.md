# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/oci/export.go

Source group: `group-033570-8bf653795229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/oci/export.go`

### Purpose
Implements a BuildKit exporter for OCI/Docker image outputs. It commits build results to content store, prepares export metadata (digest/descriptor/name), and then either streams a tarball to the client session or copies blobs to a session-backed content store.

### Important symbols / configuration
- `ExporterVariant` + constants `VariantOCI`/`VariantDocker`: switches behavior between OCI and Docker export modes.
- `Opt`: dependency injection container (`SessionManager`, `ImageWriter`, `LeaseManager`, `Variant`).
- `imageExporter.Resolve(...)`: builds `imageExporterInstance`, loads commit options via `ImageCommitOpts.Load`, parses `tar` flag, and stores unknown attrs as metadata.
- `imageExporterInstance.Export(...)`: core pipeline.
  - Rejects Docker variant when `src.Refs` indicates manifest-list/multi-platform export.
  - Merges exporter metadata into `src.Metadata`.
  - Parses annotations via `containerimage.ParseAnnotations`.
  - Creates temporary lease (`leaseutil.WithLease`) for content lifetime management.
  - Calls `ImageWriter.Commit(...)` to materialize image/manifest descriptor.
  - Ensures `org.opencontainers.image.created` annotation exists (uses `opts.Epoch` if set).
  - Fills response keys: digest, config digest, base64-encoded descriptor, image names.
  - Builds archive export options with variant-specific flags.
  - Resolves caller session with 5s timeout.
  - Collects providers from refs/remotes, unlazies blobs when supported, aggregates with `contentutil.NewMultiProvider`.
  - Export path:
    - `tar=true`: stream tar via `filesync.CopyFileWriter` + `archiveexporter.Export`.
    - `tar=false`: copy descriptor chain to `sessioncontent.CallerStore`.
- `normalizedNames(...)`: parses comma-separated refs, normalizes via `reference.ParseNormalizedNamed`, ensures tag via `TagNameOnly`.

### Dependencies
- BuildKit internals: `exporter`, `containerimage`, `cache`, `session`, `filesync`, `contentutil`, `leaseutil`, `progress`.
- Containerd archive exporter: `archiveexporter`.
- OCI spec constants: `ocispecs`.
- Distribution reference parsing: `github.com/distribution/reference`.
- gRPC status handling: `grpcerrors`, `codes`.
- Concurrency: `errgroup`.

### Integration role
This file is the final export bridge from BuildKit build refs/content to client-visible OCI/Docker artifacts. It sits after image commit and before client transfer, handling both transport format (`tar` vs content store) and descriptor/name metadata returned to callers.

### Risks / edge cases
- Docker variant hard-fails multi-platform exports (`src.Refs` non-empty).
- Session lookup uses tight 5s timeout; slow/loaded control plane may fail export.
- Assumes `remotes[0]` exists after `GetRemotes`; behavior depends on upstream guarantees.
- Mutates `e.opts.ImageName` when wildcard `"*"` and metadata has `image.name`; instance-level state mutation could be surprising if reused.
- `AlreadyExists` during write/close is treated as success; correct for idempotency but may hide unexpected duplicate-write paths.
- Lease cleanup is deferred only when descriptor reference is not returned; lifecycle correctness depends on caller using returned descriptor reference cleanup.

### Study notes
- Compare with non-OCI exporters in BuildKit to understand shared `ImageCommitOpts` semantics.
- Trace where `"image.name"` metadata is injected upstream to validate wildcard name behavior.
- Verify concurrency safety/instance reuse assumptions for exporter instances in calling code.
- Inspect `archiveexporter.WithManifest/WithAllPlatforms/WithSkipDockerManifest` behavior to understand output tar layout differences between OCI and Docker variants.

