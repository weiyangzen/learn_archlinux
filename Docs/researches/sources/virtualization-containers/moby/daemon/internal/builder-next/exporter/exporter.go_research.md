# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/exporter/exporter.go

Source group: `group-032437-5fc02ceeb446`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/exporter/exporter.go`

**Purpose**
Defines shared exporter constants and the JSON payload format used for build-reference metadata labels.

**Important symbols / configuration**
- `const Moby = "moby"`: likely namespace/identifier token for Moby-specific behavior.
- `const BuildRefLabel = "moby/build.ref."`: label key prefix for per-build-reference metadata.
- `type BuildRefLabelValue`:
  - `CreatedAt *time.Time \`json:"createdAt,omitempty"\``: optional creation timestamp stored as JSON.

**Dependencies**
- Standard library only: `time`.

**Integration role**
- Serves as a small contract module used by exporter wrappers when writing labels to content metadata.
- `BuildRefLabelValue` is serialized and attached as a content label value.

**Risks**
- Label schema is minimal and implicit; adding fields later needs compatibility handling.
- Pointer timestamp + `omitempty` means missing `createdAt` is valid, so readers must tolerate absent data.

**Study notes**
- Track where `BuildRefLabel` keys are read/consumed to understand retention/GC or lookup flows.
- Confirm whether `Moby` constant is used for exporter selection, metrics, or identification elsewhere.

---

### `sources/virtualization-containers/moby/daemon/internal/builder-next/exporter/wrapper.go`

**Purpose**
Wraps BuildKit container image exporter resolution/export flow to enforce Moby defaults, sanitize names/tags, write build-ref labels into containerd content metadata, and emit integration callbacks.

**Important symbols / configuration**
- `BuildkitCallbacks`:
  - `Exported(ctx, id, desc)`: fired after successful export.
  - `Named(ctx, ref, desc)`: fired for each parsed named+tagged image ref.
- `NewWrapper(...)`: returns `imageExporterMobyWrapper` implementing `exporter.Exporter`.
- `Resolve(...)` behavior:
  - Sanitizes `exptypes.OptKeyName` via `overrides.SanitizeRepoAndTags`.
  - Sets default `exptypes.OptKeyUnpack = "true"` if missing.
  - Sets default `exptypes.OptKeyDanglingPrefix = "moby-dangling"` if missing.
  - Forces `exptypes.OptKeyDanglingEmptyOnly = "true"`.
- `Export(...)` behavior:
  - Delegates to underlying exporter instance.
  - Reads descriptor + exported image digest (`exptypes.ExporterImageDigestKey`).
  - Writes content label `moby/build.ref.<buildInfo.Ref>` with JSON `{createdAt}` timestamp.
  - Invokes callbacks (`Exported`, then parsed `Named` refs).
- `processNamedCallback(...)`:
  - Reads `out["image.name"]` (temporary key until newer BuildKit vendor).
  - Splits comma-separated names, normalizes/parses refs, applies `TagNameOnly`, and emits only `reference.NamedTagged`.

**Dependencies**
- Build/export stack: `github.com/moby/buildkit/exporter`, `.../containerimage/exptypes`.
- Image reference parsing: `github.com/distribution/reference`.
- Content metadata: `github.com/containerd/containerd/v2/core/content`.
- Logging: `github.com/containerd/log`.
- OCI descriptor types: `github.com/opencontainers/image-spec/specs-go/v1`.
- Local sanitizer: `daemon/internal/builder-next/exporter/overrides`.

**Integration role**
- Acts as a Moby policy layer around generic BuildKit exporter.
- Bridges BuildKit export outputs into:
  - containerd content labels for build-ref tracking,
  - daemon-level lifecycle hooks via callbacks (exported image ID + named refs).

**Risks**
- Hardcoded `"image.name"` output key is version-coupled to current vendored BuildKit behavior.
- `buildInfo.Ref` is embedded into a label key; unusual/long refs could affect label key validity or limits.
- Callback failures are not isolated (callbacks run inline); expensive or blocking handlers can impact export path.
- `time.Now()` timestamp source is local wall clock; skew can affect downstream interpretation.
- Always forcing `DanglingEmptyOnly=true` changes behavior globally for wrapped exports and may surprise callers expecting upstream defaults.

**Study notes**
- Verify `overrides.SanitizeRepoAndTags` semantics (normalization, deduping, error cases) since it gates all names.
- Check containerd `content.Update(..., "labels.<key>")` behavior for concurrent updates and label-size constraints.
- Review downstream consumers of `BuildRefLabel` and callbacks to understand lifecycle guarantees and ordering assumptions.

