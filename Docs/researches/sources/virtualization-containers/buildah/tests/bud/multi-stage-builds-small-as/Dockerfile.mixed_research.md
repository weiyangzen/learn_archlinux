# Research: sources/virtualization-containers/buildah/tests/bud/multi-stage-builds-small-as/Dockerfile.mixed

Source group: `group-027418-c88f78380b5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/multi-stage-builds-small-as/Dockerfile.index`

- **Purpose:** Minimal multi-stage fixture validating `COPY --from=<index>` using numeric stage index (`0`).
- **Important symbols/config:**
  - `FROM scratch` (stage 0)
  - `FROM alpine` (final stage)
  - `COPY --from=0 /Dockerfile.index /Dockerfile.index`
- **Dependencies:** Local build-context file `Dockerfile.index`; container bases `scratch` and `alpine`.
- **Integration role:** Test input for Buildah `bud` multi-stage behavior where source stage is referenced by integer index.
- **Risks:** Requires pulling `alpine` unless cached; depends on correct stage ordering (index `0` must remain first stage).
- **Study notes:** Confirms stage filesystem handoff from `scratch` stage to non-scratch final stage via numeric reference.

## `sources/virtualization-containers/buildah/tests/bud/multi-stage-builds-small-as/Dockerfile.mixed`

- **Purpose:** Fixture validating mixed stage references (`--from=<name>` and `--from=<index>`) in one Dockerfile.
- **Important symbols/config:**
  - Named stages: `as myname`, `as myname2`
  - Unnamed stages at indices `2` and `3` (final)
  - Final stage copies from `myname`, `1`, and `2`
- **Dependencies:** Local files `Dockerfile.name`, `Dockerfile.index`, `Dockerfile.mixed`; `scratch` base only.
- **Integration role:** Exercises parser/resolver correctness for mixed addressing modes across multiple stages.
- **Risks:** Brittle to stage reordering (index refs `1`, `2`); naming collisions or parser edge cases around `as` handling.
- **Study notes:** Good case to compare resolution priority and correctness of symbolic vs positional stage addressing.

## `sources/virtualization-containers/buildah/tests/bud/multi-stage-builds-small-as/Dockerfile.name`

- **Purpose:** Minimal fixture validating named-stage copy (`COPY --from=myname ...`).
- **Important symbols/config:**
  - `FROM alpine as myname`
  - Final `FROM scratch`
  - `COPY --from=myname /Dockerfile.name /Dockerfile.name`
- **Dependencies:** Local build-context file `Dockerfile.name`; `alpine` image for source stage.
- **Integration role:** Baseline named-stage test companion to index/mixed fixtures in the same test directory.
- **Risks:** Network/cache dependency for `alpine`; failure if stage name resolution is case-sensitive/mishandled.
- **Study notes:** Isolates name-based resolution without index fallback, useful for pinpointing regressions in stage-name lookup.

