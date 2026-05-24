### CHUNK: `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/x509/root_darwin_armx.go` (partial)

**Purpose**
- Generated Go source that embeds a PEM bundle of root CAs for Darwin ARM targets and exposes `loadSystemRoots()` to build a `*CertPool` from that bundle.
- Acts as a platform-specific trust-store implementation in vendored `certificate-transparency-go/x509`.

**Important symbols / configuration**
- Build tags:
  - `//go:build cgo && darwin && (arm || arm64 || ios)`
  - Legacy `+build` lines mirror the same constraints.
- `func loadSystemRoots() (*CertPool, error)`:
  - Creates pool via `NewCertPool()`.
  - Loads embedded roots via `p.AppendCertsFromPEM([]byte(systemRootsPEM))`.
  - Returns `(p, nil)`.
- `const systemRootsPEM = \`...\``:
  - Very large static concatenation of PEM root certificates (many global roots, legacy and modern).

**Dependencies**
- Internal package APIs: `CertPool`, `NewCertPool`, `AppendCertsFromPEM`.
- No runtime OS keychain call in this chunk; trust anchors are compile-time embedded data.

**Integration role**
- One of the OS/arch-specific root-loading files selected by Go build tags.
- Used when this vendored x509 path resolves system roots for Darwin ARM/ARM64/iOS builds under `cgo`.

**Risks / maintenance concerns**
- Staleness risk: embedded roots are a snapshot at generation time (`DO NOT EDIT` generated file), so trust set can drift from current platform policy.
- Silent partial-load risk: return value of `AppendCertsFromPEM` is ignored, so malformed/unsupported PEM entries would not raise an error here.
- Binary size and startup memory overhead from large embedded cert blob.
- Legacy/expired roots may remain present in static bundles unless generator input is refreshed.

**Study notes**
- To fully understand provenance and refresh workflow, inspect the referenced generator (`root_darwin_arm_gen`) and sibling root files for other platforms.
- Compare this vendored loader with Go stdlib `crypto/x509` behavior in the same build context to see whether this is a forked trust-loading path or direct parity.

