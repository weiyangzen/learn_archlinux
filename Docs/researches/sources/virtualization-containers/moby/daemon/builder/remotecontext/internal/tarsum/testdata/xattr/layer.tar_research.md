# Research: sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/xattr/layer.tar

Source group: `group-032398-5d7560830edb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/xattr/json`

- **Purpose**: Docker image metadata fixture for an xattr-focused `tarsum` test case; documents how the test layer was produced.
- **Important symbols/config**:
  - `Cmd` in `container_config`: `setcap 'cap_setgid,cap_setuid+ep' ./file && getcap ./file` indicates capability xattr was intentionally applied and verified.
  - `docker_version`: `0.11.1-dev` and old image fields (`id`, `parent`, `container`, `Size`) reflect legacy Docker image JSON format.
  - `os: linux`, `architecture: amd64` constrain expected platform semantics.
- **Dependencies**:
  - Linux file capabilities (`security.capability` xattr model).
  - `setcap`/`getcap` tooling in the originating environment.
- **Integration role**:
  - Works as provenance/context for the paired `layer.tar` fixture; helps explain why that tar should contain capability xattr metadata.
- **Risks**:
  - Legacy schema may confuse readers expecting modern OCI/Docker image JSON.
  - Reproducibility depends on Linux capability behavior and tool versions.
- **Study notes**:
  - Treat this as test fixture metadata, not runtime daemon config.
  - Cross-check `Cmd` intent against tar PAX xattr records in the layer fixture.

---

### `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/xattr/layer.tar`

- **Purpose**: Binary tar fixture containing a file entry plus xattr metadata, used to validate `tarsum` behavior with extended attributes.
- **Important symbols/config**:
  - PAX header entry includes `SCHILY.xattr.security.capability=...`, the key signal that capability xattr is encoded in the archive.
  - Contains `PaxHeaders.../file` and `file` entries, showing xattr is carried via PAX extended headers rather than plain ustar fields.
- **Dependencies**:
  - Tar reader/writer support for PAX extended headers.
  - Schily/GNU-style xattr encoding conventions (`SCHILY.xattr.*` namespace).
  - Linux capability xattr semantics for meaningful interpretation.
- **Integration role**:
  - Primary payload fixture for xattr checksum/parsing tests under `remotecontext/internal/tarsum`.
  - Expected to be consumed alongside the JSON fixture in the same `xattr` testdata directory.
- **Risks**:
  - Binary fixture is opaque in code review and easy to accidentally regenerate differently.
  - Tar normalization differences (header ordering, padding, PAX formatting) can cause brittle checksum-sensitive tests.
  - Platform/toolchain differences may alter xattr encoding compatibility.
- **Study notes**:
  - When debugging failures, inspect tar headers (`tar --xattrs --xattrs-include='*' -tvf` or hex dump) to confirm `SCHILY.xattr.security.capability` presence.
  - Distinguish file content hashing from metadata hashing; this fixture is mainly about metadata path correctness.

