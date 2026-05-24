# Research: sources/virtualization-containers/buildah/tests/bud/multi-stage-only-base/Containerfile2

Source group: `group-027419-93dc3e78195a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `Containerfile1`
```Dockerfile
FROM alpine
RUN echo "parent-one" > parent-one
```

- **Purpose**: Defines a minimal base image layer that creates a marker file `parent-one`.
- **Important symbols/configuration**:
  - `FROM alpine`: uses Alpine as the base.
  - `RUN echo ... > parent-one`: creates file at image root (default working directory).
- **Dependencies**:
  - Requires `alpine` image availability.
  - Depends on shell support in image build environment for redirection.
- **Integration role**:
  - Acts as a parent image source (`localhost/parent-one`) for downstream multi-stage test (`Containerfile3`).
- **Risks / edge cases**:
  - Assumes expected default working directory; path is relative.
  - If image is not tagged/published as `localhost/parent-one`, downstream `FROM` will fail.
- **Study notes**:
  - This file is a fixture-style parent image with a deterministic artifact for cross-stage copy validation.

### `Containerfile2`
```Dockerfile
FROM alpine
RUN echo "parent-two" > parent-two
```

- **Purpose**: Defines a second minimal base image layer with marker file `parent-two`.
- **Important symbols/configuration**:
  - `FROM alpine`.
  - `RUN echo ... > parent-two`.
- **Dependencies**:
  - Same as `Containerfile1` (`alpine`, shell redirection behavior).
- **Integration role**:
  - Intended to be built/tagged as `localhost/parent-two`, then used as final base in `Containerfile3`.
- **Risks / edge cases**:
  - Downstream resolution depends on local image naming consistency.
  - Relative file placement can be sensitive if build defaults differ.
- **Study notes**:
  - Paired with `Containerfile1` to provide two distinct parent sources for a multi-stage selection test.

### `Containerfile3`
```Dockerfile
FROM localhost/parent-one as p1
FROM localhost/parent-two
COPY --from=p1 parent-one .
```

- **Purpose**: Tests multi-stage behavior where the final image is based on one parent (`parent-two`) but copies an artifact from another (`parent-one`).
- **Important symbols/configuration**:
  - Stage alias: `as p1`.
  - Second `FROM` resets build stage to `localhost/parent-two`.
  - `COPY --from=p1 parent-one .` imports file from first stage into final stage.
- **Dependencies**:
  - Requires prebuilt/local images `localhost/parent-one` and `localhost/parent-two`.
  - Requires multi-stage `COPY --from` support in the builder.
- **Integration role**:
  - Core test fixture for “multi-stage-only-base” scenario: validates cross-stage file transfer independent of final base lineage.
- **Risks / edge cases**:
  - Fails if either local parent image is missing.
  - Copy path depends on file location in source stage root.
  - Alias/name mismatches would break stage reference.
- **Study notes**:
  - Expected final image should include both `parent-two` (from base image layers) and copied `parent-one` file, demonstrating correct stage isolation and artifact import.

