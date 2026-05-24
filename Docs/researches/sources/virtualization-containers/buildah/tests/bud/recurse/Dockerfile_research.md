# Research: sources/virtualization-containers/buildah/tests/bud/recurse/Dockerfile

Source group: `group-027433-d559d7c282e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/recurse/Dockerfile`

**Purpose**
- Minimal test Dockerfile for a `bud` (build-using-Dockerfile) scenario under a `recurse` test path.
- Builds from `scratch` and performs two identical `COPY . .` instructions, likely to exercise copy/recurse behavior and repeated-copy handling.

**Important symbols / configuration**
- `FROM scratch`: no base filesystem; resulting image contents come only from explicit `COPY`.
- `COPY . .` (twice): copies build context root into container root two times in sequence.

**Dependencies**
- Requires a non-empty build context at build time (or at least valid context metadata).
- Depends on Dockerfile parser/build engine semantics for `COPY` from context into image (here, Buildah test harness).

**Integration role**
- Acts as a focused fixture inside Buildah’s test suite (`tests/bud/recurse`), likely validating deterministic behavior when recursive context copy is repeated.

**Risks / edge cases**
- Duplicate `COPY` can mask whether behavior differences come from first or second copy unless assertions are precise.
- With `scratch`, any missing file behavior is surfaced directly (no base image fallback), which is useful but strict.
- If context includes large trees/symlinks/special files, repeated copy may affect timing or layer/cache expectations.

**Study notes**
- Key thing to verify in surrounding test logic: what is asserted after the second `COPY` (content equality, metadata, layer count, or cache behavior).
- Compare this fixture with nearby `recurse` cases to understand which recursion edge (depth, symlink traversal, duplicates, overwrite semantics) is being targeted.

