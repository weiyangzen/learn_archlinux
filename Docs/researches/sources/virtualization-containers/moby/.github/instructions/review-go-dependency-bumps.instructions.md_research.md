# Research: sources/virtualization-containers/moby/.github/instructions/review-go-dependency-bumps.instructions.md

Source group: `group-032306-ea7d20da8246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/.github/instructions/review-ci-and-action-bumps.instructions.md`

**Purpose**
- Reviewer guidance for PRs that bump GitHub Actions, CI/toolchain versions, base images, or packaging.
- Emphasizes evaluating *effective behavioral change* rather than trusting version/SHA pinning or green CI.

**Important symbols / configuration cues**
- Scope keywords: `GitHub Actions`, `CI`, `toolchain`, `base image`, `packaging bump PRs`.
- Required inspection areas:
  - permissions/token usage
  - workflow defaults/inputs/deprecations/runner compatibility
  - test reliability/coverage
  - release/packaging/provenance/artifacts
  - cache/artifact/reproducibility/multi-platform behavior
- Required review output: summary must include what changed, what was inspected, and residual risk/recommended verification.

**Dependencies**
- Depends conceptually on GitHub Actions workflow semantics, runner environments, packaging/release pipelines, and supply-chain controls (provenance/artifacts).
- No code-level imports; this is process policy for maintainers/reviewers.

**Integration role**
- Functions as a review standard for CI-related PRs in Moby.
- Helps prevent “rubber-stamp” merges on automation updates that can silently alter security posture or release behavior.

**Risks addressed / remaining**
- Addresses hidden privilege escalations, runner breakage, changed defaults, and reproducibility drift.
- Remaining risk: effectiveness depends on reviewer depth and availability of targeted verification beyond default CI matrix.

**Study notes**
- Treat this as a checklist template when reviewing automation bumps.
- Pair with workflow diff analysis (permissions, triggers, action changelogs, runner image changes) and targeted reruns for critical paths.

---

### `sources/virtualization-containers/moby/.github/instructions/review-go-dependency-bumps.instructions.md`

**Purpose**
- Reviewer guidance for Go dependency bump PRs (`go.mod`/`go.sum`/`vendor/` changes).
- Requires reviewing actual code-path impact, not trusting minor version size, bot-generated origin, or CI pass status.

**Important symbols / configuration cues**
- Scope artifacts: Go module updates, `go.sum`, vendored churn.
- Critical impact domains to inspect:
  - daemon/API behavior
  - runtime/networking/storage/archive/registry/BuildKit paths
  - syscall/namespace/cgroup/mount/rootless behavior
  - transitive dependency changes
  - major jumps, default changes, error-handling shifts, hidden logic in vendor diffs
- Required review summary: changed deps, inspected code paths, residual risk, targeted testing needs.

**Dependencies**
- Tied to Go module system and vendoring model.
- Operationally depends on core Moby subsystems most likely impacted by low-level lib changes (runtime/kernel-interfacing components).

**Integration role**
- Establishes dependency-review rigor for core engine safety and compatibility.
- Encourages subsystem-aware inspection rather than treating dependency updates as low-risk maintenance.

**Risks addressed / remaining**
- Addresses silent runtime behavior changes via transitive upgrades and large vendor diffs.
- Remaining risk: vendored noise can obscure meaningful logic changes; requires selective diffing and subsystem-specific tests.

**Study notes**
- For practical use: map each bumped module to touched Moby packages and runtime-sensitive call sites.
- Prioritize targeted regression tests in rootless, cgroup/namespace, networking, and image/archive paths when relevant.

