# Research: sources/virtualization-containers/moby/internal/testutil/specialimage/multiplatform.go

Source group: `group-032778-52855efbc634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/configtarget.go`
- Purpose: Builds an OCI index whose target descriptor is an image config blob (not a manifest/index), to exercise non-standard target handling.
- Important symbols/config: `ConfigTarget`, hardcoded ref `config:latest`, platform `linux/amd64`, config env `FOO=BAR`, annotation `io.containerd.image.name`.
- Dependencies: `reference.ParseNormalizedNamed`, `platforms.MustParse`, OCI types, local helpers `writeJsonBlob` and `ociImage`.
- Integration role: Negative/edge-case fixture for image resolution/load paths expecting manifest/index targets.
- Risks: Uses `MustParse` (panic if malformed constant); creates unusual artifact shape that may break strict OCI consumers by design.
- Study notes: Good example of descriptor-level testing; compare with `TextPlain` for another non-standard payload pattern.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/dangling.go`
- Purpose: Creates a “dangling” image fixture (no tag, no layers) with fixed digests and a test label.
- Important symbols/config: `Dangling`, constants `danglingImageManifestDigest` and `danglingImageConfigDigest`, `RepoTags:null`, `Layers:null`, label `org.mobyproject.test.specialimage=1`.
- Dependencies: `os`, `filepath`, `strings`, OCI descriptor types only for return type.
- Integration role: Tests behavior around untagged images and metadata-only images in OCI-layout-like directory content.
- Risks: Handwritten JSON and hardcoded digests are brittle; function returns `nil, nil` instead of constructed index, so callers must tolerate absent in-memory index.
- Study notes: Mixes `index.json` + Docker `manifest.json`; useful to test dual-format import paths.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/emptyfs.go`
- Purpose: Produces legacy Docker archive fixture with an empty rootfs/layer tar.
- Important symbols/config: `EmptyFS`, fixed legacy IDs, `VERSION`, `repositories`, config JSON with historical Docker metadata, 10240-byte NUL tar via `zeroReader`.
- Dependencies: `io`, `os`, `filepath`, OCI type import for signature.
- Integration role: Regression fixture for old Docker empty-filesystem behavior (linked PR/issue in comments).
- Risks: Many hardcoded historical fields; `zeroReader.Read` uses `for idx := range l` (depends on modern Go range-over-int support).
- Study notes: This is legacy-archive focused rather than OCI-layout focused; useful for importer compatibility tests.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/emptyindex.go`
- Purpose: Creates an OCI image index with zero manifests.
- Important symbols/config: `EmptyIndex`, ref `emptyindex:latest`, `SchemaVersion:2`, media type `application/vnd.oci.image.index.v1+json`.
- Dependencies: OCI specs, `reference`, local `multiPlatformImage`.
- Integration role: Fixture for handling valid-but-empty indexes (`tianon/scratch:index` equivalent).
- Risks: Consumers may assume at least one manifest and fail; this is intentional test pressure.
- Study notes: Minimal constructor path for index-only edge cases.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/labeled.go`
- Purpose: Builds minimal single-platform image with supplied config labels and no layers.
- Important symbols/config: `Labeled(dir, imageRef, labels)`, `platforms.DefaultSpec()`, empty `Layers`, rootfs type `"layers"`.
- Dependencies: `reference`, `platforms`, OCI types, local `writeJsonBlob`, `singlePlatformImage`, `blobPath`.
- Integration role: Label-filter testing fixture without filesystem-layer noise.
- Risks: Depends on caller-provided `imageRef` validity; nil/empty labels map behavior left to OCI JSON encoding semantics.
- Study notes: Clean template for metadata-focused image fixtures.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/load.go`
- Purpose: Defines common function type for special image generators.
- Important symbols/config: `type SpecialImageFunc func(string) (*ocispec.Index, error)`.
- Dependencies: OCI v1 types.
- Integration role: Enables registry/map/table-driven dispatch over fixture builders.
- Risks: Signature assumes optional in-memory index; some builders return `nil` index, so consumers must not assume non-nil.
- Study notes: Small but central abstraction for uniform test harness APIs.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/multilayer.go`
- Purpose: Core helpers for building OCI/Docker-compatible fixtures; includes multi-layer image generation and blob-writing primitives.
- Important symbols/config: `SingleFileLayer`, `MultiLayer`, `MultiLayerCustom`, `manifestItem`, `singlePlatformImage`, `ociImage`, `writeBlob`, `writeJsonBlob`, `writeLayerWithOneFile`, `blobPath`.
- Dependencies: `go-archive` tar creation, `compression.None`, `go-digest`, `uuid`, `reference`, `platforms`, OCI specs.
- Integration role: Foundational utility layer used by multiple fixture constructors; writes blobs, manifest.json, index.json, and `oci-layout`.
- Risks: `fileArchive` creates temp dir and never removes it (temp leak in long runs); write/rename flow is mostly safe but non-atomic across filesystems; digest/diffID conflation is acceptable here because layers are uncompressed.
- Study notes: This file provides the package’s main “image assembly pipeline”; understanding `writeBlob` and `singlePlatformImage` explains most other builders.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/multiplatform.go`
- Purpose: Generates multi-platform image index from a caller-provided platform list.
- Important symbols/config: `MultiPlatform`, per-platform payload `layer-<platform-string>`, returns both top-level index and per-platform manifest descriptors.
- Dependencies: `platforms.FormatAll`, `reference`, OCI specs, local `oneLayerPlatformManifest`, `multiPlatformImage`.
- Integration role: Fixture for platform selection/pull logic across arbitrary platform sets.
- Risks: No deduplication of duplicate platforms; ordering follows input and may affect deterministic assertions.
- Study notes: Good for tests that need descriptor list introspection (`[]ocispec.Descriptor` return).

## `sources/virtualization-containers/moby/internal/testutil/specialimage/partial.go`
- Purpose: Builds a multi-platform index where some platform manifests exist locally and others are descriptor-only (missing blobs).
- Important symbols/config: `PartialOpts{Stored, Missing}`, `PartialMultiPlatform`, synthetic missing digest `digest.FromBytes(platformStr)`, fixed missing size `128`.
- Dependencies: `platforms`, `reference`, `go-digest`, OCI specs, local `oneLayerPlatformManifest`, `multiPlatformImage`.
- Integration role: Simulates partial content stores and remote-missing manifests for lazy-fetch/error-path tests.
- Risks: Synthetic digest/size do not correspond to actual content; consumers must treat these as intentionally broken references.
- Study notes: Strong fixture for testing robustness in incomplete-cache scenarios.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/random.go`
- Purpose: Creates pseudo-random single-platform images for broader fixture variability; also provides helpers for legacy manifest reconstruction.
- Important symbols/config: `RandomSinglePlatform`, random ref `random-<int>:latest`, random layer count `0..7`, helpers `layersToDigests`, `blobPaths`, `readJson`, `LegacyManifest`.
- Dependencies: `math/rand`, `strconv`, `reference`, `go-digest`, `encoding/json`, filesystem packages, local blob/write helpers.
- Integration role: Property-style/fuzz-adjacent fixture source; `LegacyManifest` bridges OCI manifest blob to Docker `manifest.json`.
- Risks: Non-crypto RNG intentionally used; reproducibility depends on deterministic `rand.Source` provided by caller.
- Study notes: Useful when tests need broad image-shape coverage without hardcoding many fixtures.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/textplain.go`
- Purpose: Creates non-container artifact-like image: manifest with `text/plain` blob payload.
- Important symbols/config: `TextPlain`, fixed ref `tianon/test:text-plain`, blob `"{}"` with media type `text/plain`, config media type overridden to `application/vnd.oci.empty.v1+json`.
- Dependencies: `strings`, `reference`, OCI types, local `writeBlob`, `writeJsonBlob`, `ociImage`.
- Integration role: Tests acceptance/rejection of non-standard media types and artifact-ish manifests.
- Risks: Deliberately unusual media type combination may fail strict runtime/tooling paths.
- Study notes: Complements `ConfigTarget` for media-type and target-shape edge testing.

## `sources/virtualization-containers/moby/internal/testutil/specialimage/twoplatform.go`
- Purpose: Builds fixed two-platform image (`linux/amd64`, `linux/arm64`) and provides shared helpers for one-layer manifests and top-level multiplaform index wrapping.
- Important symbols/config: `TwoPlatform`, `FileInLayer`, `oneLayerPlatformManifest`, `multiPlatformImage`, image ref `twoplatform:latest`.
- Dependencies: `platforms.MustParse`, `reference`, `go-digest`, OCI specs, filesystem helpers for writing layout files.
- Integration role: Canonical multi-arch fixture and helper implementations used by `multiplatform.go`, `partial.go`, `emptyindex.go`.
- Risks: `MustParse` panic risk is low but present; annotations/refname set only when tagged refs provided.
- Study notes: `multiPlatformImage` writes an outer index pointing to an inner index blob, a pattern important to understand when validating descriptor chains.

