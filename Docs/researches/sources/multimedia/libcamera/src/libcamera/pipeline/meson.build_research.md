# Research: sources/multimedia/libcamera/src/libcamera/pipeline/meson.build

Source group: `group-025438-d97d9e4f1964`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/meson.build`

**Purpose**
- Defines how libcamera pipeline-handler subdirectories are discovered and included in the Meson build.
- Establishes the install/runtime location variable for pipeline-specific data files.

**Important symbols / configuration**
- `pipeline_data_dir = libcamera_datadir / 'pipeline'`
  - Computes the pipeline data directory path from a higher-level `libcamera_datadir`.
- `subdirs = []`
  - Tracks already-added top-level pipeline directory names to avoid duplicate `subdir()` calls.
- `foreach pipeline : pipelines`
  - Iterates over a `pipelines` list provided elsewhere.
- `pipeline = pipeline.split('/')[0]`
  - Normalizes each entry to its top-level directory (supports nested paths but groups by first segment).
- `if pipeline in subdirs ... continue`
  - Deduplicates by top-level directory.
- `subdir(pipeline)`
  - Loads the corresponding Meson build file for that pipeline handler.

**Dependencies**
- Relies on Meson language features: list iteration, string splitting, list membership, `subdir()`.
- Requires externally defined variables:
  - `pipelines`
  - `libcamera_datadir`
- Depends on matching directory structure under this `pipeline` folder (top-level directory names must exist).

**Integration role**
- Acts as a dispatcher layer between global build configuration and per-pipeline handler build definitions.
- Ensures each pipeline handler top-level directory is included exactly once even if `pipelines` contains nested or repeated entries.

**Risks / edge cases**
- If `pipelines` contains malformed entries (e.g., empty strings), `split('/')[0]` could produce invalid `subdir()` targets.
- Deduplication at only top-level granularity means distinct nested entries under same top-level directory intentionally collapse to one `subdir()` include; this is correct only if sub-build handles internal selection.
- Local reassignment of `pipeline` inside loop is intentional; comment warns against assuming original value survives `subdir()` scope interactions.

**Study notes**
- Key behavior to verify upstream: how `pipelines` is populated and whether entries are expected as `name` vs `name/subpath`.
- Check corresponding top-level pipeline directories for their own `meson.build` logic to understand how nested handlers/configs are resolved once included.

