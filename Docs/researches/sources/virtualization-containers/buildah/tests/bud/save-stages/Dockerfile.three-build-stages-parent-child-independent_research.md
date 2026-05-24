# Research: sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.three-build-stages-parent-child-independent

Source group: `group-027437-6057c854fb4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.arg-build-stages-and-chained-build-stages`
- **Purpose:** Exercises `ARG`-driven stage/image names plus chained stage inheritance, then `COPY --from=` into final stage.
- **Important symbols/config:** `ARG PULLSPEC`, `ARG FIRST_STAGE`, `ARG SECOND_STAGE`; `FROM ${PULLSPEC} AS ${FIRST_STAGE}`; `FROM ${FIRST_STAGE} AS ${SECOND_STAGE}`; final `COPY --from=second-stage`.
- **Dependencies:** Build arg substitution support in `FROM`; stage alias resolution; `alpine` base; shell redirection in `RUN`.
- **Integration role:** Validates save-stages behavior when stage names are parameterized and later chained.
- **Risks:** Final `COPY --from=second-stage` is a literal alias; if `SECOND_STAGE` arg changes from default, this Dockerfile becomes inconsistent.
- **Study notes:** Good edge case for parser/evaluator ordering: args must be available before `FROM` expansion and stage graph construction.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.chained-three-build-stages`
- **Purpose:** Tests three-level chained ancestry (`base -> stage1 -> stage2`) with final artifact copied from deepest stage.
- **Important symbols/config:** Stage aliases `base`, `stage1`, `stage2`; append pattern `>> /output.txt`.
- **Dependencies:** Internal stage reuse (`FROM base`, `FROM stage1`), final `COPY --from=stage2`.
- **Integration role:** Covers transitive stage lineage handling in save-stages workflows.
- **Risks:** If stage state propagation is wrong, output ordering/content breaks (`base`, `stage1`, `stage2` expected).
- **Study notes:** Useful for verifying that each chained stage inherits filesystem from prior stage, not from original base image.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.chained-two-build-stages`
- **Purpose:** Minimal parent/child chain before final copy.
- **Important symbols/config:** Aliases `parent-stage`, `child-stage`; overwrite then append to `/output.txt`.
- **Dependencies:** Stage alias reference in `FROM parent-stage` and `COPY --from=child-stage`.
- **Integration role:** Baseline chained-stage scenario for save-stages tests.
- **Risks:** Alias resolution bugs or incorrect stage save selection could omit `child-stage` result.
- **Study notes:** Simpler than three-stage version; good control case for debugging chained failures.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.chained-two-build-stages-no-aliases`
- **Purpose:** Verifies stage-index addressing (`FROM 0`, `COPY --from=1`) instead of aliases.
- **Important symbols/config:** Numeric stage references `0` and `1`.
- **Dependencies:** Parser/runtime support for positional stage references; `alpine` image.
- **Integration role:** Ensures save-stages logic handles unnamed intermediate stages.
- **Risks:** Off-by-one or ambiguity in stage numbering can break copy source selection.
- **Study notes:** Important compatibility path with Dockerfile syntax that avoids `AS <name>`.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.empty-intermediate-build-stage`
- **Purpose:** Tests an intermediate stage with no `RUN/COPY` instructions, only base image declaration.
- **Important symbols/config:** `FROM alpine:latest AS builder`; final `COPY --from=builder /etc/os-release`.
- **Dependencies:** Stage creation even when instruction list is empty; base image filesystem availability.
- **Integration role:** Confirms empty stages are still valid copy sources in save-stages context.
- **Risks:** Reliance on `:latest` tag can introduce drift; empty-stage optimization bugs could drop stage unexpectedly.
- **Study notes:** Good case for ensuring stage metadata is preserved independent of mutation instructions.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.final-uses-build-stage`
- **Purpose:** Final stage directly uses a prior stage as its base (`FROM intermediate`), not just via `COPY`.
- **Important symbols/config:** Alias `intermediate`; final `FROM intermediate`; `CMD ["cat", "/final.txt"]`.
- **Dependencies:** Internal stage as base image resolution; command metadata handling.
- **Integration role:** Covers stage graph where final node is child of intermediate node.
- **Risks:** Builders that only track `COPY --from` edges may miss this dependency mode.
- **Study notes:** Distinguishes “stage as filesystem source” vs “stage as parent image.”

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.simple`
- **Purpose:** Single-stage control Dockerfile with no multi-stage behavior.
- **Important symbols/config:** One `FROM alpine`, one `RUN`.
- **Dependencies:** Basic build execution only.
- **Integration role:** Baseline for save-stages feature comparisons against multi-stage cases.
- **Risks:** Minimal; mostly sanity coverage.
- **Study notes:** Useful as regression control when multi-stage logic changes should not affect single-stage builds.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.single-build-stage`
- **Purpose:** One intermediate stage producing a file, then copied into final stage.
- **Important symbols/config:** `AS intermediate`; `COPY --from=intermediate /build.txt`.
- **Dependencies:** Stage alias lookup and cross-stage copy.
- **Integration role:** Canonical one-intermediate save-stages scenario.
- **Risks:** Uses `>> /build.txt` without prior creation in this stage; depends on shell creating file on append (valid behavior, but subtle).
- **Study notes:** Good starter case before testing renames/chains.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.single-build-stage-modifiable`
- **Purpose:** Single intermediate stage with explicit content output and final verification via `cat`.
- **Important symbols/config:** Alias `intermediate`; overwrite redirect `> /output.txt`; final `RUN cat /app/output.txt`.
- **Dependencies:** Standard multi-stage copy path.
- **Integration role:** Likely used where output content may be changed by test harness expectations.
- **Risks:** None beyond normal stage alias/copy correctness.
- **Study notes:** Cleaner content semantics than append-based variant; easier for deterministic assertions.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.single-build-stage-modifiable-renamed`
- **Purpose:** Same as prior file but with changed alias name to validate alias-agnostic behavior.
- **Important symbols/config:** Alias `intermediate-renamed`; matching `COPY --from=intermediate-renamed`.
- **Dependencies:** Alias parsing with hyphenated identifiers.
- **Integration role:** Confirms tests don’t accidentally hardcode alias strings.
- **Risks:** If tooling assumes specific alias tokens (e.g., `intermediate`), this exposes it.
- **Study notes:** Pair this with previous file to isolate alias-name sensitivity from build semantics.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.three-build-stages-parent-child-independent`
- **Purpose:** Mixes dependent stages (`parent -> child`) and an independent stage, then consumes all in final stage.
- **Important symbols/config:** Aliases `parent`, `child`, `independent`; three `COPY --from=` lines; final multi-file `CMD`.
- **Dependencies:** Concurrent stage graph branches; multiple copy sources in one final stage.
- **Integration role:** Higher-complexity coverage for save-stages selection across connected and disconnected intermediates.
- **Risks:** Stage-pruning logic might incorrectly drop `independent` or mishandle child dependency on `parent`.
- **Study notes:** Strong scenario for validating full stage DAG handling, not just linear chains.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.two-build-stages`
- **Purpose:** Two independent intermediate stages both consumed by final stage.
- **Important symbols/config:** `alias1`, `alias2`; two separate files and two `COPY --from=...`.
- **Dependencies:** Multiple independent stage resolution.
- **Integration role:** Tests fan-in final stage from parallel intermediates.
- **Risks:** Incorrect stage save/filter rules could preserve one alias but not both.
- **Study notes:** Complements chained tests by removing inheritance relationship between intermediates.

### FILE: `sources/virtualization-containers/buildah/tests/bud/save-stages/Dockerfile.two-build-stages-one-unused`
- **Purpose:** Includes an unused stage (`builder`) and a used stage (`intermediate`) to test retention/pruning behavior.
- **Important symbols/config:** Stage `builder` writes `/build.txt`; `intermediate` writes its own `/build.txt`; final copies only from `intermediate`.
- **Dependencies:** Distinguishing referenced vs unreferenced intermediates.
- **Integration role:** Critical for save-stages semantics around unused stage handling.
- **Risks:** Ambiguity in expected treatment of unused stages (save all vs save referenced) can cause test fragility if policy changes.
- **Study notes:** Also validates isolation: `intermediate` does not inherit `builder` since both start from fresh `alpine`.

