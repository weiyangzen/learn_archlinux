# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/inline/inline.go

Source group: `group-033540-879036193438`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/inline/inline.go`

### Purpose
Implements BuildKit’s **inline remote cache exporter**. It gathers cache chains, filters/remaps them to a concrete image layer list, and emits inline cache records as JSON for embedding with image metadata.

### Important symbols / configuration
- `ResolveCacheExporterFunc()`: factory hook returning a resolver for this exporter type.
- `NewExporter()`: constructs exporter with a fresh `v1.CacheChains`.
- `type exporter`: wraps `solver.CacheExporterTarget` and owns `chains`.
- `Name()`: progress/log label (`"exporting inline cache"`).
- `Config()`: sets default compression via `remotecache.Config{Compression: compression.New(compression.Default)}`.
- `Finalize()`: no-op (`nil, nil`) for this exporter.
- `ExportForLayers(ctx, layers)`: core logic:
  - marshals current chains,
  - matches descriptors to provided layer digests (including uncompressed fallback via `labels.LabelUncompressed`),
  - rebuilds a reduced cache chain config,
  - rewrites results into either:
    - `CacheResult` with top `LayerIndex` when order matches image layers, or
    - `ChainedResult` with explicit `LayerIndexes` when order differs,
  - marshals `cfg.Records` to JSON,
  - resets internal chain state.
- `layerToBlobs(idx, layers)`: walks parent links and returns layer blobs low→high.

### Dependencies
- BuildKit cache APIs: `remotecache`, `v1` cache chains/types, solver target.
- OCI/containerd labels + digest handling.
- `compression` for exporter config defaults.
- `bklog` for warning when no layer match.
- `encoding/json`, `slices`, `errors`.

### Integration role
This is the inline cache bridge between solver-produced cache graph data and image-layer-ordered inline cache metadata expected by cache importers. It normalizes cache representation based on actual pushed image layer ordering.

### Risks / edge cases
- Returns `nil, nil` when no layers match (warning only): caller must handle “no inline cache generated”.
- Hard failure if a result blob cannot be mapped to given layers (`failed to find blob ...`).
- Matching includes an O(len(layers) * len(descs)) fallback scan for uncompressed digests.
- Internal mutable state (`ce.reset()`) implies exporter instance should not be reused concurrently without external synchronization.
- Filtering of empty `CacheResult` entries occurs inside inner loops; behavior is intentional but subtle to reason about.

### Study notes
- Key design point: prefer compact `CacheResult` only when result layer chain aligns with image order; otherwise degrade to explicit `ChainedResult`.
- `layerToBlobs` parent traversal + reverse is critical for correct base→top ordering during comparison/remap.
- `reset()` after export suggests one-shot/export-cycle state model.

