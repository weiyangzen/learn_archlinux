# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/winlayers/apply_nydus.go

Source group: `group-033709-b797135e65e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/winlayers/applier.go`

- Purpose: Wraps a `diff.Applier` so non-Windows hosts can correctly apply Windows-formatted layers when a context flag is enabled.
- Important symbols/configuration:
  - `NewFileSystemApplierWithWindows(cs, a)`: returns passthrough on Windows runtime, wrapper elsewhere.
  - `winApplier.Apply(...)`: main decision point.
  - Media-type hack: rewrites `application/vnd.docker.image.rootfs.diff.tar.gzip.zstd`-style Docker `+.zstd` layer type (`images.MediaTypeDockerSchema2Layer+".zstd"`) to OCI zstd media type.
  - `hasWindowsLayerMode(ctx)`: if false, delegates to `apply(...)`; if true, custom unpack path.
  - Custom filter keeps only `Files/` entries and strips prefix so extracted content lands in root.
  - `readCounter` + `digest.Canonical.Digester()`: computes output descriptor size/digest while streaming.
- Dependencies:
  - containerd content/mount/archive/diff/images/compression APIs.
  - OCI descriptor types and digest libs.
  - `context.go` mode flag; `apply.go`/`apply_nydus.go` for default path.
- Integration role:
  - Bridges Linux/BuildKit apply pipeline with Windows layer tar conventions (`Files/` namespace).
  - Produces normalized OCI layer descriptor after transformed apply.
- Risks:
  - `filter` runs in goroutine with pipe; misuse/cancellation bugs can deadlock if not drained.
  - Only `Files/` is applied; any required non-`Files/` payload is dropped.
  - Media-type rewrite is intentionally “lie-and-continue”; future type changes could break assumptions.
- Study notes:
  - Trace `filter()` + `discard(err)` flow carefully; it is the key error-propagation/cancellation mechanism.
  - Verify how `archive.Apply` handles Windows metadata once headers are rewritten/filtered.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/winlayers/apply.go`

- Purpose: Default (non-nydus build) apply implementation for `winApplier`.
- Important symbols/configuration:
  - Build tag `//go:build !nydus`.
  - `(*winApplier).apply(...)` is pure passthrough to wrapped `s.a.Apply(...)`.
- Dependencies:
  - containerd `diff`, `mount`, OCI descriptor.
- Integration role:
  - Keeps `applier.go` generic while feature-switching nydus behavior at build time.
- Risks:
  - None in logic; behavior entirely depends on upstream wrapped applier.
- Study notes:
  - Compare with `apply_nydus.go` to understand build-time behavior divergence.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/winlayers/apply_nydus.go`

- Purpose: Nydus-specific apply path when built with `nydus` tag; unpacks nydus blobs before applying.
- Important symbols/configuration:
  - Build tag `//go:build nydus`.
  - `isNydusBlob(...)`: requires both nydus media type and nydus annotation key.
  - `(*winApplier).apply(...)`:
    - non-nydus blobs delegate to wrapped applier.
    - nydus blobs: `nydusify.Unpack` streams tar via `io.Pipe`, then `archive.Apply`.
    - computes canonical digest/size of unpacked stream and returns OCI layer descriptor.
- Dependencies:
  - nydus-snapshotter converter (`nydusify`), containerd archive/mount/diff, OCI/digest libs.
- Integration role:
  - Allows same `winApplier` abstraction to handle alternate layer backend (nydus) transparently.
- Risks:
  - Pipe/goroutine lifecycle must align; unpack failures rely on `CloseWithError` propagation.
  - Descriptor digest reflects unpacked tar stream, not original blob digest; callers must expect this semantic.
- Study notes:
  - Confirm expected descriptor contract in callers when source artifact is a nydus blob.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/winlayers/context.go`

- Purpose: Context flag utility to toggle Windows layer mode behavior.
- Important symbols/configuration:
  - `contextKey` = `"buildkit/winlayers-on"`.
  - `UseWindowsLayerMode(ctx)` sets boolean flag.
  - `hasWindowsLayerMode(ctx)` checks presence (non-nil), not strict bool type/value.
- Dependencies:
  - Go `context`.
- Integration role:
  - Shared control-plane switch used by both applier and differ wrappers.
- Risks:
  - Presence-based check means any non-nil value under key enables mode.
- Study notes:
  - Search for all `UseWindowsLayerMode` call sites to map where Windows semantics are intentionally activated.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/winlayers/differ.go`

- Purpose: Wraps a `diff.Comparer` to emit Windows-compatible layer tar structure and metadata when Windows layer mode is enabled.
- Important symbols/configuration:
  - `NewWalkingDiffWithWindows(store, d)` returns `winDiffer`.
  - `Compare(...)`:
    - passthrough unless `hasWindowsLayerMode(ctx)`.
    - supports only OCI uncompressed or gzip media types; defaults to gzip.
    - writes diff to content store with optional labels/reference handling.
    - for gzip path, sets `labels.LabelUncompressed` to SHA256 of uncompressed stream.
  - `makeWindowsLayer(...)`:
    - transforms regular diff tar into Windows layer tar.
    - adds top-level `Hives/` and `Files/`.
    - prefixes file paths with `Files/`, adjusts links.
    - applies Windows PAX metadata (`MSWINDOWS.fileattr`, `MSWINDOWS.rawsd`, `LIBARCHIVE.creationtime`).
  - `prepareWinHeader`, `addSecurityDescriptor`: central Windows metadata encoding.
  - `uniqueRef()`: timestamp + random bytes for content writer reference.
- Dependencies:
  - containerd content/diff/mount/archive/compression/labels, OCI/digest, BuildKit logging.
- Integration role:
  - Produces Windows-layer-compliant archive format from generic filesystem diffs so downstream Windows apply logic can consume consistently.
- Risks:
  - Hardcoded security descriptor payloads may be brittle across Windows ACL expectations.
  - Asynchronous pipe/tar goroutine can hide failures unless `done` channel is always awaited (it is in current paths).
  - Unsupported media types return not-implemented; callers must handle gracefully.
- Study notes:
  - `makeWindowsLayer` is the core compatibility adapter; pair its output conventions with `applier.go` filter logic (`Files/` strip) to understand round-trip behavior.
  - Review label/reference lifecycle for aborted writes to ensure no leaked content on failures.

