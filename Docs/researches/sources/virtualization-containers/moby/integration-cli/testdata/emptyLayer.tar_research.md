# Research: sources/virtualization-containers/moby/integration-cli/testdata/emptyLayer.tar

Source group: `group-032706-e8fa58132141`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration-cli/testdata/emptyLayer.tar`

- **Purpose:** Binary fixture tar used by Moby integration tests to validate Docker image load behavior, especially around legacy image metadata and an effectively empty layer.
- **Format:** Legacy `docker save`-style archive (schema1-era layout) with per-layer directories plus a top-level `repositories` file.
- **Important symbols/configuration:**
- Layer directory `17d1436e...` has `VERSION=1.0`, legacy `json` (`docker_version: 0.4.0`, `architecture: x86_64`), and `layer.tar` containing only `./` (empty filesystem payload).
- Layer directory `9c7cb910...` declares parent `17d1436e...`, `docker_version: 1.2.0`, CentOS maintainer metadata, and an empty `layer.tar` size entry.
- Layer directory `25445a0f...` declares parent `9c7cb910...`, `docker_version: 1.4.1`, and a non-empty `layer.tar` containing `tmp/` and `tmp/foo` with content `foo\n`.
- Top-level `repositories` maps `matthughes/library-centos:6-2015.03.20` to layer `25445a0f...`.
- JSON fields include legacy keys (`id`, `parent`, `parent_id`, `layer_id`, `container_config`, `config`) that tests can rely on for backward-compat parsing.
- **Dependencies:** Depends on tar reader behavior plus Docker/Moby legacy image loader paths that still parse schema1-era archives and parent chains.
- **Integration role:** Serves as deterministic fixture input for integration-cli tests; validates that empty layers do not corrupt graph construction and that tagged image resolution via `repositories` works.
- **Risks:** Highly brittle to byte-level changes (entry order, header metadata, uid/gid/mode, timestamps, null padding). Repacking can silently invalidate expectations in tests that compare digests, history, or layer application semantics.
- **Study notes:** Inspect with `tar -tvf` and `tar -xOf ... <path>/json`; confirm parent chain `17d... -> 9c7... -> 254...` and verify which layer is intentionally empty versus content-bearing.

