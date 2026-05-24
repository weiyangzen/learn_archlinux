# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/internal/deepcopy.go

Source group: `group-035596-d2e887812a06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/internal/deepcopy.go`

**Purpose**
- Provides a focused utility to deep-copy an OCI image `Descriptor` (`v1.Descriptor`) so callers can mutate the copy without affecting the original.

**Important Symbols / Configuration**
- `DeepCopyDescriptor(original *v1.Descriptor) *v1.Descriptor`
  - Starts with struct copy (`tmp := *original`) and then deep-copies reference-like fields:
  - `URLs []string` via `slices.Clone`
  - `Annotations map[string]string` via `maps.Clone`
  - `Data []byte` via `slices.Clone`
  - `Platform *v1.Platform` via manual struct copy + `OSFeatures []string` clone

**Dependencies**
- Go stdlib packages:
  - `maps` (for map cloning)
  - `slices` (for slice cloning)
- OCI spec type:
  - `github.com/opencontainers/image-spec/specs-go/v1`

**Integration Role**
- Lives in vendored Podman common internal package; likely used where descriptors are passed across layers and need defensive copying to avoid aliasing bugs in shared metadata structures.

**Risks / Caveats**
- No nil guard on `original`; passing `nil` will panic at `tmp := *original`.
- Deep copy is selective to fields present in current `v1.Descriptor` layout; future added reference fields would require updates here.
- Uses `maps`/`slices` packages, implying modern Go toolchain expectations.

**Study Notes**
- Pattern is “shallow copy + targeted deep copy of mutable/reference fields.”
- Good example of practical deep-copy boundary in Go when structs mix value and pointer/slice/map fields.
- Platform handling is two-level: copy pointer target, then clone nested slice (`OSFeatures`).

