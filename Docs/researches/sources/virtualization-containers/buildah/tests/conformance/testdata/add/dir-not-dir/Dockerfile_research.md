# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/add/dir-not-dir/Dockerfile

Source group: `group-027462-d26df3ffcc2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/add/dir-not-dir/Dockerfile`

- **Purpose**: Minimal repro fixture for `ADD` behavior when destination path type conflicts with tar entry type (`dir-not-dir` case).
- **Important symbols/configuration**:
  - `FROM mirror.gcr.io/busybox`: tiny base image for fast conformance tests.
  - `RUN mkdir fileone`: pre-creates `/fileone` as a directory.
  - `ADD test.tar /`: extracts archive at root, triggering path collision checks.
- **Dependencies**:
  - Depends on `test.tar` content and ordering.
  - Depends on Buildah/Docker-compatible `ADD` tar extraction semantics.
  - Depends on mirror availability for `mirror.gcr.io/busybox`.
- **Integration role**:
  - Acts as test input in Buildah conformance suite to verify archive extraction parity with Docker when file-vs-directory conflicts occur.
- **Risks**:
  - External image mirror availability can cause non-semantic test failures.
  - Behavior may vary if engine changes conflict-resolution semantics.
- **Study notes**:
  - This fixture is intentionally tiny; most behavior is encoded in `test.tar`.
  - Expected assertion is likely around failure or deterministic handling of replacing existing directory with non-directory entry.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/add/dir-not-dir/test.tar`

- **Purpose**: Crafted tar payload used to force `ADD` extraction edge cases.
- **Important symbols/configuration (from visible tar headers/content)**:
  - Contains entries: `app/`, `app/content/`, `app/content/file`, `fileone`, `filetwo`.
  - `fileone` appears as a regular file entry, while Dockerfile pre-creates `/fileone` as a directory.
  - Visible payload strings include `THIS IS FILE ONE`, `THIS IS FILE TWO`, `THIS IS A NESTED FILE`.
  - USTAR format headers and fixed metadata (uid/gid/mode/timestamps) are present.
- **Dependencies**:
  - Consumed by Dockerfile `ADD test.tar /`.
  - Semantics depend on extractor implementation in container build engine.
- **Integration role**:
  - Supplies deterministic filesystem structure and type conflict to validate conformance behavior under archive extraction.
- **Risks**:
  - Binary fixture is hard to review manually; accidental regeneration can silently alter test intent.
  - Header metadata drift (mtime/owner/mode) can impact reproducibility in strict comparisons.
- **Study notes**:
  - Verify structure with `tar -tvf test.tar`.
  - If debugging behavior differences, focus first on handling of archive entry `fileone` against preexisting `/fileone` directory.

