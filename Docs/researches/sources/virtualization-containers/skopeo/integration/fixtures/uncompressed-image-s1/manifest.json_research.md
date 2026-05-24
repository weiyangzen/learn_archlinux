# Research: sources/virtualization-containers/skopeo/integration/fixtures/uncompressed-image-s1/manifest.json

Source group: `group-037221-17f7f9fa18ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/integration/fixtures/uncompressed-image-s1/160d823fdc48e62f97ba62df31e55424f8f5eb6b679c865eec6e59adfe304710`

- **Purpose**
  - This is the layer blob fixture for the image; filename matches the digest in `manifest.json` (`sha256:160d...4710`).
  - Content is an uncompressed tar archive (`ustar` header visible), used to test handling of uncompressed schema1 layers.

- **Important symbols / configuration**
  - Tar entry name appears to be `issue` (likely `/etc/issue` in layer root).
  - Payload text in entry: `Kernel \r on an \m (\l)` plus newline.
  - Header metadata (mode/uid/gid/size/timestamp) is embedded and contributes to digest stability.

- **Dependencies**
  - Depends on any test path that reads layer blobs by digest from `fsLayers`.
  - Implicitly depends on tar parsing and digest verification behavior in the integration path.

- **Integration role**
  - Serves as deterministic rootfs content for one-layer image fixtures.
  - Cross-linked by `manifest.json` `fsLayers[0].blobSum`.

- **Risks**
  - Binary-like tar fixture is opaque in code review; accidental edits are easy to miss.
  - Any byte-level change (metadata or newline) invalidates the digest linkage.
  - Path semantics (`issue` vs `/etc/issue`) are subtle and can affect unpack expectations.

- **Study notes**
  - Verify with `tar -tvf` and `tar -xOf` to confirm exact archive structure/content.
  - Recompute SHA256 after any regeneration and update manifest references atomically.

---

### FILE: `sources/virtualization-containers/skopeo/integration/fixtures/uncompressed-image-s1/manifest.json`

- **Purpose**
  - Docker schema1 manifest fixture for a minimal, non-empty image (`name/tag: nonempty`), signed and tied to a single uncompressed layer blob.

- **Important symbols / configuration**
  - `schemaVersion: 1` (legacy Docker manifest format).
  - `architecture: amd64`, `os: linux` (inside `v1Compatibility` JSON).
  - `fsLayers[0].blobSum` points to the local blob file above.
  - `history[0].v1Compatibility` is JSON serialized as a string; includes Docker 1.10.3-era metadata and `ADD ... in /` command history.
  - `signatures[0]` includes JWK (`P-256` EC key), `alg: ES256`, signature, and base64url `protected` metadata.

- **Dependencies**
  - Used by code paths that parse schema1 manifests, decode `v1Compatibility`, map layer digests, and optionally verify signatures.
  - Coupled to the exact layer blob digest and signature payload.

- **Integration role**
  - Provides canonical legacy-manifest test input for integration coverage of old image formats and signed schema1 data.
  - Validates compatibility behavior where modern tooling still needs schema1 handling.

- **Risks**
  - Schema1 is deprecated; behavior can drift as libraries prioritize OCI/schema2.
  - Double-encoded history JSON is error-prone for parsers and test maintenance.
  - Signature material is static test data; crypto-policy changes may affect verification expectations.

- **Study notes**
  - Decode `history[].v1Compatibility` and `signatures[].protected` during debugging to inspect embedded fields.
  - Keep `manifest.json` and blob file synchronized; digest/signature mismatches are a common failure mode.

