# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/heredoc/Dockerfile.heredoc_copy

Source group: `group-027568-7b79509abcb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/heredoc/Dockerfile.heredoc_copy`

**Purpose**
- Conformance fixture to validate Dockerfile heredoc support in `COPY`, including mixing inline heredoc-generated files with normal source files from build context and from a previous stage.

**Important symbols / configuration**
- `# syntax=mirror.gcr.io/docker/dockerfile:1.3-labs`: opts into Dockerfile frontend features (labs channel) required for heredoc-in-`COPY`.
- Multi-stage build:
  - Stage `one`: creates `image_file` via `RUN echo helloworld > image_file`.
  - Final stage: executes two `COPY` patterns:
    - `COPY <<robots.txt <<humans.txt file /test/` (two heredocs + context file).
    - `COPY --from=one image_file <<robots.txt <<humans.txt /test2/` (stage file + two heredocs).
- Heredoc delimiters and inline payload blocks for `robots.txt` and `humans.txt` are the core test data.

**Dependencies**
- Build engine/frontend that understands Dockerfile 1.3-labs heredoc syntax.
- `mirror.gcr.io/busybox` image availability.
- Context file named `file` at this testdata location.
- Multi-stage artifact transfer (`--from=one`).

**Integration role**
- Acts as parser/executor conformance input for Buildah’s Dockerfile compatibility tests around heredoc semantics and mixed-source `COPY` resolution.
- Verifies destination materialization under `/test/` and `/test2/` from different source origins.

**Risks / edge cases**
- Labs syntax dependency can cause failures if runner uses incompatible frontend version.
- Heredoc block formatting is whitespace/newline sensitive; small edits may alter expected file contents.
- Ambiguity in handling multiple heredoc sources in one `COPY` can expose engine differences.
- Registry mirror availability may introduce flaky test behavior unrelated to heredoc logic.

**Study notes**
- Compare behavior against standard Docker BuildKit expectations for multi-source `COPY`.
- Inspect expected output files for exact line endings/content, not just file presence.
- Useful fixture for isolating parser vs executor failures in heredoc handling.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/heredoc/file`

**Purpose**
- Minimal context file used by `Dockerfile.heredoc_copy` as a non-heredoc source in mixed `COPY`.

**Important symbols / configuration**
- Content is a single line: `somefile`.

**Dependencies**
- Must remain present in build context with exact name `file`.

**Integration role**
- Provides baseline “normal file from context” input to ensure heredoc handling is tested alongside conventional file copying.

**Risks / edge cases**
- Renaming/removing breaks the first `COPY` instruction path resolution.
- Trailing newline/content changes can affect content-based assertions in conformance checks.

**Study notes**
- Keep intentionally simple to isolate heredoc behavior from context-file complexity.

