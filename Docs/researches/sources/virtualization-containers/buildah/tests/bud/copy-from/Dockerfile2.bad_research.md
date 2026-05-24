# Research: sources/virtualization-containers/buildah/tests/bud/copy-from/Dockerfile2.bad

Source group: `group-027355-5e29ffc0938e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/copy-from/Dockerfile`

**Purpose**  
Valid test fixture for `COPY --from=<external-image>` using a pinned remote image reference.

**Important symbols/configuration**  
- `FROM busybox`
- `COPY --from=quay.io/libpod/testimage:20221018 ...`
- Comment explicitly warns not to change the pinned tag.

**Dependencies**  
- External registry image: `quay.io/libpod/testimage:20221018`
- Source path in that image: `/home/podman/testimage-id`

**Integration role**  
- Exercises Buildah/Dockerfile handling of external-image `--from` source (not a local stage).
- Tag pin helps keep test deterministic.

**Risks**  
- Registry/network availability can make test flaky.
- Any automated tag update breaks expected fixture semantics.

**Study notes**  
- This is a stability-sensitive regression fixture; comment indicates prior tooling conflict (Renovate).

---

## `sources/virtualization-containers/buildah/tests/bud/copy-from/Dockerfile.bad`

**Purpose**  
Negative fixture for malformed `COPY --from` syntax.

**Important symbols/configuration**  
- `COPY --from registry.com/...` (missing `=` after `--from`).

**Dependencies**  
- None meaningful at runtime; intended to fail parse/validation before pull/copy.

**Integration role**  
- Confirms parser/validator rejects invalid flag form.

**Risks**  
- If parser error handling changes, expected failure text/code may drift.

**Study notes**  
- Useful for distinguishing CLI/Dockerfile syntax errors from registry/pull errors.

---

## `sources/virtualization-containers/buildah/tests/bud/copy-from/Dockerfile2`

**Purpose**  
Valid multi-stage local-stage `COPY --from` behavior plus stage inheritance.

**Important symbols/configuration**  
- `FROM busybox AS basis`
- `RUN echo hello > /newfile`
- `FROM basis`
- `RUN test -s /newfile` (asserts file persisted into next stage via base image lineage).

**Dependencies**  
- `busybox` image only.

**Integration role**  
- Verifies stage aliasing and that artifacts from a named stage survive when reused as base.

**Risks**  
- Minimal; mainly sensitive to shell behavior in base image (`test -s` availability).

**Study notes**  
- Although in `copy-from` folder, this fixture focuses on stage chaining semantics that `--from` relies on.

---

## `sources/virtualization-containers/buildah/tests/bud/copy-from/Dockerfile2.bad`

**Purpose**  
Negative/edge fixture mixing stage references and external image reference under user changes.

**Important symbols/configuration**  
- Stage `test` sets `USER 1001`.
- Stage `build` copies from `test`, itself, and external `busybox`.
- `COPY --from=build /bin/cp /test/` references current stage as source.

**Dependencies**  
- `busybox` image (both staged and external reference).

**Integration role**  
- Stresses resolution rules for `--from` targets (named stage vs current stage vs external image) and permission/context edge cases.

**Risks**  
- Ambiguous intent without expected-output file; failure mode may vary by implementation detail.
- Self-referential copy from current stage can expose subtle cycle/consistency bugs.

**Study notes**  
- Key investigative point: whether test expects hard failure, permission failure, or deterministic source selection.

---

## `sources/virtualization-containers/buildah/tests/bud/copy-from/Dockerfile3`

**Purpose**  
Checks that `COPY --from=<external-image>` is independent from modifications/user in current stage.

**Important symbols/configuration**  
- `FROM docker.io/library/busybox AS build`
- `RUN rm -f /bin/paste`
- `USER 1001`
- `COPY --from=docker.io/library/busybox /bin/paste /test/`

**Dependencies**  
- External explicit image reference `docker.io/library/busybox`.

**Integration role**  
- Ensures copy source comes from external image, not mutated local stage named `build`.
- Also probes behavior with non-root `USER` in destination stage.

**Risks**  
- Potential permission issues copying into `/test/` under UID 1001, depending on builder behavior.
- Registry pull dependency.

**Study notes**  
- Good fixture for name-collision avoidance: stage alias `build` vs explicit external source.

---

## `sources/virtualization-containers/buildah/tests/bud/copy-from/Dockerfile4`

**Purpose**  
Validates external-image `COPY --from` across different base image in final stage.

**Important symbols/configuration**  
- Stage `test` from busybox removes `/bin/nl`.
- Final stage from `alpine`.
- `COPY --from=docker.io/library/busybox /bin/nl /test/`

**Dependencies**  
- `docker.io/library/busybox`
- `docker.io/library/alpine`

**Integration role**  
- Confirms `--from` external source is not affected by prior stage mutations.
- Verifies cross-image artifact import into unrelated final base.

**Risks**  
- Multi-image pull/network flakiness.
- Potential destination permission/path assumptions in Alpine stage.

**Study notes**  
- Complements `Dockerfile3`: same principle, but final stage uses a different distro base to test broader compatibility.

