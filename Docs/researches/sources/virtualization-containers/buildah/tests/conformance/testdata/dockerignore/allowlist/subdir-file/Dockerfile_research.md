# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/subdir-file/Dockerfile

Source group: `group-027529-d7deebe0465a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/subdir-file/.dockerignore`

- Purpose: Defines ignore/allowlist behavior for a conformance test case where most context is excluded except one specific file.
- Important symbols/configuration:
  - `**`: broad exclude pattern (ignore everything recursively).
  - `!folder1/file1`: negation rule to re-include exactly one file path.
- Dependencies:
  - Docker/Buildah `.dockerignore` pattern parser semantics, especially rule ordering and negation handling.
  - Build context content must include `folder1/file1` for this to be meaningful.
- Integration role:
  - Test fixture input used by Dockerfile build tests to verify allowlist behavior for a file inside a subdirectory.
  - Works with the paired `Dockerfile` that adds `folder1` into the image.
- Risks/edge cases:
  - Implementations may differ on whether parent directories are implicitly re-included when only a child file is negated.
  - Small parser differences (`**` handling, path normalization) can cause cross-engine conformance failures.
- Study notes:
  - Key behavior under test is “exclude all, then selectively include one nested file.”
  - Validate whether resulting build context retains only `folder1/file1` (and required directory metadata).

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/subdir-file/Dockerfile`

- Purpose: Minimal build recipe used to exercise how filtered build context is consumed.
- Important symbols/configuration:
  - `FROM scratch`: empty base, isolates test to context/add behavior.
  - `ADD folder1 /f1`: copies `folder1` from build context into image path `/f1`.
- Dependencies:
  - Depends directly on `.dockerignore` outcome for which files from `folder1` are available at build time.
  - Depends on `ADD` semantics in the build engine under conformance test.
- Integration role:
  - Paired with the test `.dockerignore` to verify that allowlisted nested content is actually transferable via `ADD`.
- Risks/edge cases:
  - If `folder1` is filtered to only one file, behavior around empty/partial directory handling may vary.
  - `ADD` vs `COPY` semantic differences are not the focus but can still affect interpretation in some engines.
- Study notes:
  - This Dockerfile is intentionally minimal; it isolates `.dockerignore` allowlist correctness rather than image runtime behavior.


