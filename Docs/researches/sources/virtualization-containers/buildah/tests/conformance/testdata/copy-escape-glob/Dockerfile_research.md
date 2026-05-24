# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/copy-escape-glob/Dockerfile

Source group: `group-027471-65c7cded7ede`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/copy-escape-glob/Dockerfile`

**Purpose**
- Defines a conformance test fixture for `COPY` path glob escaping behavior in Buildah/Dockerfile processing, especially around literal `[` `?` `*` characters and Go-style glob semantics.

**Important symbols / configuration**
- `FROM scratch`: minimal base, isolates test to file-copy behavior (no runtime dependencies).
- `WORKDIR /app`: establishes destination context for some copies.
- `COPY ./app/[[]xyz]/file.txt /app/`: tests escaping `[` so pattern matches literal directory name like `[xyz]`.
- `COPY ./app/[[]xyz]/[[]abc]/file.txt /app2/`: nested escaped bracket pattern check.
- `COPY ./app/* /app3/`: control case for normal wildcard expansion.
- `COPY ./app/n\?pe/file.txt /app4/file.txt`: tests literal `?` handling via escaping.
- `COPY ./app/st\*uv/file.txt /app5/file.txt`: tests literal `*` handling via escaping.
- Inline comments explicitly note Go `filepath.Glob()` behavior (`[[]` idiom), not generic `glob(7)`.

**Dependencies**
- Depends on testdata directory layout under `./app/...` matching these escaped and wildcard patterns.
- Depends on Buildah’s Dockerfile parser / copy implementation aligning with Go glob handling.
- Implicitly tied to Go runtime/path-matching semantics referenced in comments.

**Integration role**
- Serves as input fixture in conformance tests under `tests/conformance/testdata`.
- Validates compatibility and regression coverage for `COPY` source path matching logic, particularly escaping edge cases that differ from shell/glibc expectations.

**Risks / edge cases**
- Portability confusion: semantics are Go-specific; maintainers may incorrectly assume POSIX shell glob rules.
- Escaping behavior may vary if parser preprocesses backslashes differently before glob expansion.
- Fragile if testdata filesystem names don’t exactly include literal special characters.

**Study notes**
- Key takeaway: `[[]` is the canonical Go glob trick for literal `[` in patterns.
- Literal `?` and `*` in path segments are intentionally escaped in Dockerfile source arguments and should resolve to single specific files.
- This fixture likely pairs with assertions checking exact copied outputs/counts in `/app`, `/app2`, `/app3`, `/app4`, `/app5`.

