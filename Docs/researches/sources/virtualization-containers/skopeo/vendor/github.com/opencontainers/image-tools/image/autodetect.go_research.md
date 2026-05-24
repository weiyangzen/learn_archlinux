# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/autodetect.go

Source group: `group-037373-7bd144e49f6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/autodetect.go`
- **Purpose:** Lightweight input-type detection for validation entrypoints (`layout` dir vs archive file).
- **Important symbols/config:** `Autodetect(path)` and type constants (`TypeImageLayout`, `TypeImage`, `TypeImageZip`, etc.); only `imageLayout`, `image`, `imageZip` are currently returned.
- **Dependencies:** `os.Stat`, `os.Open`, `http.DetectContentType`, `io.LimitReader`, `ioutil.ReadAll`, `pkg/errors`.
- **Integration role:** Front-door helper to route callers toward `ValidateLayout`, `Validate` (tar-like), or `ValidateZip`.
- **Risks:** MIME sniffing from first 512 bytes is heuristic; `application/octet-stream` is treated as `TypeImage` (broad); defined constants for manifest/index/config are unused here.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/config.go`
- **Purpose:** Load OCI image config blob and translate it into an OCI runtime-spec process/rootfs skeleton.
- **Important symbols/config:** `findConfig`, `runtimeSpec`; `runtimeSpec` enforces `OS == "linux"`, merges `Entrypoint + Cmd`, default arg `sh`, parses `Config.User` as `uid` or `uid:gid`, maps `Volumes` to bind mounts.
- **Dependencies:** OCI image-spec (`v1.Image`, schema validators), OCI runtime-spec (`specs.Spec`), JSON decode, path/blob lookup via `walker`.
- **Integration role:** Used by runtime bundle creation (`createBundle`) to generate `config.json`.
- **Risks:** Limited user-format support (no username/group name resolution), minimal runtime defaults (no namespaces/cgroups/caps), volume handling is simplistic bind mount declaration only.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/descriptor.go`
- **Purpose:** Resolve descriptors from `index.json` and validate descriptor media type, digest, and size against blob contents.
- **Important symbols/config:** `listReferences`, `findDescriptor`, `validateDescriptor`, `indexPath`.
- **Dependencies:** OCI `v1.Index`/`v1.Descriptor`, JSON decode, digest verifier APIs, `walker.get/find/walk`.
- **Integration role:** Core selection/verification primitive used by validate/unpack/bundle flows.
- **Risks:** `findDescriptor` mutates slices while iterating forward, which can skip candidates; platform filter mixes mutated `descs` with `index.Manifests[i]`; only exact `key=value` criteria supported.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/doc.go`
- **Purpose:** Package-level docstring.
- **Important symbols/config:** Declares scope: validation, unpacking OCI images, creating OCI runtime bundles.
- **Dependencies:** None.
- **Integration role:** Clarifies high-level API intent.
- **Risks:** None (documentation only).

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/image.go`
- **Purpose:** Public orchestration layer for validating layouts/zip/tar, unpacking images, and creating runtime bundles.
- **Important symbols/config:** `Validate*`, `Unpack*`, `CreateRuntimeBundle*`; shared internals `validate`, `unpack`, `createRuntimeBundle`, `filterManifest`; `validRefMediaTypes` allows manifest or index refs.
- **Dependencies:** Descriptor/index/manifest/config/layout helpers and `walker` implementations; `log.Logger` for validation output.
- **Integration role:** Main API surface exposed to callers in vendored `image-tools`.
- **Risks:** Some warnings use `fmt.Println` instead of provided logger; index paths return on first matching manifest only; platform format must be `os:arch`; behavior depends heavily on correctness of descriptor filtering.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/index.go`
- **Purpose:** Locate and validate OCI image index blobs referenced by descriptor.
- **Important symbols/config:** `findIndex`, `validateIndex`.
- **Dependencies:** OCI schema validator for image index, JSON unmarshal, `walker`.
- **Integration role:** Enables multi-platform index handling in validate/unpack/bundle flows.
- **Risks:** `validateIndex` enforces each child as `MediaTypeImageManifest` only; no recursive index-of-index support here.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/layout.go`
- **Purpose:** Structural OCI layout validation (`blobs/`, `index.json`, `oci-layout`) before deeper processing.
- **Important symbols/config:** `layoutValidate`.
- **Dependencies:** Filesystem/archive traversal via `walker`, OCI schema validators (`index`, `layout header`), JSON parse of `v1.ImageLayout`.
- **Integration role:** Mandatory pre-check called by validate/unpack/bundle workflows.
- **Risks:** Case-insensitive basename checks (`EqualFold`) could accept odd casing; validates required files exist and schema shape, not full semantic consistency.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/manifest.go`
- **Purpose:** Manifest retrieval/validation plus layer extraction logic (compression detect + tar unpack + whiteout handling).
- **Important symbols/config:** `findManifest`, `validateManifest`, `unpackManifest`, `DetectCompression`, `unpackLayer`, `unpackLayerEntry`.
- **Dependencies:** tar/gzip/bzip2, OCI schema validators, filesystem operations, `logrus` debug logging, `walker`.
- **Integration role:** Core data-plane for turning OCI layers into filesystem rootfs and ensuring layer/config descriptors are valid.
- **Risks:** `xz` explicitly unsupported; path safety checks exist but rely on prefix/path normalization patterns that deserve careful audit; extraction mutates filesystem aggressively (`RemoveAll` on replacement/whiteout); empty-destination requirement may surprise callers.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/project.go`
- **Purpose:** Project metadata constants for external links.
- **Important symbols/config:** `SpecURL`, `IssuesURL`.
- **Dependencies:** None.
- **Integration role:** Likely used by CLI/help text in upstream tooling.
- **Risks:** Mutable `var` instead of `const` (can be reassigned in-process).

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-tools/image/walker.go`
- **Purpose:** Abstraction layer over storage formats (directory, tar stream, zip file) with uniform `walk/get/find`.
- **Important symbols/config:** `walker` interface; implementations `tarWalker`, `pathWalker`, `zipWalker`; sentinel `errEOW`.
- **Dependencies:** `archive/tar`, `archive/zip`, `os`, `filepath`, `sync.Mutex`, OCI descriptors.
- **Integration role:** Foundational I/O backend enabling all higher-level validation/unpack logic to be format-agnostic.
- **Risks:** Zip walker defers `Close` inside loop (many entries can accumulate open handles until function return); tar walker serializes shared reader with mutex (safe but no parallelism); path walker intentionally does not follow symlinks (behavioral constraint to remember).

### Study Notes
- The package is organized as a pipeline: `layout/descriptor/index/manifest/config` validators + `walker` backends + orchestration in `image.go`.
- Most integrity checks rely on descriptor digest/size verification via `walker.get`, so backend correctness is security-critical.
- Multi-platform logic is index-driven; platform selection currently expects a strict `os:arch` string and returns first matching manifest path in some flows.


