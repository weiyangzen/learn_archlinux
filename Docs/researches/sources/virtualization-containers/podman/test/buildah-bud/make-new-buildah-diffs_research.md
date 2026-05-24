# Research: sources/virtualization-containers/podman/test/buildah-bud/make-new-buildah-diffs

Source group: `group-034804-23e543963b40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/buildah-bud/README.md`
**Purpose**
- Maintainer guide for running Buildah `bud` tests through Podman, mainly during CI and Buildah revendor updates.

**Important symbols/configuration**
- Core workflow: checkout Buildah version from `go.mod`, apply patch(es), apply Podman-specific test deltas, run tests.
- Key helper commands: `run-buildah-bud-tests`, `make-new-buildah-diffs`, `apply-podman-deltas`.
- Troubleshooting split into: non-revendor failures vs revendor failures.

**Dependencies**
- Assumes Podman repo checkout, Buildah git checkout, BATS tests, and patch-application tooling (`git am`, diff regeneration scripts).

**Integration role**
- Operational playbook that ties all scripts in this folder together and defines expected maintainer actions when CI fails.

**Risks**
- Heavy reliance on manual conflict resolution and hand-maintained skips.
- Diff-based patch review is explicitly hard to read; regression risk when updating.
- Troubleshooting guidance may drift if workflow/scripts evolve.

**Study notes**
- Start here before modifying scripts.
- Follow failure branch exactly (`git am` conflict vs delta-apply mismatch vs real test regression).

---

## `sources/virtualization-containers/podman/test/buildah-bud/apply-podman-deltas`
**Purpose**
- Post-patch mutator for `tests/bud.bats`: injects skips and rewrites expected error messages so Buildah tests can run under Podman/Podman-remote constraints.

**Important symbols/configuration**
- Target file: `BUD=tests/bud.bats`; script must run from Buildah checkout root.
- Handler funcs:
  - `errmsg old new tests...` (in-test string rewrite)
  - `skip`, `skip_if_remote`, `skip_if_rootless`, `skip_if_rootless_remote`
- Validation behavior:
  - Missing `@test` names trigger `warn()` and set nonzero `RC` (script continues, then exits with `RC`).
- `DEBUG_PODMAN_DELTAS` enables verbose echo of mutations.

**Dependencies**
- Shell tools: `grep`, `sed`, bash pattern matching/escaping.
- Depends on exact upstream `bud.bats` test titles (string match on `@test "..." {`).

**Integration role**
- Encodes Podman-vs-Buildah compatibility contract as maintainable rule set instead of huge opaque patch diffs.
- Invoked by `run-buildah-bud-tests` after `git am`.

**Risks**
- Fragile to upstream test renames/reformatting.
- `sed` range/replace can silently miss intended text (`FIXME` notes missing strict check for original msg presence).
- Growing skip list can hide real regressions if not periodically pruned.
- Minor hygiene issues indicate maintenance drift (e.g., typo-like comments/date `2025-10-212`, message text “one remote”).

**Study notes**
- Review “temporary workarounds” and “actual bugs” blocks first; these are most likely to change during revendor.
- When CI fails here, map failing test names to this script entries before touching patch files.

---

## `sources/virtualization-containers/podman/test/buildah-bud/buildah-tests.diff`
**Purpose**
- Stored `git am` patch against Buildah `tests/helpers.bash` to redirect test execution paths from Buildah-native assumptions to Podman/Podman-remote behavior.

**Important symbols/configuration**
- Adds remote service orchestration: `PODMAN_REMOTE_OPTS`, `PODMAN_SERVER_PID`, socket setup, startup wait loop, teardown cleanup.
- Alters `podman()` wrapper to choose local vs remote opts.
- Extends `run_buildah()`:
  - Rewrites build args (`--layers` default alignment, `--squash` mapping).
  - Handles `--iidfile` injection and archive/tag handling for remote mode.
  - Adds post-build image copy/save flow (`copydown`).
  - Adjusts expected RC edge case (`128 -> 125`).
- Adds helper skip functions: `skip_if_remote`, `skip_if_rootless_remote`.

**Dependencies**
- Applied with `git am` into checked-out Buildah repo.
- Relies on existing Buildah BATS helper structure and variables.

**Integration role**
- Primary structural adaptation layer; without it, many tests would execute wrong binaries/semantics under Podman.

**Risks**
- High coupling to upstream `tests/helpers.bash` internals; merge conflicts likely on Buildah updates.
- Remote-mode logic is complex (socket lifecycle, archive transforms, eval of generated command string), increasing flake and portability risk.
- Behavioral translation may diverge from true Buildah semantics over time.

**Study notes**
- Treat as generated/maintained artifact via `make-new-buildah-diffs`; avoid hand-editing unless debugging.
- On revendor failures, inspect this patch first for hunk drift in helper functions.

---

## `sources/virtualization-containers/podman/test/buildah-bud/make-new-buildah-diffs`
**Purpose**
- Regenerates `buildah-tests.diff` from a prepared Buildah test checkout after conflict resolution/updates.

**Important symbols/configuration**
- Guardrails:
  - Must run in `test-buildah-v*` dir.
  - Validates remote URL pattern contains substituted `[BUILDAHREPO]`.
  - Requires clean status (except committed changes), single commit since `[BASETAG]`, and scope restricted to `tests/helpers.bash`.
- Workflow:
  - `git format-patch [BASETAG]`
  - ensure only `0001-*.patch`
  - copy to `../test/buildah-bud/buildah-tests.diff`.

**Dependencies**
- Git plumbing (`status`, `log`, `diff`, `format-patch`), shell globbing.

**Integration role**
- Enforces reproducible patch refresh process after Buildah updates and conflict repairs.

**Risks**
- Placeholder substitutions (`[BASETAG]`, `[BUILDAHREPO]`) must be correctly materialized by caller script.
- Scope check forbids non-`helpers.bash` changes; legitimate broader patch needs would require script adjustment.
- Uses pattern heuristics for repo validation, not robust identity checks.

**Study notes**
- Designed for human-in-the-loop safety; failure messages intentionally force explicit cleanup/squash before patch export.

---

## `sources/virtualization-containers/podman/test/buildah-bud/run-buildah-bud-tests`
**Purpose**
- End-to-end orchestrator: determine vendored Buildah version, checkout/build helpers, apply compatibility patch + deltas, then run `bud.bats` under Podman (optionally remote).

**Important symbols/configuration**
- User-configurable constants: `BUILDAH_REPO`, `BUILDAH_MODULE`, `BASE_TAG`.
- Flags: `--no-checkout`, `--no-test`, `--filter=...`, `--remote`.
- Version resolution:
  - Reads module from `go list -m`, including `Replace` handling.
- CI behavior:
  - Sets git identity/safe.directory when needed.
  - Detects revendor PR signal and tailors failure hinting.
- Execution env to BATS:
  - Injects `PODMAN_BINARY`, helper binary paths, `REMOTE`, `TMPDIR`, etc.
- Error UX:
  - `trap` prints contextual `failhint` + pointer to README on failures.

**Dependencies**
- `go`, `git`, `make`, `bats`, `nproc`, optionally `sudo`.
- External network clone from Buildah repo.
- Depends on sibling files: `buildah-tests.diff`, `apply-podman-deltas`, `make-new-buildah-diffs` template.

**Integration role**
- Central automation entrypoint used by maintainers and CI for Buildah-compat test validation in Podman.

**Risks**
- Multiple moving parts (module metadata, clone strategy, patching, helper builds, remote service) increase failure surface.
- Parallel test execution (`bats -j`) can expose flakes.
- `sudo --validate` and environment-specific assumptions may behave differently across CI/dev hosts.

**Study notes**
- For triage, identify failing stage: checkout/build, `git am`, delta apply, or BATS runtime.
- `--no-test` and `--filter` are key for narrow debugging loops.

