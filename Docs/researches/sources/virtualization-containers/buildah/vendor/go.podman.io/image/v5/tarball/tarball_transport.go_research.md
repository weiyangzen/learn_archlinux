# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/tarball/tarball_transport.go

Source group: `group-028002-80bb14e4a2a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/tarball/doc.go`
- **Purpose:** Package-level docs and usage example for building a synthetic image from one or more tarballs, optionally updating OCI config + annotations before copying to another transport.
- **Important symbols/config:** Demonstrates `tarball.Transport.ParseReference` / `alltransports.ParseImageName("tarball:...")`, `tarball.ConfigUpdater`, and `ConfigUpdate(config, annotations)`.
- **Dependencies:** `copy.Image`, signature policy/context (`signature.DefaultPolicy`, `NewPolicyContext`), OCI image-spec types.
- **Integration role:** Serves as the contract narrative for callers: parse tarball ref, mutate config/annotations, then use standard containers/image copy pipeline.
- **Risks:** Example uses `panic` style flow (fine for docs, not production). No mention of path-separator constraints or stdin buffering behavior.
- **Study notes:** Confirms this transport is source-oriented in practice and supports pre-copy metadata mutation via `ConfigUpdater`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/tarball/tarball_reference.go`
- **Purpose:** Implements `types.ImageReference` for `tarball:` and exposes mutable config/annotation state through `ConfigUpdater`.
- **Important symbols/config:** `tarballReference{config, annotations, filenames, stdin}`; `ConfigUpdate`; `NewImage`; `DeleteImage`; `NewImageDestination` (explicitly unsupported).
- **Dependencies:** `internal/image.FromReference`, OCI image-spec config type, `maps.Copy`, filesystem removal via `os.Remove`.
- **Integration role:** Bridge object between parsed transport references and concrete image source creation (`NewImageSource` in `tarball_src.go`).
- **Risks:** `DeleteImage` removes source files listed in reference (dangerous if caller expects immutable input artifacts). `StringWithinTransport` joins with `:` so filenames cannot contain separator.
- **Study notes:** Policy identity/namespaces intentionally empty/nil, so policy scoping is effectively only default scope.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/tarball/tarball_src.go`
- **Purpose:** Materializes an OCI image view from tarball inputs by computing layer digests/descriptors, generating config JSON, and generating a v2 OCI manifest.
- **Important symbols/config:** `tarballImageSource`, `tarballBlob`, `NewImageSource`, `GetBlob`, `GetManifest`; compression detection; `RootFS.DiffIDs`; history synthesis; default `Architecture/OS` from `runtime`.
- **Dependencies:** OCI digest + image-spec packages, internal image source impl/stubs, compression detection/decompression (`pkg/compression`), JSON marshaling, filesystem I/O.
- **Integration role:** Core read-path implementation backing copy/export flows from `tarball:` into other transports.
- **Risks:** Full tar streams are read to compute digests and are not cancellable (`TODO` notes `ctx.Done()` not used). `stdin` content is buffered in memory. Unknown compression formats fall back to gzip media type (explicitly marked historically incorrect). `HasThreadSafeGetBlob=false`.
- **Study notes:** Blob digest is over original bytes; diffID is over uncompressed bytes when compressed, matching OCI semantics. Manifest lists are not supported (`instanceDigest != nil` errors).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/tarball/tarball_transport.go`
- **Purpose:** Registers and implements `tarball` transport parsing and reference construction.
- **Important symbols/config:** `transportName="tarball"`, `separator=":"`, global `Transport`, `ParseReference`, `NewReference`, `ValidatePolicyConfigurationScope`, `init()` registration.
- **Dependencies:** `transports.Register`, `types.ImageTransport`, stdlib `io/os/strings/errors`.
- **Integration role:** Entry point from transport parsing (`tarball:...`) into `tarballReference`; validates inputs and pre-checks file readability.
- **Risks:** `ParseReference` reads entire stdin when `-` is used (memory pressure for large input). Separator-based splitting means colon-containing paths are rejected by `NewReference`, limiting path compatibility.
- **Study notes:** Transport is effectively read-only (`NewImageDestination` unsupported in reference type) and policy scopes are restricted to default empty scope only.

