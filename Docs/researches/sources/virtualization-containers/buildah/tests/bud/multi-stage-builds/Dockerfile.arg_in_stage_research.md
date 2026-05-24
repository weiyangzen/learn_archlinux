# Research: sources/virtualization-containers/buildah/tests/bud/multi-stage-builds/Dockerfile.arg_in_stage

Source group: `group-027417-57ca34768e3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Dockerfile.arg`
- **Purpose:** Validates `ARG` scope across multi-stage builds.
- **Important symbols/config:** `ARG SECRET` declared in stage 1; stage 2 references `$SECRET` without re-declaration.
- **Dependencies:** `alpine` base image; shell variable expansion in `RUN`.
- **Integration role:** Test fixture for Buildah `bud` behavior vs Docker semantics on ARG visibility between stages.
- **Risks:** If implementation leaks ARG globally, stage 2 may incorrectly see `SECRET`; if too strict, expected stage-local behavior could break compatibility.
- **Study notes:** Compare outcomes of `RUN echo $SECRET` vs `RUN echo "$SECRET" > test_file` to verify empty/non-empty expansion behavior and quoting effects.

## `Dockerfile.arg_in_copy`
- **Purpose:** Tests use of top-level ARG interpolation inside `COPY --from=...`.
- **Important symbols/config:** `ARG my_env=a`; stage alias `stage_a`; `COPY --from=stage_${my_env}`.
- **Dependencies:** `alpine`; parser support for variable substitution in stage selectors.
- **Integration role:** Exercises dynamic stage-name resolution during copy source selection.
- **Risks:** Parser may not expand ARG in `--from`; default ARG value handling may differ if build arg is overridden.
- **Study notes:** Key check is whether `stage_${my_env}` resolves to `stage_a` reliably at parse/build time.

## `Dockerfile.arg_in_stage`
- **Purpose:** Tests ARG expansion directly in `FROM` stage reference.
- **Important symbols/config:** Global `ARG my_env=a`; `FROM stage_${my_env} as stage_b`.
- **Dependencies:** `alpine`; stage aliasing; `FROM` interpolation logic.
- **Integration role:** Validates multi-stage graph construction when a stage base is selected via ARG.
- **Risks:** Early parse order bugs (ARG not available when resolving `FROM`), or incorrect stage dependency graph.
- **Study notes:** Confirms whether stage alias substitution is supported in `FROM`, not just in shell commands.

## `Dockerfile.extended`
- **Purpose:** Broader multi-stage inheritance test using metadata-heavy base stage.
- **Important symbols/config:** `AS builder`; repeated `ENV BUILD_LOGLEVEL`; `ENTRYPOINT`; `LABEL`; downstream `FROM builder` stages with `RUN`.
- **Dependencies:** `busybox:latest`; instruction inheritance rules across stages.
- **Integration role:** Checks that descendant stages from prior stage preserve filesystem + config metadata correctly.
- **Risks:** Metadata propagation mismatches (`ENTRYPOINT`, `ENV`, labels), especially when rebasing from non-final stage.
- **Study notes:** Useful for distinguishing filesystem effects (`touch`) from image config inheritance semantics.

## `Dockerfile.index`
- **Purpose:** Tests numeric stage index addressing in `COPY --from=0`.
- **Important symbols/config:** Stage 0 from `scratch`; second stage from `alpine`; index-based copy.
- **Dependencies:** `scratch`, `alpine`; stage index bookkeeping.
- **Integration role:** Ensures numeric source-stage references work, not only named aliases.
- **Risks:** Off-by-one indexing or parser differences between named and numeric stage resolution.
- **Study notes:** Minimal fixture isolates index resolution behavior.

## `Dockerfile.mixed`
- **Purpose:** Tests mixed source-stage addressing (named + numeric) across multiple `scratch` stages.
- **Important symbols/config:** Aliases `myname`, `myname2`; final stage uses `--from=myname`, `--from=1`, `--from=2`.
- **Dependencies:** `scratch`; stable stage ordering and alias map.
- **Integration role:** Validates resolver consistency when both reference styles coexist in one Dockerfile.
- **Risks:** Ambiguity/ordering bugs in stage table; regressions when mixing alias and index lookups.
- **Study notes:** Good stress case for stage resolution matrix and copy source correctness.

## `Dockerfile.name`
- **Purpose:** Tests named-stage copy flow in a simple two-stage pattern.
- **Important symbols/config:** `FROM alpine AS myname`; `COPY --from=myname ...`.
- **Dependencies:** `alpine`, `scratch`; named alias lookup.
- **Integration role:** Baseline fixture for alias-based multi-stage copy behavior.
- **Risks:** Alias resolution failures or incorrect artifact path handling between stages.
- **Study notes:** Canonical minimal named-stage test; useful control case against more complex fixtures.

## `Dockerfile.rebase`
- **Purpose:** Tests reusing a named stage (`myname`) as base for multiple subsequent stages.
- **Important symbols/config:** `FROM myname` appears twice with different `RUN` commands (`pwd`, `id`).
- **Dependencies:** `alpine`; stage reuse/rebase semantics.
- **Integration role:** Ensures repeated derivation from same intermediate stage works and stays isolated per child stage.
- **Risks:** Cache/state contamination between child stages or incorrect parent snapshot reuse.
- **Study notes:** Helps verify stage DAG branching from a single parent node.

## `Dockerfile.reused`
- **Purpose:** Tests stage alias reuse where final stage is created from `base` without additional `RUN`.
- **Important symbols/config:** `FROM busybox as base`; intermediate `FROM base RUN pwd`; final `FROM base`.
- **Dependencies:** `busybox`; stage alias reuse and final target selection.
- **Integration role:** Checks that a base alias can be referenced multiple times and still produce a valid final image.
- **Risks:** Builder may accidentally select prior child stage state instead of raw `base` when reused.
- **Study notes:** Distinguishes “reuse base” from “chain from previous stage”.

## `Dockerfile.reused2`
- **Purpose:** Similar to `reused`, but every derived stage executes `RUN pwd` to deepen reuse checks.
- **Important symbols/config:** Three `FROM base`-lineage stages; final stage includes command.
- **Dependencies:** `busybox`; layer creation across repeated derivations.
- **Integration role:** Verifies deterministic behavior when same alias is used repeatedly with additional filesystem layers.
- **Risks:** Layer/caching mix-ups between sibling stages; incorrect final stage content due to stage pointer confusion.
- **Study notes:** Stronger variant of reuse test because each branch mutates state, exposing stage-isolation bugs.

