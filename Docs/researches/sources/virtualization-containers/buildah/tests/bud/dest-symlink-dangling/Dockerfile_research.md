# Research: sources/virtualization-containers/buildah/tests/bud/dest-symlink-dangling/Dockerfile

Source group: `group-027369-3d7b4f5ade32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/dest-symlink-dangling/Dockerfile`

**Purpose**
- Regression-style test for `buildah bud`/Dockerfile `COPY` behavior when destination is a **dangling symlink**.
- Verifies that copying to `/src/` (where `/src -> /symlink`, and `/symlink` was deleted) still results in a real file at the symlink target path.

**Important symbols / configuration**
- `FROM ubuntu`: base image for predictable shell/coreutils behavior.
- `RUN mkdir /symlink`: creates original symlink target directory.
- `RUN ln -s /symlink /src && rm -rf /symlink`: creates a dangling link (`/src`) by deleting its target.
- `COPY Dockerfile /src/`: key operation under test.
- `RUN test -s /symlink/Dockerfile`: asserts copied file exists and is non-empty at target path.

**Dependencies**
- Dockerfile frontend semantics for `COPY`.
- POSIX-like shell tools in Ubuntu image: `mkdir`, `ln`, `rm`, `test`.
- Build system/test harness that executes this Dockerfile (Buildah test suite layout indicates `bud` tests).

**Integration role**
- Lives under `tests/bud`, so it is a focused fixture validating image-build filesystem/path resolution edge cases.
- Helps catch regressions in path handling, especially symlink-follow behavior during `COPY`.

**Risks / edge concerns**
- Behavior can differ across engines if symlink resolution rules are interpreted differently.
- Security-sensitive area: symlink handling in build contexts can become path traversal/sandbox-escape risk if mishandled.
- Assumes target path recreation/following semantics; if spec/implementation changes, test may become brittle.

**Study notes**
- Compare this with adjacent symlink tests (non-dangling, nested, absolute/relative links) to map expected matrix.
- Check whether expected behavior is explicitly documented in Buildah vs Docker compatibility notes.
- Confirm whether `COPY` creates missing target dirs when reached through a dangling symlink, or if this is Buildah-specific compatibility behavior.

