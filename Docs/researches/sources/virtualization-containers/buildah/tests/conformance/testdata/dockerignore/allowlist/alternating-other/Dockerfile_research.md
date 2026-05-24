# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/alternating-other/Dockerfile

Source group: `group-027524-13674580b5ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/alternating-other/.dockerignore`

**Purpose**
- Defines an exclusion/allowlist pattern set to test `.dockerignore` rule precedence with alternating deny/allow at increasing path depth.

**Important symbols / configuration**
- `**`: blanket ignore of everything in build context.
- `!subdir`: re-include top-level `subdir`.
- Then alternates:
  - exclude `subdir/subdir1`
  - include `subdir/subdir1/subdir2`
  - exclude `.../subdir3`
  - include `.../subdir4`
  - exclude `.../subdir5`
  - include final leaf `.../subdir5/file`

**Dependencies**
- Docker/Buildah `.dockerignore` parser behavior, especially:
  - ordered rule evaluation,
  - `!` negation semantics,
  - directory vs file matching and re-inclusion constraints.

**Integration role**
- Test fixture consumed by conformance tests under `buildah/tests/conformance/testdata/dockerignore/allowlist`.
- Provides expected context-filtering behavior for build steps in the paired `Dockerfile`.

**Risks / edge cases**
- Small parser differences in handling parent-directory exclusion/reinclusion can break this scenario.
- Recursive wildcard (`**`) handling can vary across implementations if not normalized.

**Study notes**
- This fixture stresses whether a deeply nested file can survive alternating ancestor excludes/includes.
- Useful for validating compatibility with Docker’s effective `.dockerignore` semantics.


### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/alternating-other/Dockerfile`

**Purpose**
- Exercises `ADD` operations against each level of the same directory chain to verify what remains in context after `.dockerignore` filtering.

**Important symbols / configuration**
- `FROM scratch`: minimal base so results depend only on build context/ADD behavior.
- Sequential `ADD` commands for:
  - `subdir`
  - `subdir/subdir1`
  - `subdir/subdir1/subdir2`
  - `.../subdir3`
  - `.../subdir4`
  - `.../subdir5`
  - final `.../subdir5/file`
- All added to `/`, making include/exclude outcomes directly observable.

**Dependencies**
- Buildah/Dockerfile frontend support for `ADD`.
- Build context produced by the paired `.dockerignore`.

**Integration role**
- Companion fixture that turns ignore-rule decisions into concrete build actions; conformance harness can detect which `ADD` sources are available or missing.

**Risks / edge cases**
- Behavior may differ if implementation treats missing `ADD` sources differently (hard fail vs test harness expectation).
- `ADD` (vs `COPY`) can involve extra semantics in general, though this fixture appears focused on source presence.

**Study notes**
- The Dockerfile is intentionally repetitive to probe each path boundary, not to build a meaningful image.
- Best read together with `.dockerignore`; the pair encodes the actual test intent.

