# Research: sources/virtualization-containers/podman/pkg/machine/ocipull/ociartifact_test.go

Source group: `group-034747-f832e9d5a72d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/machine/ocipull/oci.go`
- **Purpose:** Defines small shared primitives for OCI disk pulling: version wrapper and `Disker` interface.
- **Important symbols/config:**
  - `OSVersion` wraps `*semver.Version`.
  - `Disker` requires `Get() error`.
  - `getVersion()` reads Podman runtime version from `version.Version`.
  - `(*OSVersion).majorMinor()` formats `Major.Minor` tag string.
- **Dependencies:** `github.com/blang/semver/v4`, `go.podman.io/podman/v6/version`, `fmt`.
- **Integration role:** `majorMinor()` is used when auto-tagging image endpoints in artifact pull logic.
- **Risks:** `getVersion()` assumes `version.Version` is valid and meaningful for image tags; no validation or fallback.
- **Study notes:** This file is foundational glue; behavior impact comes from consumers (not here).

### `sources/virtualization-containers/podman/pkg/machine/ocipull/ociartifact.go`
- **Purpose:** Core workflow for locating, pulling, caching, unpacking, and decompressing VM disk artifacts from OCI images.
- **Important symbols/config:**
  - `OCIArtifactDisk` carries pull context/state (`dirs`, endpoint, cache path, VM type, pull options).
  - `DiskArtifactOpts` filters manifest entries by `arch`, `diskType`, `os`.
  - `NewOCIArtifactPull(...)` maps `GOARCH` to OCI arch (`amd64->x86_64`, `arm64->aarch64`), validates endpoint, auto-adds `:<major.minor>` tag for `docker://` refs without tag.
  - `Get()/GetNoCompress()/get()` orchestrate fetch/cache path and decompression.
  - `cleanCache()` behavior differs by `o.cache` mode.
  - `getDestArtifact()` resolves digest-specific ref and original layer filename annotation.
  - `unpack()` renames pulled blob to `<digest>.<kind>.<compression>` and removes temporary OCI layout dir.
  - `extractKindAndCompression()` derives suffix via last two extensions.
- **Dependencies:** OCI/image stack (`go.podman.io/image/...`, `opencontainers/*`), machine helpers (`define`, `compression`, `utils`), `logrus`, filesystem APIs.
- **Integration role:** Main implementation behind machine-image acquisition for VM provisioning; bridges registry metadata -> local cached compressed artifact -> final decompressed disk file.
- **Risks:**
  - Mixed user output/logging (`fmt.Printf` in `getDestArtifact`) may bypass structured logging.
  - `cleanCache()` can remove all cache entries when `o.cache` is enabled; broad cleanup may surprise callers.
  - `extractKindAndCompression()` is purely extension-based; unusual naming schemes may misclassify.
  - Assumes single-layer artifact manifests; multi-layer artifact images are hard-failed.
- **Study notes:** Follow call chain `Get -> get -> getDestArtifact/pull/unpack -> decompress`; this is the main control flow to trace during debugging.

### `sources/virtualization-containers/podman/pkg/machine/ocipull/ociartifact_test.go`
- **Purpose:** Table-driven unit tests for `extractKindAndCompression`.
- **Important symbols/config:** `Test_extractKindAndCompression` covers normal cases (`.qcow2.xz`, `.vhdx.zip`, `.raw.gz`) and edge cases (many extensions, one extension, none).
- **Dependencies:** Go `testing`.
- **Integration role:** Guards filename-suffix extraction behavior used during cache file renaming.
- **Risks:** Tests only suffix parsing; no coverage for pull/unpack/decompress pipeline.
- **Study notes:** Good quick spec for expected suffix behavior; useful when refactoring naming logic.

### `sources/virtualization-containers/podman/pkg/machine/ocipull/policy.json`
- **Purpose:** Signature policy allowing all images.
- **Important symbols/config:** `"default": [{"type": "insecureAcceptAnything"}]`.
- **Dependencies:** Consumed by containers/image signature policy loader conventions.
- **Integration role:** Represents permissive trust policy equivalent to fallback policy string in `pull.go`.
- **Risks:** No signature verification; security tradeoff is explicit.
- **Study notes:** Compare with runtime fallback `noSignaturePolicy` in code for consistency.

### `sources/virtualization-containers/podman/pkg/machine/ocipull/pull.go`
- **Purpose:** Generic OCI pull helper into local OCI layout with policy/system-context handling.
- **Important symbols/config:**
  - `pullOptions` (`skipTLSVerify`, `credentials`, `quiet`).
  - `systemContext()` sets TLS/auth in `types.SystemContext`.
  - `noSignaturePolicy` fallback JSON allows insecure acceptance.
  - `pull(...)` parses destination OCI layout ref, loads signature policy, falls back only on missing config file, then `copy.Image(...)`.
- **Dependencies:** `buildah/pkg/parse`, `image/v5 copy/layout/signature/types`, `storage/pkg/configfile`, logging and os/std context.
- **Integration role:** Called by `OCIArtifactDisk.pull` to materialize remote digest ref into local OCI directory.
- **Risks:**
  - Fallback policy disables signature checks if policy file missing.
  - `skipTLSVerify` and inline credentials handling are sensitive knobs; misconfiguration weakens transport/auth guarantees.
- **Study notes:** Error branches are important: only `ErrConfigFileNotFound` triggers insecure fallback.

### `sources/virtualization-containers/podman/pkg/machine/ocipull/source.go`
- **Purpose:** Reads OCI manifests to identify correct disk artifact digest and local blob metadata.
- **Important symbols/config:**
  - `GetLocalBlob(...)` opens local OCI layout image, ensures exactly one layer (`len(blobs)==1`), returns that blob.
  - `GetDiskArtifactReference(...)` validates top-level manifest is multi-image, iterates instances, matches by annotation `disktype` + platform arch/os, then validates selected manifest has single layer and required title annotation.
- **Dependencies:** `opencontainers/*`, `image/v5 image/manifest/layout/types`, `logrus`, JSON.
- **Integration role:** Digest-selection engine for platform-specific VM image artifacts; feeds `ociartifact.go` pull/unpack steps.
- **Risks:**
  - Strict assumptions (`single layer`, mandatory annotation) can break on producer format changes.
  - Uses `fmt.Println` in `GetLocalBlob`, potentially noisy in library contexts.
  - Returns generic `no valid disk artifact found`; limited diagnostics for why candidates failed.
- **Study notes:** Matching criteria are centralized here; if artifact resolution fails, inspect manifest annotations/platform fields first.

