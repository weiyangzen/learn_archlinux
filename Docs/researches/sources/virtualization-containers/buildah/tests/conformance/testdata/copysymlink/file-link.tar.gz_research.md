# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/copysymlink/file-link.tar.gz

Source group: `group-027518-190f8caa388e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/conformance/testdata/copysymlink/Dockerfile`

**Purpose**
- Minimal fixture Dockerfile for a conformance case around `COPY` behavior when the copied filename suggests a symlink-related scenario (`file-link.tar.gz`).

**Important symbols / configuration**
- `FROM quay.io/libpod/centos:7`: fixed base image used in test fixtures.
- `COPY file-link.tar.gz /`: copies test artifact from build context to container root.

**Dependencies**
- Depends on presence of `file-link.tar.gz` in the same testdata directory.
- Depends on the `quay.io/libpod/centos:7` image being available to the test runtime.

**Integration role**
- Likely used as the “direct copy” baseline in conformance tests for copy/symlink semantics.

**Risks / edge cases**
- External image tag (`centos:7`) may change availability over time.
- Filename implies gzip tar, but fixture content shown is plain text; test logic must rely on path/name semantics, not archive parsing.

**Study notes**
- This file isolates one operation (`COPY`) to reduce confounders when comparing against multi-stage/symlink cases.


## `sources/virtualization-containers/buildah/tests/conformance/testdata/copysymlink/Dockerfile2`

**Purpose**
- Multi-stage fixture to test copying a symlink across stages via `COPY --from=0`.

**Important symbols / configuration**
- Stage 0:
  - `COPY file.tar.gz /`
  - `RUN ln -s file.tar.gz file-link.tar.gz`
  - `RUN ls -l /file-link.tar.gz` (observability/assertion aid)
- Stage 1:
  - fresh `FROM quay.io/libpod/centos:7`
  - `COPY --from=0 /file-link.tar.gz /`
  - `RUN ls -l /file-link.tar.gz` (checks resulting object in final stage)

**Dependencies**
- Depends on `file.tar.gz` fixture and base image.
- Relies on shell utilities in image (`ln`, `ls`) for symlink creation and inspection.

**Integration role**
- Acts as the symlink transfer scenario complementary to the simpler Dockerfile, enabling conformance checks for stage-to-stage copy fidelity.

**Risks / edge cases**
- Behavior may differ if builder dereferences symlinks versus preserving link objects; this fixture is targeted at detecting that.
- `ls -l` output format can vary slightly by distro/tooling; robust tests should avoid brittle parsing.

**Study notes**
- Core signal is the `COPY --from` of a symlink path, not archive handling.


## `sources/virtualization-containers/buildah/tests/conformance/testdata/copysymlink/file-link.tar.gz`

**Purpose**
- Build-context artifact referenced directly by `Dockerfile`.

**Important symbols / configuration**
- File content shown: `hello, world`.

**Dependencies**
- Consumed by `COPY file-link.tar.gz /`.

**Integration role**
- Provides a deterministic payload for direct-copy test path named like a symlink target.

**Risks / edge cases**
- Extension `.tar.gz` may mislead readers; content shown is plain text in this snapshot.

**Study notes**
- Naming appears intentional for copy/symlink test semantics rather than compression semantics.


## `sources/virtualization-containers/buildah/tests/conformance/testdata/copysymlink/file.tar.gz`

**Purpose**
- Source artifact for symlink creation in `Dockerfile2` stage 0.

**Important symbols / configuration**
- File content shown: `hello, world`.

**Dependencies**
- Used by `COPY file.tar.gz /`, then linked via `ln -s file.tar.gz file-link.tar.gz`.

**Integration role**
- Serves as the symlink target whose link is later copied from an earlier stage.

**Risks / edge cases**
- Same extension/content mismatch caveat as above; test intent should not assume valid gzip tar structure unless validated elsewhere.

**Study notes**
- Keeps content simple so conformance focus stays on filesystem object type/`COPY` behavior.

