# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/exceptions-weirdness-1/Dockerfile

Source group: `group-027542-171b0b84dcc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/exceptions-weirdness-1/.dockerignore`

**Purpose**
- Defines ignore behavior for a conformance test case focused on exception-pattern edge cases (“weirdness”) in `.dockerignore` handling.

**Important symbols / configuration**
- `subdir`: ignore the `subdir` path by default.
- `!*/sub1*`: re-include paths matching `sub1*` one level below any directory (`*/...`), testing negation precedence and wildcard matching.

**Dependencies**
- Depends on Docker/Buildah `.dockerignore` parser semantics, especially:
  - pattern ordering (later rules override earlier ones),
  - negation (`!`) behavior,
  - wildcard directory matching.

**Integration role**
- Supplies context-filter rules used by the paired `Dockerfile` `COPY ./ /newdir` operation.
- Validates whether Buildah’s behavior aligns with Docker-compatible expectations for tricky exclusion/exception combinations.

**Risks**
- Pattern interpretation differences across engines may cause flaky or divergent conformance outcomes.
- Subtle path normalization differences (trailing slash, relative roots) can change included files unexpectedly.

**Study notes**
- Key question: after excluding `subdir`, which `sub1*` paths are restored by `!*/sub1*`?
- Confirm whether parent directory exclusion blocks re-inclusion unless explicitly re-opened (common Dockerignore gotcha).


### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/exceptions-weirdness-1/Dockerfile`

**Purpose**
- Minimal build recipe to exercise build-context filtering behavior from the adjacent `.dockerignore`.

**Important symbols / configuration**
- `FROM mirror.gcr.io/alpine`: stable lightweight base image source.
- `COPY ./ /newdir`: copies the entire filtered build context into the image, making inclusion/exclusion effects observable.

**Dependencies**
- Depends on:
  - availability of `mirror.gcr.io/alpine`,
  - upstream build engine’s context packaging and `.dockerignore` handling.

**Integration role**
- Acts as execution harness for the testdata directory: any mismatch in ignore/exception handling appears in `/newdir` contents inside the resulting image/layer.

**Risks**
- External base image pull can introduce non-determinism if mirror availability changes.
- Test signal is indirect unless assertions inspect final copied files precisely.

**Study notes**
- This Dockerfile intentionally avoids complexity; all conformance value comes from interaction with `.dockerignore`.
- Useful to compare produced context tarball and final `/newdir` contents between Docker and Buildah for parity checks.

