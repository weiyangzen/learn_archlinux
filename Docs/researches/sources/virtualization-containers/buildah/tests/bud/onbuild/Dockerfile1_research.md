# Research: sources/virtualization-containers/buildah/tests/bud/onbuild/Dockerfile1

Source group: `group-027427-89d474e38ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/onbuild/Dockerfile`

**Purpose**
- Defines a base test image that registers two `ONBUILD` triggers to validate deferred instruction behavior in Buildah `bud` tests.

**Important symbols / configuration**
- `FROM alpine`: lightweight base image for deterministic test setup.
- `ONBUILD RUN touch /onbuild1`
- `ONBUILD RUN touch /onbuild2`
- These triggers should execute only when this image is used as a base by another build.

**Dependencies**
- Runtime/build dependency on `alpine` image availability.
- Semantic dependency on OCI/Dockerfile `ONBUILD` handling by Buildah.

**Integration role**
- Serves as the first-stage fixture for downstream Dockerfiles (notably `Dockerfile1`) to test trigger inheritance and execution ordering.

**Risks**
- If Buildah changes `ONBUILD` execution timing/order, expected test outcomes may shift.
- File-creation assertions are simple; they verify trigger firing but not richer side effects.

**Study notes**
- Compare behavior against downstream file usage to confirm exactly when `/onbuild1` and `/onbuild2` appear in resulting layers.

---

### FILE: `sources/virtualization-containers/buildah/tests/bud/onbuild/Dockerfile1`

**Purpose**
- Tests chained `ONBUILD` behavior by building from an image named `onbuild` and adding an additional trigger.

**Important symbols / configuration**
- `FROM onbuild`: expects a prebuilt local/tagged image with existing `ONBUILD` instructions (likely from the previous fixture).
- `ONBUILD RUN touch /onbuild3`: adds a third deferred trigger for next-generation descendants.

**Dependencies**
- Hard dependency on presence of local/tagged image `onbuild`.
- Depends on Buildah correctly persisting parent `ONBUILD` metadata and appending new triggers.

**Integration role**
- Intermediate fixture in multi-level `ONBUILD` inheritance tests (parent triggers + newly added trigger).

**Risks**
- Name `onbuild` is environment-sensitive; tag collisions or missing local image can break tests.
- Ambiguity if test harness does not isolate image namespace.

**Study notes**
- Validate whether descendant builds execute `/onbuild1`, `/onbuild2`, then `/onbuild3` in preserved order.

---

### FILE: `sources/virtualization-containers/buildah/tests/bud/onbuild/Dockerfile2`

**Purpose**
- Combines `ONBUILD` directives with immediate `RUN` steps to test separation between deferred and direct execution.

**Important symbols / configuration**
- `FROM alpine`
- Deferred:
  - `ONBUILD RUN touch /onbuild1`
  - `ONBUILD RUN touch /onbuild2`
- Immediate:
  - `RUN touch /firstfile`
  - `RUN touch /secondfile`

**Dependencies**
- Dependency on `alpine` base image.
- Depends on Buildah distinguishing build-time `RUN` execution from stored `ONBUILD` metadata.

**Integration role**
- Fixture for asserting that direct files (`/firstfile`, `/secondfile`) exist in this image immediately, while `/onbuild1` and `/onbuild2` appear only in child builds.

**Risks**
- Misimplementation could execute `ONBUILD` too early, masking regressions.
- Layer caching behavior may hide ordering/trigger issues if tests are not cache-controlled.

**Study notes**
- Useful for side-by-side checks: inspect this image vs. a child image to confirm deferred trigger semantics.

