# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/types/types.go

Source group: `group-037542-3968bef78ddd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/types/types.go`

**Purpose**
Defines the core public contracts and shared data types for the `containers/image` stack used by Skopeo/Podman image transports. This file is the abstraction layer between transport implementations (`docker`, `oci`, `dir`, daemon, etc.), copy/signature logic, and policy/config handling.

**Important symbols / configuration**
- `ImageTransport`, `ImageReference`: transport namespace + parse/identity/policy scope model.
- `ImageSource`, `ImageDestination`: pull/push side interfaces with strict lifecycle and call-order semantics.
- `Image`, `UnparsedImage`, `ImageCloser`: parsed vs unparsed image workflow (notably for signature verification before full interpretation).
- `BlobInfo`, `BlobInfoCache`, `BICTransportScope`, `BICLocationReference`: blob metadata and reuse/substitution cache model.
- `LayerCompression`, `LayerCrypto`: per-layer transform intent for manifest/layer update paths.
- `ManifestUpdateOptions` + `ManifestUpdateInformation`: mutation API for recomputing image manifests.
- `SystemContext`: very large runtime override surface for auth, TLS, registries, architecture/OS selection, compression, proxying, temp/cache paths.
- `OptionalBool`, `ShortNameMode`, `DockerAuthConfig`: user-input/state control primitives.
- `ProgressEvent`, `ProgressProperties`: copy progress event model.
- `ManifestTypeRejectedError`: typed rejection signal for manifest-conversion fallback logic.

**Dependencies**
- Standard libs: `context`, `crypto/tls`, `io`, `net/url`, `time`.
- External: `github.com/opencontainers/go-digest`, OCI spec `v1.Image`, Podman reference parsing (`docker/reference`), compression algorithm types.

**Integration role**
- Acts as the stable interface boundary all transports and higher-level copy/inspect/signature subsystems implement against.
- Encodes behavior contracts (digest verification responsibility, blob reuse rules, signature/policy identity semantics, upload ordering).
- `SystemContext` is the cross-cutting injection point for environment-dependent behavior across almost every transport path.

**Risks / sharp edges**
- Security-sensitive defaults and overrides: `*InsecureSkipTLSVerify`, auth-file path overrides, bearer token fields, proxy hooks.
- Digest trust boundary is explicit: multiple APIs return raw bytes without automatic digest enforcement; callers must verify.
- `BlobInfoCache` poisoning risk if untrusted digest pairs are recorded (comment explicitly warns this).
- Interface ordering constraints (`PutBlob`/`TryReusingBlob` before `PutManifest`, signatures after manifest, then `Commit`) are easy to violate.
- Deprecated fields/interfaces remain for compatibility (`BlobInfoCache` interface, `DockerDisableV1Ping`, `OSTreeTmpDirPath`, some encryption notes), increasing maintenance complexity.
- `SystemContext` breadth increases config interaction risk (field precedence, mutually exclusive auth settings, transport-specific meaning).

**Study notes**
- Treat this file as the authoritative semantic contract; transport implementations should be read next with these invariants in mind.
- Focus review on: digest validation paths, manifest conversion fallback (`ManifestTypeRejectedError`), and `SystemContext` precedence/override behavior.
- For behavior debugging, map runtime issues first to `ImageReference` identity/policy methods and `SystemContext` values before transport internals.

