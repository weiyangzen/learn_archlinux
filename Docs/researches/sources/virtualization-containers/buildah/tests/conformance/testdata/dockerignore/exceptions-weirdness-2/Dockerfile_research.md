# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/exceptions-weirdness-2/Dockerfile

Source group: `group-027544-98eff30cdbcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/exceptions-weirdness-2/.dockerignore`

**Purpose**
- Defines a tricky `.dockerignore` pattern set used to test exception behavior (`!`) in Buildah’s Dockerignore conformance suite.

**Important symbols/configuration**
- `subdir`: ignores the top-level `subdir` path.
- `!*/sub1*`: re-includes paths matching “any single-level dir / name starting with `sub1`”.
- `!subdir/sub3*`: specifically re-includes entries under `subdir` beginning with `sub3`.

**Dependencies**
- Relies on Dockerignore parser semantics (ordering matters; later rules can override earlier ones if parent inclusion rules permit).
- Consumed by test harness logic in Buildah conformance tests (not shown in this snippet).

**Integration role**
- Acts as input fixture for validating that Buildah’s context filtering matches expected Docker-compatible edge-case behavior.
- Paired with the local `Dockerfile` that copies full context, making ignore behavior directly observable.

**Risks / edge cases**
- Exception behavior can differ across implementations, especially when a parent directory is excluded.
- Pattern `!*/sub1*` may behave unexpectedly depending on path depth interpretation and traversal rules.
- High chance of regressions if matching code changes around include/exclude precedence.

**Study notes**
- Key learning target: whether re-inclusion works after broad directory exclusion.
- Verify expected file tree outcomes explicitly when reviewing related test assertions.

---

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/exceptions-weirdness-2/Dockerfile`

**Purpose**
- Minimal fixture Dockerfile for context-copy testing under `.dockerignore` exception rules.

**Important symbols/configuration**
- `FROM mirror.gcr.io/alpine`: lightweight base image from a mirror registry.
- `COPY ./ /newdir`: copies filtered build context into image, making ignore behavior testable.

**Dependencies**
- Depends on availability of `mirror.gcr.io/alpine`.
- Depends on `.dockerignore` processing done by the build engine before `COPY`.

**Integration role**
- Used with the sibling `.dockerignore` fixture to test what files survive ignore/exclude processing.
- Keeps build steps minimal so failures are attributable to context filtering, not other build logic.

**Risks / edge cases**
- External registry availability can affect test stability if image fetch fails.
- If conformance harness expects deterministic file presence, any parser mismatch in ignore handling will fail this case.

**Study notes**
- This file intentionally contains no complexity; all behavioral signal comes from context selection during `COPY`.
- When debugging, inspect resulting `/newdir` contents to validate pattern handling.

