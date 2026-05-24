# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/push/push.go

Source group: `group-033686-ec7036520ab3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/push/push.go`

### Purpose
Implements BuildKit’s image push pipeline on top of containerd remotes, with custom traversal and metadata handling. It pushes blobs/layers first, then pushes manifests/indexes in reverse dependency order.

### Important Symbols / Configuration
- `type pusher` + `Pusher(...)`:
  - Wraps `resolver.Pusher()` to avoid containerd interface-detection issue (explicit comment says direct call is broken).
- `Push(...)`:
  - Main entry point.
  - Inputs include `provider`/`manager` (content store), root digest, target `ref`, `insecure`, `hosts`, `byDigest`, and per-digest `annotations`.
  - `byDigest` behavior:
    - Rejects tagged refs when pushing by digest.
    - Otherwise appends digest to tagged ref so containerd can pick root manifest.
  - `insecure` behavior:
    - Rebuilds registry host config with `Insecure` + `PlainHTTP` for the target domain.
- Handler chain in `Push`:
  - `annotateDistributionSourceHandler(...)` (injects `containerd.io/distribution.source.*` annotations from input map and content labels),
  - `filterHandler` (captures manifest/index descriptors into `manifestStack`, stops recursion),
  - `dedupeHandler(pushUpdateSourceHandler)` (single-flight dedupe around actual push + label updates).
- `skipNonDistributableBlobs(...)`:
  - Skips foreign/non-distributable blobs with debug log.
- `childrenHandler(...)`:
  - Parses manifest/index JSON and returns child descriptors.
  - Treats config/layer/intoto payload as leaf types.
- `updateDistributionSourceHandler(...)`:
  - After successful layer push, appends distribution source label in content metadata.
- `dedupeHandler(...)`:
  - Uses `flightcontrol.Group` + per-digest result cache to avoid duplicate work.

### Dependencies
- containerd core packages: `content`, `images`, `remotes/docker`, `errdefs`.
- BuildKit utilities: resolver pool/session scoping, retry/limited push handlers, progress, logging, content payload registration, media-type detection, single-flight.
- OCI/distribution libs: `ocispecs`, `go-digest`, `distribution/reference`, in-toto media type.

### Integration Role
This file is the push orchestration layer used by BuildKit when exporting/publishing images. It bridges BuildKit sessions/resolver config and containerd’s handler graph, while adding BuildKit-specific reliability and metadata behavior (retry, dedupe, progress events, distribution source annotation/label propagation).

### Risks / Caveats
- Explicit FIXME: distribution-source label update has race conditions if concurrent pull/push share layers.
- `dedupeHandler` keeps a map of results by digest for the handler lifetime; could grow with very large traversals.
- Unknown media types only log a warning; child discovery may be incomplete.
- Non-distributable blobs are skipped by design; may surprise users expecting complete artifact propagation.
- Layer label update failures are warning-only (push still succeeds), so metadata can drift.

### Study Notes
- Understand containerd `images.Dispatch` traversal semantics and handler ordering to reason about why manifests are delayed and pushed last.
- Track how `byDigest` vs tagged refs affect registry-side object selection.
- Compare this vendored logic with upstream containerd push behavior/TODOs to spot divergence and upgrade risk.
- Inspect callers passing `annotations` to see where distribution-source metadata originates.

