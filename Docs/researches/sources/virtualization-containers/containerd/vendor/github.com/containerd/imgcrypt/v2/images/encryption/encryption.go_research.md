# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/imgcrypt/v2/images/encryption/encryption.go

Source group: `group-028772-81b8d346f460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/imgcrypt/v2/images/encryption/client.go`

**Purpose**
- Provides containerd client option helpers to wire imgcrypt encryption/decryption behavior into pull/unpack/container-create flows.
- Bridges imgcrypt payload/config objects into containerd’s `diff`, `Unpack`, `Remote`, and `NewContainer` option APIs.

**Important symbols / configuration**
- `WithDecryptedUnpack(data *imgcrypt.Payload) diff.ApplyOpt`
- Marshals payload via `typeurl.MarshalAny` and injects it into `ApplyConfig.ProcessorPayloads` for every tool id in `imgcrypt.PayloadToolIDs`.
- `WithUnpackConfigApplyOpts(opt diff.ApplyOpt) containerd.UnpackOpt`
- Appends a low-level apply option into `UnpackConfig.ApplyOpts`.
- `WithUnpackOpts(opts []containerd.UnpackOpt) containerd.RemoteOpt`
- Adds unpack options at image remote operation level.
- `WithAuthorizationCheck(dc *encconfig.DecryptConfig) containerd.NewContainerOpts`
- On container creation, fetches referenced image and runs `CheckAuthorization` against image target descriptor.

**Dependencies**
- `containerd/v2` client/core APIs (`containers`, `diff`, remote/unpack/container opts).
- `imgcrypt` payload definitions and tool IDs.
- `ocicrypt` decrypt config (`encconfig.DecryptConfig`).
- `errdefs` for `IsNotFound`.
- `typeurl` for payload transport encoding.

**Integration role**
- Used by higher-level containerd consumers to enable transparent decryption during unpack and to enforce key authorization during container creation.
- `WithAuthorizationCheck` ties runtime admission to image-layer unwrap authorization logic in `encryption.go`.

**Risks**
- Authorization check intentionally allows container creation when image is missing (`NotFound`), so enforcement is deferred/absent in that path.
- Payload fan-out assumes all `PayloadToolIDs` should receive identical payload; tool-specific mismatch could fail later at processor stage.

**Study notes**
- This file is pure wiring/adapters; core crypto and manifest mutation logic lives in `encryption.go`.
- Good entry point to understand where decryption is injected into containerd lifecycle hooks.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/imgcrypt/v2/images/encryption/encryption.go`

**Purpose**
- Implements image/layer encryption, decryption, and authorization checks over OCI/Docker manifests and indices in containerd content store.
- Rewrites descriptors/manifests/indexes and stores new blobs with GC reference labels.

**Important symbols / configuration**
- `cryptoOp` enum: `cryptoOpEncrypt`, `cryptoOpDecrypt`, `cryptoOpUnwrapOnly`.
- `LayerFilter`: caller-provided predicate to select which layers to process.
- Detection helpers:
- `IsEncryptedDiff`, `HasEncryptedLayer`, `isLocalPlatform`.
- Layer transforms:
- `encryptLayer`, `decryptLayer`, exported `DecryptLayer`.
- Media type mapping between OCI/Docker plain and encrypted mediatypes (`encocispec.MediaTypeLayer*Enc`).
- Content mutation pipeline:
- `cryptLayer` reads blob, transforms, writes new blob (or reuses existing digest path), applies/filters annotations, runs encryption finalizer annotations.
- `ingestReader` writes unknown-digest blobs via `OpenWriter` + `Commit`.
- Manifest/index rewriting:
- `cryptChildren`, `cryptManifest`, `cryptManifestList`, dispatcher `cryptImage`.
- Public API:
- `EncryptImage`, `DecryptImage`.
- Converter adapters:
- `GetImageEncryptConverter`, `GetImageDecryptConverter`.
- Authorization:
- `CheckAuthorization` invokes `cryptImage` with `cryptoOpUnwrapOnly` and all-layer filter.

**Dependencies**
- containerd content/image APIs (`content`, `images`, `converter`), `errdefs`, `platforms`.
- `ocicrypt` for actual crypto operations and annotation handling.
- OCI/Docker descriptor/spec packages (`ocispec`, `specs-go`, `go-digest`).
- Standard `json`, `io`, `bytes`, `rand`, `errors`, `fmt`.

**Integration role**
- Core engine used by imgcrypt features in containerd ecosystem.
- Supports both direct image mutation and converter-based workflows.
- Feeds authorization gating (from `client.go`) by attempting key unwrap on current platform layers.

**Risks**
- Several error strings contain typo `"unsupporter layer MediaType"`; harmless but reduces diagnostics quality.
- `cryptoOpUnwrapOnly` behavior in manifest lists returns `"no manifest found for local platform"` if no local-platform manifest is processed; expected but strict.
- `cryptLayer` assumes annotation map from `FilterOutAnnotations` is writable when finalizer annotations are merged.
- Random ref names (`rand.Int`) for unknown digest writes are nondeterministic; acceptable for temp refs but affects reproducibility of ref naming.
- `cryptManifest` unmarshals manifest but doesn’t otherwise use parsed fields before delegating to `cryptChildren`; mainly a structure/read validation step.

**Study notes**
- Mental model: layer-level transform first, then parent manifest/index rewrite with fresh digest and GC labels.
- Distinguish two decrypt APIs:
- exported `DecryptLayer` returns descriptor + reader + digest.
- internal `decryptLayer` embeds digest directly into descriptor.
- `CheckAuthorization` does not persist decrypted payload; it uses unwrap-only path as a key-access proof.

