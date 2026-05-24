# Research: sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/46af0962ab5afeb5ce6740d4d91652e69206fc991fd5328c1a94d364ad00e457/layer.tar

Source group: `group-032395-521bc1d6e96e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/46af0962ab5afeb5ce6740d4d91652e69206fc991fd5328c1a94d364ad00e457/json`

- **Purpose:** Test fixture representing legacy Docker image JSON metadata for a single layer, used by `tarsum`-related tests in Moby’s remote build context path.
- **Important symbols/configuration:**
  - `id`, `parent`: content-addressed layer lineage.
  - `created`: precise RFC3339Nano timestamp.
  - `container_config.Cmd`: `sed -ri 's/^(%wheel.*)(ALL)$/\1NOPASSWD: \2/' /etc/sudoers` (the build step that produced the layer change).
  - `config.Cmd: null`: runtime config differs from build-time `container_config`.
  - `docker_version: "0.9.1-dev"`, `architecture: "amd64"`, `os: "linux"`, `Size: 3425`.
- **Dependencies:** Coupled to old Docker image JSON schema and to sibling `layer.tar`; tests likely validate checksum/reproducibility across this metadata+tar pair.
- **Integration role:** Provides deterministic historical metadata input so tar-sum/hash logic can be validated against real-world legacy image formats.
- **Risks:** Legacy schema/version fields may not match modern image formats; easy to break fixtures if “cleaned up.” Security-relevant command (`NOPASSWD` sudoers edit) is benign in fixture context but should never be reused as production baseline.
- **Study notes:** The key detail is the separation between `container_config` (build step provenance) and `config` (resulting image config), which many hash/serialization paths treat differently.

### FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/testdata/46af0962ab5afeb5ce6740d4d91652e69206fc991fd5328c1a94d364ad00e457/layer.tar`

- **Purpose:** Raw tar layer fixture paired with the above JSON, used to test tar stream normalization/summing behavior.
- **Important symbols/configuration:**
  - Contains classic `ustar` headers with many NUL-padded regions (important for byte-level determinism).
  - Includes device/symlink-heavy `/dev` entries (`dev/core`, `dev/stdin`, `dev/stdout`, `dev/stderr`, `dev/fd`, `dev/ptmx`) pointing into `/proc`/`pts`.
  - Includes `etc/sudoers` with `%wheel ALL=(ALL) NOPASSWD: ALL`, reflecting the `sed` command from metadata.
  - File modes are preserved in headers (e.g., `0100440` for `etc/sudoers`).
- **Dependencies:** Consumed by tar reader/checksummer code in `remotecontext/internal/tarsum`; depends on stable treatment of tar headers, symlinks, modes, and padding bytes.
- **Integration role:** Exercises edge cases beyond plain files (symlinks, metadata fields, padding), helping ensure checksum logic is stable across realistic layer contents.
- **Risks:** Binary fixture is hard to review manually; accidental re-tar/repack can change header ordering/padding and invalidate expected sums. Symlink/device-like entries can trigger parser corner cases.
- **Study notes:** For research/testing, inspect with tar-aware tools (`tar -tvf`, byte dumps) rather than text editors; fidelity of raw bytes is part of what is being tested.

