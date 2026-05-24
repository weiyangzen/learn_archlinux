# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/attestations.go

Source group: `group-033566-2b8e3c8cf741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/annotations.go`

- **Purpose:** Parses exporter metadata keys into structured OCI annotation buckets and resolves effective annotations per platform.
- **Important symbols/config:** `Annotations` (four scopes: `Index`, `IndexDescriptor`, `Manifest`, `ManifestDescriptor`), `AnnotationsGroup` keyed by platform string (`""` = global/default), `ParseAnnotations`, `Platform`, `Merge`.
- **Dependencies:** `exptypes.ParseAnnotationKey` (key syntax and type parsing), `platforms.FormatAll` (platform key format), Go `maps.Copy`.
- **Integration role:** Used by option loading and export flow so user-provided metadata annotations land on the right OCI object (index vs manifest vs descriptors).
- **Risks:** `Platform()` merges all `Index`/`IndexDescriptor` entries across the whole group (not platform-filtered), so key collisions can override nondeterministically due to map iteration order.
- **Study notes:** Platform-specific selection is only applied for `Manifest` and `ManifestDescriptor`; global (`""`) plus exact formatted platform keys are the lookup path.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/attestations.go`

- **Purpose:** Post-processes SPDX in-toto attestations and annotates files with source layer digests (`FileComment: layerID: ...`).
- **Important symbols/config:** `supplementSBOM`, `decodeSPDX`, `encodeSPDX`, `fileLayerFinder` (`pending`, `cache`, reverse layer traversal), `intotoPlatform` (`unknown/unknown`).
- **Dependencies:** BuildKit `attestation.ReadAll`, SPDX tooling (`spdx_json`, `spdx`), cache refs (`FileList`, `Release`), `solver.Remote.Descriptors`, in-toto predicate type constants.
- **Integration role:** Called during multi-platform export attestation handling before statements are materialized into attestation manifests.
- **Risks:** Silent fallback on SPDX decode failure (returns original attestation), `find` is explicitly not concurrency-safe, and layer-chain/descriptor length mismatch is hard-fail.
- **Study notes:** Whiteouts are ignored intentionally; if file was deleted later, finder returns the creator layer. Creator metadata is appended (`Tool: buildkit-<version>`).

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/export.go`

- **Purpose:** Implements the `image` exporter instance lifecycle: parse attrs, commit image/index, optionally store, unpack, and push.
- **Important symbols/config:** `imageExporter.Resolve`, `imageExporterInstance.Export`, exporter flags (`push`, `push-by-digest`, `store`, `unpack`, `insecure`, `name-canonical`, dangling name options), temporary lease via `leaseutil.WithLease`, `finalize` push callback.
- **Dependencies:** containerd image/content/lease APIs, BuildKit `ImageWriter.Commit`, cache remotes, push subsystem, progress + errgroup utilities.
- **Integration role:** Main orchestration layer between solver outputs and registry/store side effects; returns response metadata (`digest`, descriptor, config digest) plus descriptor reference for build history leasing.
- **Risks:** `rewrite-timestamp` and `unpack` are incompatible (explicit error), strict remote integrity checks when `storeAllowIncomplete` is false can fail late, and `getLayers`/manifest assumptions are strict.
- **Study notes:** Push is deferred to finalize callback; storing/tagging happens during export. Descriptor lease ownership is intentionally transferred to `DescriptorReference.Release()`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/opts.go`

- **Purpose:** Parses and normalizes image commit options from exporter attrs.
- **Important symbols/config:** `ImageCommitOpts` (`ImageName`, compression/ref config, OCI mode flags, annotations, epoch, attestation/timestamp controls), `Load`, `EnableOCITypes`, `EnableForceCompression`.
- **Dependencies:** `exptypes` option keys, epoch parser, compression attribute parser, logger `bklog`.
- **Integration role:** Canonical option pre-processing before export; also extracts annotation keys out of generic attrs and merges into `AnnotationsGroup`.
- **Risks:** Boolean parsing is strict; malformed values hard-fail. Some flags auto-enable others (e.g., OCI artifact/compression constraints forcing OCI types), which can surprise callers.
- **Study notes:** `Load` returns unconsumed attrs (`rest`) for downstream handling; empty string acts as default-true for selected flags through helper behavior.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/patch.go`

- **Purpose:** Non-nydus build variant of `patchImageLayers`; only normalizes layers/history.
- **Important symbols/config:** Build tag `!nydus`; function `patchImageLayers` delegates to `normalizeLayersAndHistory`.
- **Dependencies:** shared normalization logic in `writer.go`.
- **Integration role:** Compile-time branch point so core export path remains stable without nydus-specific behavior.
- **Risks:** None beyond normalization behavior inherited from shared function.
- **Study notes:** Signature matches nydus variant for transparent call sites.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/patch_nydus.go`

- **Purpose:** Nydus build variant that appends merged bootstrap layer before normalization.
- **Important symbols/config:** Build tag `nydus`, compression type gate `compression.Nydus`, `cache.MergeNydus`.
- **Dependencies:** nydus compression config, cache merge helper, shared normalization.
- **Integration role:** Injects nydus filesystem metadata layer into exported manifest descriptor list when nydus compression is active.
- **Risks:** Merge failure aborts export; behavior diverges by build tag and compression mode, so troubleshooting must account for both dimensions.
- **Study notes:** For non-nydus compression, behavior is identical to `patch.go`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/writer.go`

- **Purpose:** Core image/index/attestation blob construction and persistence to content store.
- **Important symbols/config:** `ImageWriter.Commit`, `exportLayers`, `rewriteRemoteWithEpoch`, `commitDistributionManifest`, `commitAttestationsManifest`, `patchImageConfig`, `normalizeLayersAndHistory`, `RemoveInternalLayerAnnotations`.
- **Dependencies:** containerd content/images/diff/labels, BuildKit cache/attestation/session/result/tracing/progress, OCI + Docker image specs, in-toto statements.
- **Integration role:** Converts solver refs + metadata into OCI/Docker manifests, configs, indexes, and attestation manifests; used directly by exporter `Export`.
- **Risks:** Strict platform/ref mapping validation; media-type conversions and history normalization can mask malformed upstream configs; timestamp rewrite depends on epoch availability and may partially rewrite with warnings; index path requires OCI mode for attestations and some annotation scopes.
- **Study notes:** Handles both single-platform manifest and multi-platform index flows. Inline cache is embedded in config (`moby.buildkit.cache.v0`). Attestation manifests can be classic image-manifest style or OCI artifact mode (`subject` + artifact type).

