# Research: sources/virtualization-containers/buildah/tests/bud/from-as/Dockerfile.skip

Source group: `group-027395-05d2110b443b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/from-as/Dockerfile`

- **Purpose**: Minimal regression test for multi-stage `FROM ... AS` aliasing and environment inheritance when a later stage is `FROM base` (named prior stage).
- **Important symbols/config**:
  - `FROM alpine AS base`: defines named stage `base`.
  - `ENV LOCAL=/1`: stage-scoped env variable expected to persist into descendant stage.
  - `RUN find $LOCAL`: behavioral assertion via command success (path resolution + env expansion).
- **Dependencies**:
  - Requires `alpine` base image availability.
  - Uses standard shell utilities (`touch`, `find`) inside image.
  - Depends on Buildah `bud` semantics for stage naming and inheritance.
- **Integration role**:
  - Validates parser/executor correctness for:
    - stage alias resolution (`FROM base`)
    - filesystem layer inheritance (`/1` created in prior stage)
    - env propagation across stage ancestry.
- **Risks / edge cases**:
  - Weak assertion style: `find` success is indirect; no explicit expected output check shown here.
  - Assumes `find` behavior and shell expansion are stable in Alpine environment.
- **Study notes**:
  - This is a “happy path” fixture: one named stage and one consumer stage, no `COPY --from`.
  - Useful as baseline before more complex skip/caching behavior in companion `.skip` test.

## `sources/virtualization-containers/buildah/tests/bud/from-as/Dockerfile.skip`

- **Purpose**: Exercises multi-stage behavior when some stages might be considered skippable; explicitly prevents skipping via cross-stage `COPY --from` references.
- **Important symbols/config**:
  - Stage `0` (`base`) creates `hello`; stage `1` copies `hello` from stage `0`.
  - Stage `1` adds `LOCAL2=/2` and verifies both inherited (`LOCAL`) and new env (`LOCAL2`) paths.
  - Stage `2` copies from stage `1` with comment guards:
    - `# so we don't end up skipping stage: 0`
    - `# so we don't end up skipping stage: 1`
  - `COPY --from=0 hello .` and `COPY --from=1 hello .` create explicit dependency edges.
- **Dependencies**:
  - Same runtime deps as above (`alpine`, shell tools `touch/find/ls`).
  - Relies on Buildah stage-index addressing (`--from=0/1`) in addition to name-based stage use (`FROM base`).
- **Integration role**:
  - Tests build graph pruning/skip optimization logic: referenced producer stages must still execute/materialize artifacts.
  - Verifies env and filesystem inheritance across multiple descendants from same base.
- **Risks / edge cases**:
  - Assertions remain command-success oriented; could miss subtle content/caching regressions.
  - Stage index coupling (`--from=0/1`) is brittle if fixture ordering changes.
- **Study notes**:
  - This fixture is intentionally more complex than the plain Dockerfile to force non-skippable stage execution paths.
  - Good candidate for understanding Buildah’s stage dependency resolution and optimization boundaries.

