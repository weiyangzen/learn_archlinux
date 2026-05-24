# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/tarball/tarball_reference.go

Source group: `group-037539-0418cbfb3647`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/tarball/doc.go`
- **Purpose:** Package-level documentation for `tarball`, showing how to construct an image source from tar layer archive(s), optionally mutate config/annotations, and copy into another transport.
- **Important symbols/config:** `tarball.ConfigUpdater`, `ConfigUpdate(config, annotations)`, `alltransports.ParseImageName("tarball:...")`, destination example `docker-daemon:mock:latest`.
- **Dependencies shown:** `copy.Image`, `signature.DefaultPolicy`/`NewPolicyContext`, OCI image spec types (`imgspecv1.Image`, annotation keys).
- **Integration role:** Defines intended user flow: parse tarball reference -> update config/annotations -> copy via generic image copy pipeline.
- **Risks:** Example uses `panic` and assumes reference implements `ConfigUpdater`; real callers should handle errors and policy/signature behavior carefully.
- **Study notes:** This file is a usage contract and onboarding reference, not executable transport logic.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/tarball/tarball_reference.go`
- **Purpose:** Defines concrete image reference for `tarball:` transport and implements core `types.ImageReference` behaviors.
- **Important symbols/config:** `ConfigUpdater` interface; `tarballReference{config, annotations, filenames, stdin}`; `ConfigUpdate` merges annotations via `maps.Copy`.
- **Dependencies:** `go.podman.io/image/v5/types`, `internal/image.FromReference`, Docker reference interface (returns `nil`), filesystem deletion via `os.Remove`.
- **Integration role:** Bridge object used by transport/parser and source builder; supports `NewImage`, `NewImageSource` (implemented elsewhere), and read-only transport semantics.
- **Risks:** `DeleteImage` removes underlying tar files from disk (destructive if misused); no policy identity/namespaces (returns empty/nil), so policy scoping is intentionally minimal.
- **Study notes:** `NewImageDestination` explicitly rejects writes, reinforcing one-way import design.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/tarball/tarball_src.go`
- **Purpose:** Builds an OCI image source from one or more tarball inputs by computing digests, config blob, and manifest in memory.
- **Important symbols/config:** `tarballImageSource`, `tarballBlob`, `NewImageSource`, `GetBlob`, `GetManifest`; uses `config.History[0].Comment` as default layer comment seed; sets defaults for `Created`, `Architecture`, `OS`, `RootFS`, `History`.
- **Dependencies:** OCI digest/spec packages, Podman internal image source helpers (`impl`, `stubs`), compression detection/decompression (`pkg/compression`), filesystem and JSON marshaling.
- **Integration role:** Core importer implementation for `tarball:` transport, producing standard OCI manifest/config/layer descriptors consumable by generic copy/push code.
- **Risks:** Full digesting reads entire layer streams (`io.Copy` to discard) and currently not cancellable (`TODO` notes lack of `ctx.Done()` handling); `stdin` is buffered in memory; compressed layer media-type fallback defaults to gzip for unknown formats (historically compatible but semantically imperfect); `HasThreadSafeGetBlob` is false.
- **Study notes:** Blob map keys are compressed blob digests; diffIDs represent uncompressed digests; annotation map is cloned into manifest to avoid later mutation side effects.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/tarball/tarball_transport.go`
- **Purpose:** Implements transport registration and reference parsing for `tarball:` URLs/strings.
- **Important symbols/config:** constants `transportName="tarball"`, `separator=":"`; global `Transport`; `ParseReference`, `NewReference`, `ValidatePolicyConfigurationScope`, `init()` registration.
- **Dependencies:** Podman transport registry (`transports.Register`), image transport interfaces (`types`), filesystem/stdin I/O.
- **Integration role:** Entry point from transport parsing (`alltransports`) into `tarballReference`; validates file existence up front and captures stdin when `-` is used.
- **Risks:** `:` separator forbids paths containing `:` (notably problematic for some path styles such as Windows drive syntax); parsing `-` reads entire stdin into memory; `ValidatePolicyConfigurationScope` rejects non-default scopes.
- **Study notes:** This transport is intentionally read-only and “makeshift,” designed for import-style workflows rather than full registry-like semantics.

