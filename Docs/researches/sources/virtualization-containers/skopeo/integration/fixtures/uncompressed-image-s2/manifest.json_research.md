# Research: sources/virtualization-containers/skopeo/integration/fixtures/uncompressed-image-s2/manifest.json

Source group: `group-037222-ea5721bc51dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/integration/fixtures/uncompressed-image-s2/160d823fdc48e62f97ba62df31e55424f8f5eb6b679c865eec6e59adfe304710`
- **Purpose:** Layer blob fixture content for a tiny Linux rootfs diff; appears to be a raw tar stream (not visibly gzip-compressed) containing a single `issue` file.
- **Important symbols/configuration:** Tar header shows `ustar`; entry name `issue`; payload contains `\S` / `Kernel \r on an \m (\l)` (classic `/etc/issue` template text).
- **Dependencies:** Coupled by SHA256 digest to config `rootfs.diff_ids[0]` and manifest layer `digest`.
- **Integration role:** Used by Skopeo integration tests for schema2 image handling with minimal deterministic layer content.
- **Risks:** Potential intentional media-type/content mismatch with manifest (`...diff.tar.gzip` vs apparently uncompressed tar) can expose strict-vs-lenient parser behavior differences.
- **Study notes:** File size in manifest is `2048` bytes (exact tar block multiple), consistent with tiny single-file tar fixture design.

### `sources/virtualization-containers/skopeo/integration/fixtures/uncompressed-image-s2/86ce150e65c72b30f885c261449d18b7c6832596916e7f654e08377b5a67b4ff`
- **Purpose:** Docker image config JSON blob referenced by the manifest.
- **Important symbols/configuration:** `architecture=amd64`, `os=linux`, `docker_version=1.10.3`, one history entry (`ADD ... in /`), and `rootfs.diff_ids` containing the layer digest `sha256:160d...4710`.
- **Dependencies:** Must match manifest config digest and declared size (`1272`); semantically tied to the layer blob via `diff_ids`.
- **Integration role:** Provides metadata Skopeo reads during inspect/copy and validates against manifest/layer digests.
- **Risks:** Legacy-style fields (`container`, `container_config`, old docker version) may behave differently in tooling expecting newer normalized config conventions.
- **Study notes:** Good fixture for testing backward compatibility and digest-chain correctness across old Docker-produced metadata.

### `sources/virtualization-containers/skopeo/integration/fixtures/uncompressed-image-s2/manifest.json`
- **Purpose:** Docker distribution schema2 manifest tying config and layer together for this fixture image.
- **Important symbols/configuration:** `schemaVersion: 2`; manifest media type `application/vnd.docker.distribution.manifest.v2+json`; config digest points to `86ce...b4ff`; single layer digest points to `160d...4710`.
- **Dependencies:** Digest and size fields must exactly match on-disk blobs; consumers resolve these references to load config/layer.
- **Integration role:** Entry point object for registry/image transport tests in Skopeo integration.
- **Risks:** Declared layer media type is gzip while fixture naming/content suggest uncompressed layer; this is likely intentional but can trigger failures in strict media-type validation paths.
- **Study notes:** This fixture is useful for testing robustness around schema2 manifests with edge-case blob encoding assumptions.

