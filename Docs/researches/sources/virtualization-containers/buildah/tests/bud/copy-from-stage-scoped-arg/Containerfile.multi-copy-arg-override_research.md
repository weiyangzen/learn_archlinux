# Research: sources/virtualization-containers/buildah/tests/bud/copy-from-stage-scoped-arg/Containerfile.multi-copy-arg-override

Source group: `group-027356-0e8ae3ce764e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/copy-from-stage-scoped-arg/Containerfile`

**Purpose**
- Test fixture for `buildah bud` behavior where `COPY --from` references a stage name via an `ARG` defined in the consuming (final) stage.
- Verifies that `ARG VARIANT="staging"` resolves to an existing prior stage alias at copy time.

**Important symbols / configuration**
- Stage aliases: `build`, `dev`, `staging`.
- Mutation marker: `/variant` file accumulates lines to distinguish stage lineage.
- Key instruction: `COPY --from="${VARIANT}" /variant /variant`.
- Scoped arg: `ARG VARIANT="staging"` is declared only in the final stage.

**Dependencies**
- Base image: `docker.io/library/busybox:latest` (used for both build stages and final stage).
- Dockerfile/Containerfile multi-stage semantics and variable expansion support in `--from`.

**Integration role**
- Serves as a regression/behavior test input in Buildah’s `tests/bud` suite for stage selection via arg interpolation.
- Likely paired with expected output/assertion logic elsewhere in the test harness.

**Risks**
- Uses `busybox:latest`, which is mutable and can introduce non-determinism across time.
- If parser/evaluator handling of `ARG` expansion in `--from` changes, this fixture will expose breakage.

**Study notes**
- `ARG` is not global here; it is redeclared in the final stage and still controls `COPY --from`.
- Stage chain content:
  - `build`: `build`
  - `dev`: `build` + `build:dev`
  - `staging`: `build` + `build:staging`


### FILE: `sources/virtualization-containers/buildah/tests/bud/copy-from-stage-scoped-arg/Containerfile.multi-copy-arg-override`

**Purpose**
- Test fixture for repeated `COPY --from="${VARIANT}"` with mid-stage `ARG` redefinition.
- Verifies that later `ARG VARIANT="dev"` overrides prior value for subsequent instructions in the same stage.

**Important symbols / configuration**
- Stage aliases: `build`, `dev`, `staging`.
- First copy path:
  - `ARG VARIANT="staging"`
  - `COPY --from="${VARIANT}" /variant /variant_first`
- Override + second copy:
  - `ARG VARIANT="dev"`
  - `COPY --from="${VARIANT}" /variant /variant_second`
- Uses `>` then `>>` to create deterministic content layering in `/variant`.

**Dependencies**
- Same runtime dependency on `docker.io/library/busybox:latest`.
- Depends on correct instruction-order evaluation of `ARG` and variable interpolation in `COPY --from`.

**Integration role**
- Validates Buildah’s handling of sequential arg overrides within one stage when selecting multi-stage copy source.
- Useful for catching scope/order regressions in Dockerfile frontend compatibility.

**Risks**
- Mutable `latest` tag can affect reproducibility.
- Subtle parser differences (e.g., when `ARG` value is bound) could cause false positives/negatives if implementation diverges from expected semantics.

**Study notes**
- Demonstrates per-instruction resolution: first `COPY` should target `staging`, second should target `dev`.
- Good minimal repro for “arg override affects subsequent `COPY --from` only,” not retroactive behavior.

