# Research: sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/v1/zz_deepcopy_generated.go

Source group: `group-037310-2f22d6ed0b48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.go`
- **Purpose:** Defines OCI/Docker image config schema types (`ConfigFile`, `Config`, `RootFS`, `History`, `HealthConfig`) and parser `ParseConfigFile`.
- **Important symbols/config:**
  - `ConfigFile` includes OCI fields plus Docker compatibility fields (`docker_version`, `os.version`).
  - `ConfigFile.Platform()` derives a `*Platform` or returns `nil` when platform fields are empty.
  - `Time` wraps `time.Time` with custom deep-copy behavior.
  - `HealthConfig` uses `time.Duration` (nanoseconds in JSON).
- **Dependencies:** `encoding/json`, `io`, `time`; internal types `Hash`, `Platform`.
- **Integration role:** Core typed boundary for reading/writing image configuration and feeding platform/metadata decisions across image operations.
- **Risks:** Deprecated `DockerVersion` still present (future removal risk); duration encoding expectations can mismatch external producers/consumers.
- **Study notes:** Compare fields against OCI config spec and Docker legacy keys; check where `ConfigFile.Platform()` is consumed for multi-platform selection.

### `doc.go`
- **Purpose:** Package-level docs and codegen directive for deep-copy generation.
- **Important symbols/config:** `+k8s:deepcopy-gen=package` enables Kubernetes deepcopy tooling over package structs.
- **Dependencies:** Build/codegen tooling, not runtime logic.
- **Integration role:** Signals that `zz_deepcopy_generated.go` is expected/maintained from source structs.
- **Risks:** Directive drift can silently desync generated deepcopy code from model structs.
- **Study notes:** Treat as metadata anchor; verify generation workflow in upstream/vendor update process.

### `hash.go`
- **Purpose:** Canonical digest type and helpers for parsing, validation, JSON/text marshal, and SHA256 computation.
- **Important symbols/config:**
  - `Hash{Algorithm, Hex}` with `String()`, `NewHash`, `parse`.
  - Interfaces: `encoding.TextMarshaler`, `encoding.TextUnmarshaler`, `json.Marshaler`, `json.Unmarshaler`.
  - `Hasher(name)` currently only guarantees `"sha256"`.
  - `SHA256(r io.Reader)` returns `(Hash, bytesRead, error)`.
- **Dependencies:** `crypto`, `encoding/*`, `fmt`, `hash`, `io`, `strings`.
- **Integration role:** Fundamental identifier type used throughout manifests, layer lookup, config references.
- **Risks:** Strict lowercase-hex parsing rejects uppercase inputs; limited algorithm support may break non-sha256 cases.
- **Study notes:** Track all call sites expecting algorithm flexibility; verify digest normalization assumptions.

### `image.go`
- **Purpose:** Declares `Image` interface for OCI image interactions.
- **Important symbols/config:** Methods for layers, media type, size, config, manifest, digest, and layer lookup by digest/diffID.
- **Dependencies:** `types.MediaType`, package-local `Layer`, `Hash`, `Manifest`, `ConfigFile`.
- **Integration role:** Primary abstraction boundary allowing multiple concrete image backends (registry, tarball, mutate wrappers, etc.).
- **Risks:** Interface evolution is high-impact for all implementers.
- **Study notes:** Map concrete implementations in vendor tree; check caching/consistency behavior per method.

### `index.go`
- **Purpose:** Declares `ImageIndex` interface for OCI image indexes (manifest lists).
- **Important symbols/config:** Accessors for media type/digest/size/raw manifest; retrieval of child `Image` or nested `ImageIndex` by digest.
- **Dependencies:** `types.MediaType`, `Hash`, `IndexManifest`, `Image`.
- **Integration role:** Multi-arch/multi-artifact entry point used for platform-aware resolution.
- **Risks:** Digest-based child lookup requires precise descriptor consistency; errors can surface late at resolution time.
- **Study notes:** Examine platform selection logic in higher layers that traverse this interface.

### `layer.go`
- **Purpose:** Declares `Layer` interface encapsulating compressed/uncompressed layer access and metadata.
- **Important symbols/config:** `Digest`, `DiffID`, `Compressed`, `Uncompressed`, `Size`, `MediaType`.
- **Dependencies:** `io.ReadCloser`, `types.MediaType`, `Hash`.
- **Integration role:** Standard contract for filesystem layer IO and hashing workflows.
- **Risks:** Reader lifecycle/close discipline and repeated stream access semantics depend on implementations.
- **Study notes:** Verify whether implementations are rewindable, cached, or one-shot streams.

### `manifest.go`
- **Purpose:** Defines structured OCI manifest/index/descriptor models and parse helpers.
- **Important symbols/config:**
  - `Manifest`, `IndexManifest`, `Descriptor`.
  - OCI 1.1-related fields: `Subject`, `ArtifactType`, descriptor `Data`, `URLs`, `Annotations`, `Platform`.
  - `ParseManifest`, `ParseIndexManifest`.
- **Dependencies:** `encoding/json`, `io`, `types.MediaType`, `Hash`, `Platform`.
- **Integration role:** Serialization/deserialization backbone for image and index metadata exchange.
- **Risks:** Parser does decode-only (no semantic validation), so malformed-but-decodable content can pass through.
- **Study notes:** Pair with validation layers elsewhere; inspect how `Subject`/`ArtifactType` are used for referrers/artifacts.

### `platform.go`
- **Purpose:** Platform model plus formatting, parsing, equality, and requirement matching utilities.
- **Important symbols/config:**
  - `Platform.String()` renders `os/arch/variant:os.version`.
  - `ParsePlatform()` accepts partial strings; errors only on too many `/`.
  - `Equals()` and `Satisfies()` semantics differ (exact vs requirement-based subset/superset behavior).
- **Dependencies:** `fmt`, `sort`, `strings`.
- **Integration role:** Core for multi-platform image matching and descriptor filtering.
- **Risks:** `stringSliceEqualIgnoreOrder` sorts slices in place, mutating caller data (possible side effects/data races).
- **Study notes:** Audit call sites passing shared slices; consider defensive copies where equality checks should be non-mutating.

### `progress.go`
- **Purpose:** Defines transfer progress update payload.
- **Important symbols/config:** `Update{Total, Complete, Error}` with deepcopy generation disabled (`+k8s:deepcopy-gen=false`).
- **Dependencies:** None beyond built-ins.
- **Integration role:** Lightweight status channel contract for long-running copy/pull/push operations.
- **Risks:** `Error` field in streamed updates may require explicit terminal-state handling conventions.
- **Study notes:** Check producers/consumers for completion semantics and partial-failure behavior.

### `zz_deepcopy_generated.go`
- **Purpose:** Auto-generated deep-copy methods for v1 structs.
- **Important symbols/config:** `DeepCopyInto` / `DeepCopy` for `Config`, `ConfigFile`, `Descriptor`, `Manifest`, `IndexManifest`, `Platform`, etc.
- **Dependencies:** Generated from source structs and deepcopy-gen directives.
- **Integration role:** Prevents aliasing bugs when structs include maps/slices/pointers and are reused/mutated.
- **Risks:** Vendor updates that change struct fields without regenerating can introduce shallow-copy defects.
- **Study notes:** Treat as generated artifact; verify generation step in upstream sync process and avoid manual edits.

