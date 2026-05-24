# Research: sources/virtualization-containers/buildah/tests/bud/context-from-stdin/Dockerfile

Source group: `group-027347-807b6e677de5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/context-from-stdin/Dockerfile`

**Purpose**
- Minimal multi-stage Dockerfile used to test `buildah bud` behavior when build context is provided via stdin.
- Verifies that content generated during a build stage can be copied into a final `scratch` image without relying on local context files.

**Important symbols / configuration**
- `FROM alpine as base`: Defines a named builder stage (`base`) with shell utilities available.
- `RUN echo "stdin-context" > /scratchfile`: Creates deterministic test artifact inside the stage.
- `FROM scratch`: Final image has no base filesystem, ensuring only explicit copies are present.
- `COPY --from=base /scratchfile /`: Cross-stage copy; core behavior under test.

**Dependencies**
- Requires `alpine` image availability for the first stage.
- Depends on container build engine semantics for multi-stage builds and `COPY --from=...` (here, Buildah compatibility with Dockerfile syntax).
- No dependency on host-side build context files beyond the Dockerfile itself.

**Integration role**
- Acts as a fixture in Buildah test suite (`tests/bud/context-from-stdin`), likely paired with a test harness that pipes Dockerfile/context via stdin.
- Validates that stdin-based context flows do not break stage-local file creation and final-image assembly.

**Risks / edge cases**
- Network/image-pull dependency on `alpine` may introduce flakiness in offline or rate-limited CI.
- Using `scratch` is strict by design; any hidden assumptions about shell/tools in final stage would fail (good for catching leakage).
- If newline/echo behavior differs across shells, artifact content could vary, though here it is low risk.

**Study notes**
- This is a canonical pattern for isolating cross-stage copy correctness.
- Good reference for tests that need deterministic, minimal final images.
- Demonstrates that “context-from-stdin” tests can still validate filesystem outcomes via intermediate stages rather than host context files.

