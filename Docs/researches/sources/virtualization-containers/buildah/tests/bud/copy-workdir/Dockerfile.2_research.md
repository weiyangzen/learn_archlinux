# Research: sources/virtualization-containers/buildah/tests/bud/copy-workdir/Dockerfile.2

Source group: `group-027366-75a30edc38b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/copy-workdir/Dockerfile`

- **Purpose**: Minimal test case for `COPY` behavior relative to `WORKDIR` when mixing absolute destinations (`/` and `/subdir`) on a `scratch` base.
- **Important symbols/config**: `FROM scratch`, `WORKDIR /subdir`, `COPY file1.txt /`, `COPY file2.txt /subdir`.
- **Dependencies**: Build context must include `file1.txt` and `file2.txt`; builder must support `scratch` and filesystem creation for target paths.
- **Integration role**: Likely validates `buildah bud` path resolution and copy semantics when `WORKDIR` is set but `COPY` uses absolute paths.
- **Risks**: Ambiguity around whether `/subdir` pre-exists vs. is created by `WORKDIR`; behavior differences across builders could cause portability test failures.
- **Study notes**: This file isolates copy-target logic without package/runtime noise, making it useful for regression checks in path-handling code.

## `sources/virtualization-containers/buildah/tests/bud/copy-workdir/Dockerfile.2`

- **Purpose**: Runtime-visible variant that checks copied content presence under a `WORKDIR` path and emits directory listing.
- **Important symbols/config**: `FROM alpine`, `WORKDIR /subdir`, `COPY file1.txt /subdir`, `RUN ls`.
- **Dependencies**: Requires `alpine` image availability; build context must include `file1.txt`; shell/`ls` provided by Alpine.
- **Integration role**: Complements the `scratch` case by adding an executable layer (`RUN ls`) to verify filesystem state during build.
- **Risks**: `RUN ls` only lists current directory and may not fail if expectations are weakly asserted by outer harness; network/image pull variability for `alpine`.
- **Study notes**: Good for checking not only copy placement but also effective current working directory at `RUN` time.

## `sources/virtualization-containers/buildah/tests/bud/copy-workdir/file1.txt`

- **Purpose**: Static fixture payload for `COPY` instructions.
- **Important symbols/config**: Literal content `file1`.
- **Dependencies**: Referenced by both Dockerfiles.
- **Integration role**: Sentinel file used to verify source-to-destination mapping during image build.
- **Risks**: Very small content; cannot detect truncation/encoding edge cases.
- **Study notes**: Keep unchanged for deterministic assertions across tests.

## `sources/virtualization-containers/buildah/tests/bud/copy-workdir/file2.txt`

- **Purpose**: Second fixture payload to distinguish multiple `COPY` operations and destinations.
- **Important symbols/config**: Literal content `file2`.
- **Dependencies**: Referenced by `Dockerfile` (first variant) only.
- **Integration role**: Enables assertions that separate files land in separate absolute targets (`/` vs `/subdir`).
- **Risks**: Same minimal-content limitation as `file1.txt`.
- **Study notes**: Useful for detecting destination mix-ups when `WORKDIR` is present.

