# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/imagerefchecker/checker.go

Source group: `group-033610-a7d0ec3c33d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/imagerefchecker/checker.go`

### Purpose
Implements an image-reference checker used by BuildKit snapshot/cache logic to decide whether a layer-set is still referenced by any image in a containerd image store. It exposes a `cache.ExternalRefCheckerFunc` via `New`, then answers lookups through `Checker.Exists`.

### Important symbols and configuration
- `type Opt`  
  - `ImageStore images.Store`: source of images to scan.
  - `ContentStore content.Store`: source of manifest/index blobs.
- `func New(opt Opt) cache.ExternalRefCheckerFunc`  
  Factory returning `*Checker`.
- `type Checker`  
  - `once sync.Once`: lazy one-time initialization.
  - `images map[string]struct{}`: set of known layer-sequence keys from image manifests.
  - `cache map[string]bool`: memoized `Exists` results keyed by caller-provided `key`.
- `func (c *Checker) Exists(key string, blobs []digest.Digest) bool`  
  Fast path with memoization; computes `layerKey(blobs)` and tests membership.
- `func (c *Checker) init()`  
  Lists images, traverses targets with `images.Dispatch`, collects manifest layers.
- `layersHandler(...) images.HandlerFunc`  
  Handles OCI/Docker manifest and index mediatypes:
  - Manifest: parse and register `manifest.Layers`.
  - Index/manifest list: return child manifests for further dispatch.

### Dependencies
- containerd APIs:
  - `images.Store`, `content.Store`
  - `images.Dispatch`, `images.Handlers`
  - `content.ReadBlob`
- OCI structs:
  - `ocispecs.Manifest`, `ocispecs.Index`, `ocispecs.Descriptor`
- BuildKit:
  - `cache.ExternalRefChecker`, `cache.ExternalRefCheckerFunc`
- Utility:
  - `sync`, `encoding/json`, `strings`, `errors`

### Integration role
This file is a bridge between BuildKit cache GC/reference checks and containerd image metadata. It precomputes an in-memory set of “layer sequence signatures” from all stored images and then answers whether a candidate snapshot/layer-chain appears externally referenced.

### Risks / caveats
- Thread safety: `Exists` reads/writes `c.cache` without locking; concurrent calls can race.
- Error handling is mostly fail-open/silent:
  - `init` returns early on some errors.
  - `ReadBlob` errors are ignored (`nil, nil`) in handler cases.
- `layerKey` concatenates digests without delimiter; practically low collision risk with digest format, but structurally brittle.
- Uses `context.TODO()` (no cancellation/deadline propagation).
- Unknown media types cause handler errors, potentially aborting traversal.

### Study notes
- Read with containerd `images.Dispatch` traversal model in mind: index returns children descriptors; manifests are terminal for layer extraction.
- The checker key space has two dimensions:
  - caller key (`cache` memoization key),
  - derived layer-sequence key (`images` membership).
- Good follow-up: inspect where `Exists` is invoked to confirm concurrency expectations and whether race risk is tolerated or guarded externally.

