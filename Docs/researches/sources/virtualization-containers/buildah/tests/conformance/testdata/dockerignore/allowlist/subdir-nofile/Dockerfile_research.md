# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/subdir-nofile/Dockerfile

Source group: `group-027531-3f6be35dbeb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/subdir-nofile/.dockerignore`

**Purpose**
- Defines an allowlist-style ignore policy for this fixture.
- `**` ignores everything by default; `!folder1/file` re-includes one specific path.

**Important symbols / configuration**
- `**`: broad recursive exclude.
- `!folder1/file`: negate pattern to permit exactly that file path.

**Dependencies**
- Depends on Buildah’s `.dockerignore` pattern parser and negation handling matching expected Docker semantics.
- Indirectly tied to how `ADD folder1 ...` resolves included files in build context.

**Integration role**
- Test data input for conformance around allowlist behavior when a subdir is added and only a nested file is unignored.

**Risks / edge cases**
- Pattern interpretation (`**` + negate) can vary across implementations.
- If parent directory re-inclusion behavior differs, `folder1/file` may not be available even when explicitly negated.

**Study notes**
- Key thing to verify in tests: whether unignoring a file also makes required parent dirs traversable during context packaging.


### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/subdir-nofile/Dockerfile`

**Purpose**
- Minimal build recipe to exercise `.dockerignore` filtering with directory add behavior.

**Important symbols / configuration**
- `FROM scratch`: empty base, removes unrelated runtime noise.
- `ADD folder1 /f1`: copies directory from build context into image path `/f1`.

**Dependencies**
- Depends on build context content after `.dockerignore` filtering.
- Uses Dockerfile frontend semantics for `ADD` directory copy.

**Integration role**
- Works with the paired `.dockerignore` to validate whether only allowed content from `folder1` is present during build.

**Risks / edge cases**
- `ADD` behavior may differ from `COPY` in some engines; conformance intent should account for that.
- If `folder1` becomes effectively empty/nonexistent after ignore processing, step may fail or produce divergent outcomes.

**Study notes**
- Because `FROM scratch` is used, any build result differences are likely attributable to context filtering + `ADD` semantics, which is good for isolating parser behavior.

