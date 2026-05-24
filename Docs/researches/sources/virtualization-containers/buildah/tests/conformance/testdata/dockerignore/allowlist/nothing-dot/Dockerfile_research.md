# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/nothing-dot/Dockerfile

Source group: `group-027527-d46fd0146cc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/nothing-dot/.dockerignore`

- **Purpose**: Defines an extreme ignore policy for this conformance fixture.
- **Important symbols/configuration**:  
  - `**` — recursive glob intended to ignore everything in build context.
- **Dependencies**: Relies on Buildah/Dockerignore pattern parsing behavior (`**` semantics).
- **Integration role**: Acts as the context-filter input for the paired `Dockerfile` test; likely validates that `ADD . .` sees an effectively empty context.
- **Risks**:
  - `**` handling can vary subtly across implementations; this test guards conformance drift.
  - Hidden file edge cases (`.dockerignore`, `Dockerfile`) may differ by builder internals.
- **Study notes**:
  - Compare expected outcomes of this fixture across Buildah vs Docker for context inclusion behavior.
  - Check whether fixture name `allowlist/nothing-dot` maps to a specific expected manifest/layer diff.

---

### `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/nothing-dot/Dockerfile`

- **Purpose**: Builds a deterministic artifact from stage 0, then tests context import behavior in stage 1 under full ignore rules.
- **Important symbols/configuration**:
  - `FROM mirror.gcr.io/busybox` — tool image for creating `/file`.
  - `RUN touch -t @1485449953 /file` — attempts fixed timestamp for reproducibility.
  - `FROM scratch` — empty final image baseline.
  - `COPY --from=0 /file /` — imports only staged file (should always succeed if stage 0 succeeds).
  - `ADD . .` — key assertion point: should add nothing if `.dockerignore` excluded all context.
- **Dependencies**:
  - External base image mirror (`mirror.gcr.io/busybox`).
  - Multi-stage build support.
  - Dockerignore-aware `ADD` implementation.
- **Integration role**: Minimal conformance probe combining staged copy + context add, isolating dockerignore behavior from other filesystem effects.
- **Risks**:
  - Timestamp syntax compatibility (`touch -t @...`) may depend on BusyBox version.
  - Network/image mirror availability can make test flaky unrelated to ignore logic.
- **Study notes**:
  - Verify final image contains only `/file` (and no context files).
  - Confirm layer diff for `ADD . .` is empty/no-op under this fixture.

