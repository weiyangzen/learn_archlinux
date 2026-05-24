# Research: sources/virtualization-containers/buildah/tests/bud/containerignore/subdir/sub1.txt

Source group: `group-027344-7b2e7d4d2e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/bud/containerignore/subdir/sub1.txt`

- **Purpose**: Empty fixture file inside `subdir/` used by the `bud with .containerignore` test case to validate ignore/negation behavior for subdirectory contents.
- **Important symbols/configuration**:
  - Path/name matters: `subdir/sub1.txt`.
  - Relevant ignore rules in sibling `.containerignore`: `*`, `subdir`, `!*/sub1*`.
  - Test assertion in `tests/bud.bats` expects `sub1.txt` to be absent in the built image (`run_buildah 1 run myctr ls -l sub1.txt`).
- **Dependencies**:
  - Consumed indirectly by Buildah build-context packaging and ignore parsing (`.containerignore` handling).
  - Coupled to `Dockerfile` (`COPY ./ ./` and `COPY subdir ./`) and BATS expectations.
- **Integration role**: Acts as a negative-control artifact showing that attempted re-include patterns do not rescue this file in the tested rule ordering/context.
- **Risks**:
  - Renaming/moving breaks glob-based expectations.
  - Adding content likely won’t change behavior, but may obscure that this fixture is presence/absence-focused.
- **Study notes**: Compare with `test2.txt` (explicitly re-included by `!test2*`) to understand which negations succeed vs fail in this fixture.

## FILE: `sources/virtualization-containers/buildah/tests/bud/containerignore/subdir/sub2.txt`

- **Purpose**: Companion empty fixture in the same ignored subdirectory, used to confirm broad exclusion of `subdir` payload.
- **Important symbols/configuration**:
  - Path/name: `subdir/sub2.txt`.
  - Affected by `.containerignore` rules `*` and `subdir`; no specific allow-pattern targets `sub2`.
  - BATS test explicitly expects absence (`run_buildah 1 run myctr ls -l sub2.txt`).
- **Dependencies**:
  - Same ignore-processing path as `sub1.txt`; consumed only through build context during `bud` tests.
- **Integration role**: Reinforces that subdirectory files remain excluded, supporting both the expected `COPY subdir ./` failure and post-build file-absence checks.
- **Risks**:
  - Fixture deletion/rename can produce misleading failures unrelated to ignore-engine logic.
  - Empty file status means it does not test data-copy integrity, only inclusion/exclusion.
- **Study notes**: Treat this as a control sibling to `sub1.txt`; together they isolate ignore-rule behavior from file-content effects.

