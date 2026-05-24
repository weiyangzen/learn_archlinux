# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/alternating/Dockerfile

Source group: `group-027521-c8ae6a3efe31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/alternating/.dockerignore`

- **Purpose**: Defines an alternating include/exclude rule set to stress `.dockerignore` precedence and negation behavior across nested paths.
- **Important symbols/configuration**:
  - `**` starts by excluding everything.
  - `!subdir` re-includes the top-level directory.
  - Then rules alternate by depth:
    - exclude `subdir/subdir1`
    - include `.../subdir2`
    - exclude `.../subdir3`
    - include `.../subdir4`
    - exclude `.../subdir5`
    - include only `.../subdir5/file`
- **Dependencies**: Relies on Dockerignore-compatible glob/negation semantics in Buildah’s context filtering implementation and on matching on-disk test fixture paths.
- **Integration role**: Acts as input data for conformance tests validating Buildah’s build-context file selection before `ADD` processing.
- **Risks/edge cases**:
  - `**` handling can vary across implementations.
  - Negation with previously excluded parent/child paths is easy to mis-implement.
  - Rule order is critical; last-match behavior must be preserved.
- **Study notes**: This fixture is a depth-by-depth allowlist/denylist toggle; it is useful for verifying that inclusion is not treated as recursive unless explicitly reopened by later rules.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/dockerignore/allowlist/alternating/Dockerfile`

- **Purpose**: Exercises `ADD` against each nested level used by the alternating `.dockerignore` rules, plus the terminal file.
- **Important symbols/configuration**:
  - `FROM scratch` keeps the test minimal.
  - Sequential `ADD` instructions target:
    - `subdir`
    - `subdir/subdir1`
    - `.../subdir2`
    - `.../subdir3`
    - `.../subdir4`
    - `.../subdir5`
    - `.../subdir5/file`
  - All destinations are `/`, so source availability is the main variable.
- **Dependencies**: Depends on build-context resolution from `.dockerignore`, Dockerfile `ADD` source validation, and the test harness’s expected pass/fail behavior.
- **Integration role**: Consumer-side probe for the fixture; it converts ignore-rule outcomes into observable build behavior at each path depth.
- **Risks/edge cases**:
  - If excluded sources are incorrectly allowed (or vice versa), conformance drift appears.
  - Directory-vs-file handling in `ADD` can mask ignore-filter bugs if tests only check final image loosely.
- **Study notes**: This Dockerfile is intentionally repetitive to isolate context-filter correctness per path segment rather than application logic.

