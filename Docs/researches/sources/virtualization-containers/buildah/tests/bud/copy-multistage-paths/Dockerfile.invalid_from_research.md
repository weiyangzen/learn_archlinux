# Research: sources/virtualization-containers/buildah/tests/bud/copy-multistage-paths/Dockerfile.invalid_from

Source group: `group-027359-4c466c9e84f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/copy-multistage-paths/Dockerfile.absolute`

**Purpose**
- Test fixture for multi-stage `COPY` using an explicit stage name and an absolute destination path.

**Important symbols / configuration**
- `FROM ubuntu as builder`: defines source stage alias `builder`.
- `FROM ubuntu`: final stage target.
- `COPY --from=builder /bin/bash /my/bin/bash`: copies binary from previous stage into a nested absolute path.
- `RUN stat -c "permissions=%a" /my/bin`: inspects permission mode of auto-created parent directory.

**Dependencies**
- `ubuntu` base image (both stages).
- `/bin/bash` must exist in builder image.
- `stat` command availability in runtime image.

**Integration role**
- Part of `buildah/tests/bud/copy-multistage-paths`; likely verifies path creation semantics and permission behavior for absolute destinations in multi-stage copy.

**Risks / edge cases**
- Depends on image contents (`/bin/bash`, `stat`) and distro behavior.
- Permission expectations may be brittle across base image changes.

**Study notes**
- Focus is not bash itself, but destination parent directory creation (`/my/bin`) and resulting mode.


### FILE: `sources/virtualization-containers/buildah/tests/bud/copy-multistage-paths/Dockerfile.invalid_from`

**Purpose**
- Negative/compatibility fixture around `COPY --from` option formatting in multi-stage copy.

**Important symbols / configuration**
- `COPY --from builder /bin/bash /my/bin/bash`: uses spaced form instead of `--from=builder`.
- Same follow-up `stat` check as other fixtures.

**Dependencies**
- Same as above: `ubuntu`, `/bin/bash`, `stat`.

**Integration role**
- Helps validate parser behavior for `COPY --from` syntax variants (whether accepted or rejected, depending on intended Buildah behavior).

**Risks / edge cases**
- Ambiguous intent without surrounding test harness: could be expected-fail or accepted-variant.
- If parser behavior changes, this fixture can flip from regression detector to false alarm.

**Study notes**
- Key research point is grammar handling of `--from` tokenization in Dockerfile frontend.


### FILE: `sources/virtualization-containers/buildah/tests/bud/copy-multistage-paths/Dockerfile.relative`

**Purpose**
- Test fixture for multi-stage `COPY` with a relative destination path (`my/bin/bash`).

**Important symbols / configuration**
- `COPY --from=builder /bin/bash my/bin/bash`: relative destination path.
- `RUN stat -c "permissions=%a" my/bin`: permission check on relative parent dir.

**Dependencies**
- `ubuntu` image, `/bin/bash`, and `stat`.
- Implicit dependency on default working directory context for resolving relative paths.

**Integration role**
- Complements `Dockerfile.absolute` to compare absolute vs relative path handling in `buildah bud` copy logic.

**Risks / edge cases**
- Relative-path resolution can vary if `WORKDIR` is later introduced in similar tests.
- Same image-content brittleness as other fixtures.

**Study notes**
- Useful for understanding whether Buildah normalizes relative paths consistently with Dockerfile semantics.

