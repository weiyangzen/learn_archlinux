# Research: sources/virtualization-containers/buildah/tests/bud/dockerignore6/subdir/sub2.txt

Source group: `group-027391-cb2c28ff1681`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/bud/dockerignore6/subdir/sub1.txt`

- **Purpose**: Zero-byte fixture file used to test `.dockerignore` pattern behavior in `dockerignore6`.
- **Important symbols/configuration**:
  - Filename matters: `sub1.txt` matches the negation rule `!*/sub1*` in both:
    - `Dockerfile.dockerignore`
    - `Dockerfile.succeed.dockerignore`
  - File content is empty (`0` bytes), so presence/path is the key test signal, not payload.
- **Dependencies**:
  - `dockerignore6/Dockerfile` and `Dockerfile.succeed`
  - Dockerfile-specific ignore files above
  - `tests/bud.bats` test: `@test "bud with .dockerignore #6"` (around lines 1033+)
- **Integration role**:
  - Helps validate selective re-inclusion semantics (`!`) under broad exclusion (`*`, `subdir`) and whether directory-level copies behave correctly.
  - In the successful path, test later confirms `sub1.txt` is still absent in container root (`run_buildah 1 run myctr ls -l sub1.txt`), so this file mainly exercises context filtering logic rather than final artifact presence.
- **Risks**:
  - Renaming/moving this file can silently invalidate the intended glob-match case.
  - Because content is empty, tests cannot detect content corruption, only include/exclude/path semantics.
- **Study notes**:
  - Read together with `bud.bats` dockerignore #6 and both Dockerfile-specific `.dockerignore` files to understand why negation does not make `sub1.txt` appear in final image root.

## FILE: `sources/virtualization-containers/buildah/tests/bud/dockerignore6/subdir/sub2.txt`

- **Purpose**: Companion zero-byte fixture for negative/control case in ignore matching.
- **Important symbols/configuration**:
  - Filename `sub2.txt` does **not** match `!*/sub1*`, so it stays excluded when `subdir` and `*` rules apply.
  - Empty file (`0` bytes); only path/name participate in test behavior.
- **Dependencies**:
  - Same harness pieces as `sub1.txt`: `dockerignore6` Dockerfiles, Dockerfile-specific `.dockerignore`, and `bud.bats` dockerignore #6.
- **Integration role**:
  - Serves as contrast against `sub1.txt` to ensure pattern exception is specific and not over-broad.
  - Test verifies absence in final container (`run_buildah 1 run myctr ls -l sub2.txt`), reinforcing exclusion behavior.
- **Risks**:
  - If glob rules change (`!*/sub1*` broadened), this file may become unintentionally included, weakening test specificity.
  - Zero-byte fixture cannot detect data-path issues beyond file existence filtering.
- **Study notes**:
  - Treat this as the control sample when reasoning about whether ignore negation is narrowly scoped.

