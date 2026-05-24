# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/multistage/copyback/Dockerfile

Source group: `group-027571-ee65e32b5eab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/multistage/copyback/Dockerfile`

**Purpose**
- Conformance test for multistage `RUN --mount=type=bind,from=...` behavior, specifically whether writes made through a writable bind mount to another stage (“copyback”) are visible later.

**Important symbols / configuration**
- Stages:
  - `base`: creates `/1.txt` with timestamp copied from `/etc/os-release`.
  - `interloper`: mounts `base` root at `/base` with `rw`, then creates `/base/2.txt` (timestamp copied from `/etc/os-release`).
  - final stage `FROM interloper`: mounts `base` again at `/base` (no explicit `rw`), copies `/base/*.txt` into `/base2/`, sets `/base2` timestamp, and lists contents.
- Key directives:
  - `RUN --mount=type=bind,from=base,source=/,destination=/base[,rw]`
  - `touch -r ...` used to normalize/anchor mtimes.
  - `cp -a /base/*.txt /base2/` preserves metadata for verification-like behavior.

**Dependencies**
- Base image: `mirror.gcr.io/alpine`.
- Requires Dockerfile frontend/runtime support for `RUN --mount` bind mounts between stages.
- Assumes `/etc/os-release` exists in Alpine (for `touch -r`).

**Integration role**
- Lives under Buildah conformance test data for multistage/copyback.
- Acts as a minimal repro-style fixture validating cross-stage filesystem mutation semantics and visibility across subsequent mounts.

**Risks / edge cases**
- External image mirror availability can affect test reliability.
- Semantics of writable bind mounts and copyback can differ across builders/versions.
- If mount defaults (`rw` omitted) differ by implementation, behavior could vary.
- Assertions likely rely on `ls -la` output stability (format/order can vary slightly across environments).

**Study notes**
- The critical check is whether `2.txt` created via writable mount in `interloper` is later visible when `base` is remounted.
- This fixture is intentionally small and metadata-aware (`touch -r`, `cp -a`) to expose subtle filesystem behavior differences.

